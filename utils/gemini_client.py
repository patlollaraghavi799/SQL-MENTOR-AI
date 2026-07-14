"""
gemini_client.py
-----------------
Python port of the original Express/Node backend (server.ts).

Every function here is a direct, page-by-page equivalent of one
`/api/...` route from the original React app's server.ts:

    server.ts route                Python function
    ------------------------------  -------------------------------
    POST /api/explain-concept       explain_concept()
    POST /api/generate-sql-example  generate_sql_example()
    POST /api/generate-challenge    generate_challenge()
    POST /api/evaluate-challenge    evaluate_challenge()
    POST /api/generate-quiz         generate_quiz()
    POST /api/evaluate-explanation  evaluate_explanation()
    POST /api/generate-interview    generate_interview_response()

The prompts, response schemas, and model-fallback order are kept
identical to the original TypeScript implementation so behavior
does not change between the two versions of the app.
"""

import json
import re
import streamlit as st
from google import genai
from google.genai import types

# ---------------------------------------------------------------------------
# Client setup
# ---------------------------------------------------------------------------

# Same 3-tier fallback chain used in server.ts's safeGenerateContent().
# If your account does not have access to one of these model names,
# edit MODEL_FALLBACK_CHAIN below (see README.md for details).
MODEL_FALLBACK_CHAIN = [
    "gemini-3.5-flash",
    "gemini-flash-latest",
    "gemini-3.1-flash-lite",
]


@st.cache_resource(show_spinner=False)
def get_client() -> genai.Client:
    """Create (and cache) a single Gemini client for the app lifetime."""
    api_key = None
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Add it to .streamlit/secrets.toml "
            "(see .streamlit/secrets.toml.example)."
        )
    return genai.Client(api_key=api_key)


# ---------------------------------------------------------------------------
# Helpers (ports of cleanErrorMessage / safeParseJSON / safeGenerateContent)
# ---------------------------------------------------------------------------

def clean_error_message(message: str) -> str:
    """Port of cleanErrorMessage() in server.ts."""
    try:
        trimmed = message.strip()
        if trimmed.startswith("{") or '{"error"' in trimmed:
            start_idx = trimmed.index("{")
            parsed = json.loads(trimmed[start_idx:])
            if isinstance(parsed, dict) and "error" in parsed:
                err = parsed["error"]
                if isinstance(err, dict) and "message" in err:
                    return err["message"]
    except Exception:
        pass
    return message


def safe_parse_json(text: str):
    """Port of safeParseJSON() in server.ts."""
    if not text:
        return {}
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\n?", "", cleaned)
        cleaned = re.sub(r"\n?```$", "", cleaned)
        cleaned = cleaned.strip()
    try:
        return json.loads(cleaned)
    except Exception:
        match = re.search(r"\{[\s\S]*\}", cleaned)
        if match:
            try:
                return json.loads(match.group(0))
            except Exception:
                pass
        raise RuntimeError("Invalid response format received from AI. Please try again.")


def safe_generate_content(contents: str, config: "types.GenerateContentConfig | None" = None):
    """Port of safeGenerateContent() in server.ts.

    Tries each model in MODEL_FALLBACK_CHAIN in order, falling back to the
    next one if the previous call raises an error (e.g. a 503 outage or an
    unavailable model on your account/tier).
    """
    client = get_client()
    last_error = None
    for model_name in MODEL_FALLBACK_CHAIN:
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=config,
            )
            return response
        except Exception as error:  # noqa: BLE001
            last_error = error
            continue
    raise RuntimeError(clean_error_message(str(last_error)))


# ---------------------------------------------------------------------------
# /api/explain-concept  ->  explain_concept()
# ---------------------------------------------------------------------------

def explain_concept(category: str, concept: str) -> dict:
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "explanation": types.Schema(type=types.Type.STRING),
                "syntax": types.Schema(type=types.Type.STRING),
                "example": types.Schema(type=types.Type.STRING),
                "commonMistakes": types.Schema(type=types.Type.STRING),
                "interviewTips": types.Schema(type=types.Type.STRING),
            },
            required=["explanation", "syntax", "example", "commonMistakes", "interviewTips"],
        ),
    )
    contents = (
        f'Explain the SQL concept: "{concept}" from category "{category}".\n'
        "Explain this clearly and comprehensively. Do NOT use unescaped double "
        "quotes inside text string values (use single quotes instead)."
    )
    response = safe_generate_content(contents, config)
    return safe_parse_json(response.text)


# ---------------------------------------------------------------------------
# /api/generate-sql-example  ->  generate_sql_example()
# ---------------------------------------------------------------------------

def generate_sql_example(company: str) -> str:
    contents = (
        f"Generate a realistic SQL example based on {company}. Include a short "
        "explanation, the schema, a query example, and the results. Return as markdown."
    )
    response = safe_generate_content(contents)
    return response.text


# ---------------------------------------------------------------------------
# /api/generate-challenge  ->  generate_challenge()
# ---------------------------------------------------------------------------

def generate_challenge(topic: str, difficulty: str) -> dict:
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "schema": types.Schema(type=types.Type.STRING),
                "question": types.Schema(type=types.Type.STRING),
                "hint": types.Schema(type=types.Type.STRING),
            },
            required=["schema", "question", "hint"],
        ),
    )
    contents = (
        f"Create a SQL challenge for topic: {topic}, difficulty: {difficulty}.\n"
        "Ensure questions test interesting scenarios. Do NOT use unescaped double "
        "quotes inside text string values (use single quotes instead)."
    )
    response = safe_generate_content(contents, config)
    return safe_parse_json(response.text)


# ---------------------------------------------------------------------------
# /api/evaluate-challenge  ->  evaluate_challenge()
# ---------------------------------------------------------------------------

def evaluate_challenge(schema: str, question: str, user_query: str) -> dict:
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "correct": types.Schema(type=types.Type.BOOLEAN),
                "score": types.Schema(type=types.Type.INTEGER),
                "feedback": types.Schema(type=types.Type.STRING),
                "correctQuery": types.Schema(type=types.Type.STRING),
            },
            required=["correct", "score", "feedback", "correctQuery"],
        ),
    )
    contents = (
        f"Given this schema:\n{schema}\n\nAnd this question:\n{question}\n\n"
        f"The user submitted this SQL query:\n{user_query}\n\nEvaluate the query.\n"
        "Provide helpful feedback. Do NOT use unescaped double quotes inside text "
        "string values (use single quotes instead)."
    )
    response = safe_generate_content(contents, config)
    return safe_parse_json(response.text)


# ---------------------------------------------------------------------------
# /api/generate-quiz  ->  generate_quiz()
# ---------------------------------------------------------------------------

def generate_quiz() -> list:
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "questions": types.Schema(
                    type=types.Type.ARRAY,
                    items=types.Schema(
                        type=types.Type.OBJECT,
                        properties={
                            "question": types.Schema(type=types.Type.STRING),
                            "options": types.Schema(
                                type=types.Type.ARRAY,
                                items=types.Schema(type=types.Type.STRING),
                            ),
                            "correctIndex": types.Schema(type=types.Type.INTEGER),
                            "explanation": types.Schema(type=types.Type.STRING),
                        },
                        required=["question", "options", "correctIndex", "explanation"],
                    ),
                ),
            },
            required=["questions"],
        ),
    )
    contents = (
        "Generate a 5-question adaptive SQL multiple-choice quiz.\n"
        "Do NOT use unescaped double quotes inside text string values (use single quotes instead)."
    )
    response = safe_generate_content(contents, config)
    data = safe_parse_json(response.text)
    return data.get("questions", [])


# ---------------------------------------------------------------------------
# /api/evaluate-explanation  ->  evaluate_explanation()
# ---------------------------------------------------------------------------

def evaluate_explanation(concept: str, user_explanation: str) -> dict:
    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=types.Schema(
            type=types.Type.OBJECT,
            properties={
                "score": types.Schema(type=types.Type.INTEGER),
                "mistakes": types.Schema(type=types.Type.STRING),
                "betterAnswer": types.Schema(type=types.Type.STRING),
                "interviewReadiness": types.Schema(type=types.Type.STRING),
            },
            required=["score", "mistakes", "betterAnswer", "interviewReadiness"],
        ),
    )
    contents = (
        f'The user was asked to explain the SQL concept: "{concept}".\n'
        f'Their answer is: "{user_explanation}".\n'
        "Evaluate their answer. Do NOT use unescaped double quotes inside text "
        "string values (use single quotes instead)."
    )
    response = safe_generate_content(contents, config)
    return safe_parse_json(response.text)


# ---------------------------------------------------------------------------
# /api/generate-interview  ->  generate_interview_response()
# ---------------------------------------------------------------------------

def generate_interview_response(history: list) -> str:
    """history: list of {"role": "user"|"model", "content": str}"""
    chat_history = "\n".join(f'{m["role"]}: {m["content"]}' for m in history)
    contents = (
        "You are a tough but fair Senior Data Engineer conducting a SQL technical "
        "interview.\nHere is the interview history so far:\n"
        f"{chat_history}\n\n"
        "Respond to the user's last message. If they answered a question, evaluate "
        "it briefly, then ask the next question. Make sure questions test real-world "
        "scenarios. Keep responses concise."
    )
    response = safe_generate_content(contents)
    return response.text
