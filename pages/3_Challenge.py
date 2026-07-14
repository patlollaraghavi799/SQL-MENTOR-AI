"""
Python port of src/components/SQLChallengePage.tsx
Route: /challenge  ->  POST /api/generate-challenge, POST /api/evaluate-challenge

The original React app used the Monaco code editor (@monaco-editor/react)
for the "Terminal" SQL input box. Streamlit doesn't ship Monaco, so this
page uses `streamlit-ace` (an Ace-editor wrapper) configured with SQL
syntax highlighting to preserve the same "code terminal" experience as
closely as Streamlit allows. If the `streamlit_ace` package isn't
installed, this page falls back to a plain st.text_area automatically.
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import generate_challenge, evaluate_challenge

st.set_page_config(page_title="SQL Challenge - SQL Mentor AI", page_icon="🎯", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/3_Challenge.py")

try:
    from streamlit_ace import st_ace
    HAS_ACE = True
except Exception:  # noqa: BLE001
    HAS_ACE = False

TOPICS = ["Filtering & Sorting", "Joins", "Aggregations", "Subqueries", "Window Functions"]
DIFFICULTIES = ["Easy", "Medium", "Hard"]

st.markdown(
    """
    <h1 class="abd-h1" style="font-size:2rem;">SQL Challenge</h1>
    <p class="abd-subtitle" style="margin-bottom:1.5rem;">
        Solve AI-generated puzzles based on real-world schemas.
    </p>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
c1, c2, c3 = st.columns([2, 1.4, 1.4], vertical_alignment="bottom")
with c1:
    topic = st.selectbox("Topic", TOPICS, key="ch_topic")
with c2:
    difficulty = st.selectbox("Difficulty", DIFFICULTIES, key="ch_difficulty")
with c3:
    generate_clicked = st.button("Generate Challenge", use_container_width=True, key="ch_gen_btn")
st.markdown("</div>", unsafe_allow_html=True)

if generate_clicked:
    st.session_state.challenge_error = ""
    st.session_state.challenge_data = None
    st.session_state.challenge_evaluation = None
    with st.spinner("Generating challenge..."):
        try:
            st.session_state.challenge_data = generate_challenge(topic, difficulty)
            st.session_state.challenge_query = "-- Write your SQL query here\n"
        except Exception as e:  # noqa: BLE001
            st.session_state.challenge_error = str(e)

if st.session_state.challenge_error:
    st.markdown(
        f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#dc2626;'
        f'padding:1rem;border-radius:16px;margin:1.5rem 0;font-weight:500;">'
        f'{st.session_state.challenge_error}</div>',
        unsafe_allow_html=True,
    )

challenge = st.session_state.challenge_data
if challenge:
    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    left, right = st.columns(2, gap="large")

    with left:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h2 style="font-weight:800; font-size:1.25rem; color:#1e293b; margin-bottom:1rem;">🎯 Mission Briefing</h2>', unsafe_allow_html=True)
        st.markdown(
            f'<div style="background:#eff6ff;border:1px solid #dbeafe;padding:1.25rem;'
            f'border-radius:16px;margin-bottom:1.5rem;">'
            f'<p style="color:#1e3a8a;font-weight:500;font-size:1.05rem;">{challenge.get("question", "")}</p></div>',
            unsafe_allow_html=True,
        )
        st.markdown('<h3 style="font-size:0.8rem;font-weight:800;color:#64748b;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:0.5rem;">Schema</h3>', unsafe_allow_html=True)
        st.markdown(
            f'<div style="background:white;padding:1.25rem;border-radius:16px;font-size:0.9rem;'
            f'color:#475569;border:1px solid #e2e8f0;">{challenge.get("schema", "")}</div>',
            unsafe_allow_html=True,
        )
        if challenge.get("hint"):
            st.markdown(
                f'<div style="margin-top:1rem;padding:1.25rem;background:#fffbeb;'
                f'border-radius:16px;border:1px solid #fde68a;">'
                f'<span style="color:#d97706;font-weight:800;font-size:0.85rem;text-transform:uppercase;">Hint: </span>'
                f'<span style="color:#92400e;font-weight:500;font-size:0.85rem;">{challenge.get("hint")}</span></div>',
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-size:0.8rem;font-weight:800;color:#64748b;text-transform:uppercase;letter-spacing:0.05em;margin-bottom:0.5rem;">Terminal</h3>', unsafe_allow_html=True)

        if HAS_ACE:
            new_query = st_ace(
                value=st.session_state.challenge_query,
                language="sql",
                theme="tomorrow",
                font_size=14,
                min_lines=14,
                max_lines=18,
                key="ch_editor",
            )
            if new_query is not None:
                st.session_state.challenge_query = new_query
        else:
            st.session_state.challenge_query = st.text_area(
                "Query", value=st.session_state.challenge_query, height=280,
                key="ch_editor_fallback", label_visibility="collapsed",
            )

        evaluate_clicked = st.button(
            "Execute Query", use_container_width=True, key="ch_eval_btn",
            disabled=not st.session_state.challenge_query.strip(),
        )
        st.markdown("</div>", unsafe_allow_html=True)

        if evaluate_clicked:
            st.session_state.challenge_error = ""
            with st.spinner("Evaluating..."):
                try:
                    st.session_state.challenge_evaluation = evaluate_challenge(
                        challenge.get("schema", ""),
                        challenge.get("question", ""),
                        st.session_state.challenge_query,
                    )
                except Exception as e:  # noqa: BLE001
                    st.session_state.challenge_error = str(e)

        evaluation = st.session_state.challenge_evaluation
        if evaluation:
            st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
            is_correct = evaluation.get("correct", False)
            bg = "#ecfdf5" if is_correct else "#fef2f2"
            title_color = "#065f46" if is_correct else "#991b1b"
            score_color = "#059669" if is_correct else "#dc2626"
            icon = "✅" if is_correct else "❌"
            title = "Query Successful" if is_correct else "Query Failed"

            st.markdown(
                f'<div class="glass-card" style="background:{bg};">'
                f'<div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:1rem;">'
                f'<span style="font-size:1.5rem;">{icon}</span>'
                f'<h2 style="font-weight:800;font-size:1.4rem;color:{title_color};margin:0;">{title}</h2>'
                f'<div style="margin-left:auto;font-weight:800;font-size:1.2rem;color:{score_color};">'
                f'Score: {evaluation.get("score", 0)}/100</div></div>',
                unsafe_allow_html=True,
            )
            st.markdown(evaluation.get("feedback", ""))
            if not is_correct and evaluation.get("correctQuery"):
                st.markdown('<h3 style="font-size:0.8rem;font-weight:800;color:#64748b;text-transform:uppercase;margin:1rem 0 0.5rem;">Optimal Solution</h3>', unsafe_allow_html=True)
                st.markdown(f'<div class="abd-code-block" style="color:#6ee7b7;">{evaluation.get("correctQuery")}</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

render_footer()
