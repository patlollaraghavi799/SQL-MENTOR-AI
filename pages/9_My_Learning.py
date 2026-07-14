"""
Python port of src/components/LearningPage.tsx
Route: /learning  (static demo progress data, same as the original React component)
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state

st.set_page_config(page_title="My Learning Path - SQL Mentor AI", page_icon="📘", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/9_My_Learning.py")

MODULES = [
    {"title": "SQL Fundamentals", "progress": 100, "status": "completed"},
    {"title": "Filtering & Sorting", "progress": 100, "status": "completed"},
    {"title": "Advanced Joins", "progress": 45, "status": "in-progress"},
    {"title": "Window Functions", "progress": 0, "status": "locked"},
    {"title": "Common Table Expressions", "progress": 0, "status": "locked"},
]

STATUS_STYLE = {
    "completed": ("✅", "#059669", "#d1fae5", "#10b981"),
    "in-progress": ("▶️", "#2563eb", "#dbeafe", "#3b82f6"),
    "locked": ("🔒", "#94a3b8", "#f1f5f9", "#94a3b8"),
}

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">My Learning Path</h1>
        <p class="abd-subtitle">Track your progress through the SQL curriculum.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

_, mid, _ = st.columns([1, 3, 1])
with mid:
    for mod in MODULES:
        icon, fg, bg, bar_color = STATUS_STYLE[mod["status"]]
        is_locked = mod["status"] == "locked"
        opacity = "0.6" if is_locked else "1"
        grayscale = "grayscale(100%)" if is_locked else "none"

        card_col1, card_col2 = st.columns([5, 1], vertical_alignment="center")
        with st.container():
            st.markdown(
                f"""
                <div class="glass-card" style="display:flex; align-items:center; gap:1.5rem;
                            opacity:{opacity}; filter:{grayscale}; margin-bottom:1.2rem;">
                    <div style="width:56px;height:56px;border-radius:16px;flex-shrink:0;
                                display:flex;align-items:center;justify-content:center;
                                font-size:1.6rem; background:{bg}; color:{fg};">{icon}</div>
                    <div style="flex:1;">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.6rem;">
                            <h2 style="font-weight:800; font-size:1.15rem; color:#1e293b; margin:0;">{mod["title"]}</h2>
                            <span style="font-weight:800; font-size:0.85rem; color:#64748b;">{mod["progress"]}%</span>
                        </div>
                        <div style="width:100%; background:#e2e8f0; border-radius:999px; height:0.7rem; overflow:hidden;">
                            <div style="height:100%; border-radius:999px; width:{mod["progress"]}%; background:{bar_color};"></div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if mod["status"] == "in-progress":
                b1, b2, b3 = st.columns([3, 1.3, 3])
                with b2:
                    st.button("Continue ▶️", key=f"continue_{mod['title']}", use_container_width=True)

render_footer()
