# SQL Mentor AI — Streamlit Edition

A Python + Streamlit port of the original **React + Vite + Express** "SQL Mentor AI"
app. Every page, every AI feature, and the entire visual design (glass cards,
gradient background, colors, typography, navbar, footer) have been re-created
in Streamlit — nothing was redesigned or simplified.

No login is required. The original app already used a hard-coded guest user
(see `lib/AuthContext.tsx`) instead of real Firebase Authentication, so this
port simply removes Firebase entirely and keeps every feature open.

## Project structure

```
AI_Learning_Buddy/
│── app.py                      # Home page + global layout (navbar/footer/background)
│── requirements.txt
│── README.md
│── .streamlit/
│     ├── config.toml           # theme + hides default sidebar nav
│     └── secrets.toml.example  # copy to secrets.toml and add your Gemini key
│── pages/
│     ├── 1_Learn.py            # LearnSQLPage.tsx      -> /api/explain-concept
│     ├── 2_Real_World.py       # RealWorldPage.tsx     -> /api/generate-sql-example
│     ├── 3_Challenge.py        # SQLChallengePage.tsx  -> /api/generate-challenge, /api/evaluate-challenge
│     ├── 4_Quiz.py             # AdaptiveQuizPage.tsx  -> /api/generate-quiz
│     ├── 5_Evaluate.py         # EvaluateAnswerPage.tsx-> /api/evaluate-explanation
│     ├── 6_Interview.py        # InterviewModePage.tsx -> /api/generate-interview
│     ├── 7_Leaderboard.py      # LeaderboardPage.tsx   (static demo data)
│     ├── 8_Profile.py          # ProfilePage.tsx       (guest profile, no login)
│     └── 9_My_Learning.py      # LearningPage.tsx      (static demo progress)
│── utils/
│     ├── gemini_client.py      # Python port of server.ts (all Gemini calls + schemas)
│     ├── navbar.py             # Port of App.tsx's <Layout>/<NavLink> + UserProfile.tsx
│     ├── styles.py             # Port of index.css + all Tailwind classes used in the app
│     └── state.py              # st.session_state defaults (replaces React useState hooks)
└── assets/
```

## Page-by-page mapping

| Original React page              | Streamlit file              | Backend route replaced        |
|-----------------------------------|------------------------------|--------------------------------|
| `HomePage.tsx`                    | `app.py`                     | —                               |
| `LearnSQLPage.tsx`                | `pages/1_Learn.py`           | `POST /api/explain-concept`     |
| `RealWorldPage.tsx`               | `pages/2_Real_World.py`      | `POST /api/generate-sql-example`|
| `SQLChallengePage.tsx`            | `pages/3_Challenge.py`       | `POST /api/generate-challenge`, `POST /api/evaluate-challenge` |
| `AdaptiveQuizPage.tsx`            | `pages/4_Quiz.py`            | `POST /api/generate-quiz`       |
| `EvaluateAnswerPage.tsx`          | `pages/5_Evaluate.py`        | `POST /api/evaluate-explanation`|
| `InterviewModePage.tsx`           | `pages/6_Interview.py`       | `POST /api/generate-interview`  |
| `LeaderboardPage.tsx`             | `pages/7_Leaderboard.py`     | — (static demo data)            |
| `ProfilePage.tsx`                 | `pages/8_Profile.py`         | — (guest profile, no login)     |
| `LearningPage.tsx`                | `pages/9_My_Learning.py`     | — (static demo data)            |

Every Gemini prompt and JSON response schema in `utils/gemini_client.py` is a
line-for-line port of the corresponding endpoint in `server.ts` — the wording
of every prompt is unchanged.

## Setup

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Add your Gemini API key**

   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```

   Then edit `.streamlit/secrets.toml`:

   ```toml
   GEMINI_API_KEY = "your-real-key-here"
   ```

3. **Run the app**

   ```bash
   streamlit run app.py
   ```

   The app opens at `http://localhost:8501`.

## Notes on the conversion

- **UI framework**: Tailwind CSS classes (`glass`, `rounded-[32px]`,
  `bg-blue-600`, etc.) were re-implemented as plain CSS in
  `utils/styles.py` and injected into every page with `st.markdown(...,
  unsafe_allow_html=True)`, so the frosted-glass cards, gradient
  background, fonts (Inter / JetBrains Mono), and color palette match the
  original 1:1.
- **Navigation**: Streamlit's default sidebar navigation is hidden
  (`.streamlit/config.toml` + CSS) and replaced with a custom sticky top
  navbar built from `st.page_link`, matching the original horizontal nav
  bar in `App.tsx`.
- **Code editor**: The original app used the Monaco editor
  (`@monaco-editor/react`) for the SQL "Terminal" on the Challenge page.
  Streamlit doesn't ship Monaco, so this port uses `streamlit-ace`
  (SQL syntax highlighting) as the closest equivalent. If
  `streamlit-ace` isn't installed, the page automatically falls back to
  a plain text area so the app still runs.
- **Gemini SDK**: Uses the official `google-genai` Python SDK
  (`from google import genai`), which mirrors the `@google/genai`
  JavaScript SDK used in `server.ts` almost 1:1 — including the same
  `types.Type.OBJECT` JSON response-schema style and the same 3-tier
  model fallback chain (`gemini-3.5-flash` → `gemini-flash-latest` →
  `gemini-3.1-flash-lite`). If your API key doesn't have access to one
  of these exact model names, edit `MODEL_FALLBACK_CHAIN` at the top of
  `utils/gemini_client.py`.
- **State management**: All React `useState` hooks were moved into
  `st.session_state`, initialized once per session in `utils/state.py`.
- **Auth removed**: Firebase Authentication (`lib/firebase.ts`,
  `lib/AuthContext.tsx`) is fully removed. The original app already
  short-circuited auth with a hard-coded guest user, so no feature is
  gated — everything works immediately, without any login step.
- **Leaderboard / Learning Path / download-source-zip**: These stayed
  static/demo in the original React app too (no backend route backs
  them, aside from the ZIP download link in the footer, which isn't
  meaningful inside a Streamlit deployment and was intentionally
  dropped).

## Troubleshooting

- **"GEMINI_API_KEY is missing"** — make sure `.streamlit/secrets.toml`
  exists and contains a valid key (see Setup step 2).
- **Model errors** — if you see errors mentioning an unavailable model,
  open `utils/gemini_client.py` and update `MODEL_FALLBACK_CHAIN` to
  model names available on your Gemini API plan (e.g. `gemini-2.5-flash`,
  `gemini-2.0-flash`, `gemini-1.5-flash`).
- **Challenge page editor not styled** — if `streamlit-ace` fails to
  install on your platform, the page still works using a plain text
  area fallback.
