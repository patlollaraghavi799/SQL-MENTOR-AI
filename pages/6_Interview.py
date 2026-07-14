"""
Python port of src/components/InterviewModePage.tsx
Route: /interview  ->  POST /api/generate-interview
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import generate_interview_response

st.set_page_config(page_title="Mock Interview - SQL Mentor AI", page_icon="💬", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/6_Interview.py")

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">Mock Interview</h1>
        <p class="abd-subtitle">Chat with an AI recruiter to test your SQL knowledge under pressure.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

_, mid, _ = st.columns([0.3, 5, 0.3])
with mid:
    st.markdown('<div class="glass-card" style="padding:1.5rem;">', unsafe_allow_html=True)

    chat_container = st.container(height=440)
    with chat_container:
        for msg in st.session_state.interview_messages:
            is_user = msg["role"] == "user"
            avatar = "🧑" if is_user else "🤖"
            bubble_class = "abd-chat-user" if is_user else "abd-chat-model"
            align = "flex-end" if is_user else "flex-start"
            row_dir = "row-reverse" if is_user else "row"

            st.markdown(
                f"""
                <div style="display:flex; flex-direction:{row_dir}; gap:0.75rem;
                            align-items:flex-start; margin-bottom:1.25rem; max-width:85%;
                            margin-left:{'auto' if is_user else '0'};
                            margin-right:{'0' if is_user else 'auto'};">
                    <div style="width:36px;height:36px;border-radius:12px;flex-shrink:0;
                                display:flex;align-items:center;justify-content:center;
                                background:{'#2563eb' if is_user else 'white'};
                                border:{'none' if is_user else '1px solid #e2e8f0'};
                                font-size:1.1rem;">{avatar}</div>
                    <div class="{bubble_class}">{msg["content"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("</div>", unsafe_allow_html=True)

    with st.form("interview_form", clear_on_submit=True, border=False):
        fc1, fc2 = st.columns([5, 1])
        with fc1:
            user_input = st.text_input(
                "Your response", placeholder="Type your response...",
                label_visibility="collapsed", key="interview_input",
            )
        with fc2:
            send_clicked = st.form_submit_button("Send ➤", use_container_width=True)

if send_clicked and user_input.strip():
    st.session_state.interview_messages.append({"role": "user", "content": user_input})
    with st.spinner("Interviewer is typing..."):
        try:
            reply = generate_interview_response(st.session_state.interview_messages)
            st.session_state.interview_messages.append({"role": "model", "content": reply})
        except Exception:  # noqa: BLE001
            st.session_state.interview_messages.append(
                {"role": "model", "content": "**Error:** Failed to connect to the interviewer. Please try again."}
            )
    st.rerun()

render_footer()
