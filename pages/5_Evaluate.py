"""
Python port of src/components/EvaluateAnswerPage.tsx
Route: /evaluate  ->  POST /api/evaluate-explanation
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import evaluate_explanation

st.set_page_config(page_title="Evaluate My Answer - SQL Mentor AI", page_icon="✅", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/5_Evaluate.py")

CONCEPTS = [
    "What is the difference between WHERE and HAVING?",
    "Explain LEFT JOIN vs INNER JOIN.",
    "What are Window Functions and when would you use them?",
    "What is a Common Table Expression (CTE)?",
    "Explain the difference between DELETE and TRUNCATE.",
]

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">Evaluate My Answer</h1>
        <p class="abd-subtitle">Explain a concept in your own words and let AI grade your interview readiness.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
concept = st.selectbox("Select Interview Question", CONCEPTS, key="eval_concept")
user_explanation = st.text_area(
    "Your Explanation",
    placeholder="Type your explanation here as if you were in an interview...",
    height=160,
    key="eval_explanation",
)
evaluate_clicked = st.button(
    "Evaluate Response", use_container_width=True, key="eval_btn",
    disabled=not user_explanation.strip(),
)
st.markdown("</div>", unsafe_allow_html=True)

if evaluate_clicked:
    st.session_state.eval_error = ""
    st.session_state.eval_result = None
    with st.spinner("Evaluating your response..."):
        try:
            st.session_state.eval_result = evaluate_explanation(concept, user_explanation)
        except Exception as e:  # noqa: BLE001
            st.session_state.eval_error = str(e)

if st.session_state.eval_error:
    st.markdown(
        f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#dc2626;'
        f'padding:1rem;border-radius:16px;margin:1.5rem 0;font-weight:500;">'
        f'{st.session_state.eval_error}</div>',
        unsafe_allow_html=True,
    )

evaluation = st.session_state.eval_result
if evaluation:
    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    score_col, detail_col = st.columns([1, 2], gap="large")

    with score_col:
        readiness = evaluation.get("interviewReadiness", "")
        if readiness == "Ready":
            badge_bg, badge_fg = "#d1fae5", "#047857"
        elif readiness == "Needs Practice":
            badge_bg, badge_fg = "#fef3c7", "#b45309"
        else:
            badge_bg, badge_fg = "#fee2e2", "#b91c1c"

        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center; height:100%; display:flex;
                        flex-direction:column; align-items:center; justify-content:center;">
                <div style="text-transform:uppercase; letter-spacing:0.1em; font-weight:800;
                            color:#64748b; font-size:0.85rem; margin-bottom:1rem;">Score</div>
                <div style="font-size:4.5rem; font-weight:800; color:#2563eb; margin-bottom:1.5rem;">
                    {evaluation.get("score", 0)}
                </div>
                <div style="background:{badge_bg}; color:{badge_fg}; padding:0.5rem 1.5rem;
                            border-radius:999px; font-weight:800; font-size:0.85rem;
                            text-transform:uppercase; letter-spacing:0.1em;">
                    {readiness}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with detail_col:
        st.markdown('<div class="glass-card" style="margin-bottom:1.5rem;">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">⚠️ Critique &amp; Mistakes</h3>', unsafe_allow_html=True)
        st.markdown(evaluation.get("mistakes", ""))
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">⭐ Ideal Answer</h3>', unsafe_allow_html=True)
        st.markdown(evaluation.get("betterAnswer", ""))
        st.markdown("</div>", unsafe_allow_html=True)

render_footer()
