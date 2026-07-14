"""
Python port of src/components/AdaptiveQuizPage.tsx
Route: /quiz  ->  POST /api/generate-quiz
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import generate_quiz

st.set_page_config(page_title="Adaptive SQL Quiz - SQL Mentor AI", page_icon="❓", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/4_Quiz.py")

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">Adaptive SQL Quiz</h1>
        <p class="abd-subtitle">Test your knowledge with an AI-generated multiple choice test.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)


def start_quiz():
    st.session_state.quiz_error = ""
    with st.spinner("Compiling Knowledge Base..."):
        try:
            st.session_state.quiz_questions = generate_quiz()
            st.session_state.quiz_current = 0
            st.session_state.quiz_answers = []
            st.session_state.quiz_finished = False
            st.session_state.quiz_selected = None
            st.session_state.quiz_show_result = False
        except Exception as e:  # noqa: BLE001
            st.session_state.quiz_error = str(e)


quiz = st.session_state.quiz_questions

if quiz is None:
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        if st.button("❓ Generate Quiz", use_container_width=True, key="quiz_start_btn"):
            start_quiz()
            st.rerun()

if st.session_state.quiz_error:
    st.markdown(
        f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#dc2626;'
        f'padding:1rem;border-radius:16px;margin:1.5rem 0;font-weight:500;">'
        f'{st.session_state.quiz_error}</div>',
        unsafe_allow_html=True,
    )

quiz = st.session_state.quiz_questions

if quiz and not st.session_state.quiz_finished:
    current_q = st.session_state.quiz_current
    q = quiz[current_q]

    _, mid, _ = st.columns([0.2, 3, 0.2])
    with mid:
        st.markdown('<div class="glass-card" style="position:relative;">', unsafe_allow_html=True)
        st.markdown(
            f'<div style="position:absolute; top:1.5rem; right:1.5rem; background:#f1f5f9; '
            f'color:#94a3b8; font-weight:800; font-size:0.85rem; padding:0.25rem 0.9rem; '
            f'border-radius:999px;">{current_q + 1} / {len(quiz)}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<h2 style="font-weight:800; font-size:1.5rem; color:#1e293b; '
            f'margin-bottom:1.5rem; padding-right:4rem;">{q["question"]}</h2>',
            unsafe_allow_html=True,
        )

        show_result = st.session_state.quiz_show_result
        selected = st.session_state.quiz_selected

        for idx, opt in enumerate(q["options"]):
            if not show_result:
                if st.button(opt, key=f"quiz_opt_{current_q}_{idx}", use_container_width=True):
                    st.session_state.quiz_selected = idx
                    st.rerun()
                if selected == idx:
                    st.caption("✅ selected")
            else:
                if idx == q["correctIndex"]:
                    st.success(opt)
                elif idx == selected:
                    st.error(opt)
                else:
                    st.markdown(
                        f'<div style="padding:0.9rem 1.1rem; border-radius:16px; '
                        f'border:2px solid #f1f5f9; color:#94a3b8; opacity:0.6;">{opt}</div>',
                        unsafe_allow_html=True,
                    )

        st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

        if not show_result:
            if st.button(
                "Submit Answer", use_container_width=True, key=f"quiz_submit_{current_q}",
                disabled=selected is None,
            ):
                is_correct = selected == q["correctIndex"]
                st.session_state.quiz_answers.append({"selected": selected, "correct": is_correct})
                st.session_state.quiz_show_result = True
                st.rerun()
        else:
            ans = st.session_state.quiz_answers[current_q]
            box_bg = "#ecfdf5" if ans["correct"] else "#fef2f2"
            box_color = "#065f46" if ans["correct"] else "#991b1b"
            icon = "✅" if ans["correct"] else "❌"
            title = "Correct!" if ans["correct"] else "Incorrect"
            st.markdown(
                f'<div style="background:{box_bg}; padding:1.25rem; border-radius:16px; margin-bottom:1rem;">'
                f'<h4 style="font-weight:800; font-size:1.1rem; color:{box_color}; margin-bottom:0.5rem;">{icon} {title}</h4>',
                unsafe_allow_html=True,
            )
            st.markdown(q.get("explanation", ""))
            st.markdown("</div>", unsafe_allow_html=True)

            btn_label = "Next Question" if current_q < len(quiz) - 1 else "View Results"
            st.markdown('<div class="abd-dark-btn">', unsafe_allow_html=True)
            if st.button(btn_label, use_container_width=True, key=f"quiz_next_{current_q}"):
                if current_q < len(quiz) - 1:
                    st.session_state.quiz_current += 1
                    st.session_state.quiz_selected = None
                    st.session_state.quiz_show_result = False
                else:
                    st.session_state.quiz_finished = True
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

if quiz and st.session_state.quiz_finished:
    correct_count = sum(1 for a in st.session_state.quiz_answers if a["correct"])
    total = len(quiz)
    if correct_count == total:
        message = "Flawless execution. Senior DBA material."
    elif correct_count > total / 2:
        message = "Solid performance. Minor optimization needed."
    else:
        message = "Query execution failed. Time to review the docs."

    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        st.markdown(
            f"""
            <div class="glass-card" style="text-align:center;">
                <h2 style="font-weight:800; font-size:1.8rem; color:#0f172a;">Quiz Complete</h2>
                <div style="font-size:4.5rem; font-weight:800; color:#2563eb; margin:1.5rem 0;">
                    {correct_count}/{total}
                </div>
                <p class="abd-subtitle" style="font-size:1.1rem; margin-bottom:1.5rem;">{message}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Retry Quiz", use_container_width=True, key="quiz_retry_btn"):
            start_quiz()
            st.rerun()

render_footer()
