"""
app.py
------
Entry point of the Streamlit app. This is the Python port of:
  - src/App.tsx      (Layout: navbar, background mesh, footer, routing)
  - src/components/HomePage.tsx (the "/" route)

Run with:
    streamlit run app.py
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state

st.set_page_config(
    page_title="SQL Mentor AI",
    page_icon="🗄️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_state()
inject_base_css()
render_navbar(active_path="app.py")

# ---------------------------------------------------------------------------
# Background mesh orbs (fixed top-[-100px] left-[-100px] blue orb,
# bottom-[-100px] right-[-100px] indigo orb)
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div style="position:fixed; top:-100px; left:-100px; width:400px; height:400px;
                background:#93c5fd; border-radius:999px; filter:blur(80px); opacity:0.20;
                pointer-events:none; z-index:0;"></div>
    <div style="position:fixed; bottom:-100px; right:-100px; width:500px; height:500px;
                background:#a5b4fc; border-radius:999px; filter:blur(80px); opacity:0.20;
                pointer-events:none; z-index:0;"></div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Hero + feature grid (HomePage.tsx)
# ---------------------------------------------------------------------------

FEATURES = [
    ("📖", "AI Tutor", "Get complex queries explained in simple terms by our adaptive AI engine.", "pages/1_Learn.py"),
    ("🎯", "Live Challenges", "Solve dynamic problems that evolve based on your current skill level.", "pages/3_Challenge.py"),
    ("💼", "Real Datasets", "Practice on Amazon, Netflix, and Banking schemas used by top tech firms.", "pages/2_Real_World.py"),
    ("❓", "Adaptive Quiz", "Test your knowledge with AI-generated questions tailored to your gaps.", "pages/4_Quiz.py"),
    ("💬", "Mock Interviews", "Simulate technical rounds with an AI recruiter that evaluates your logic.", "pages/6_Interview.py"),
    ("✅", "Answer Feedback", "Submit your answers and get deep technical analysis on performance.", "pages/5_Evaluate.py"),
]

left, right = st.columns([1, 1], gap="large", vertical_alignment="center")

with left:
    st.markdown(
        """
        <div class="abd-badge-blue"><span class="abd-pulse-dot"></span>Powered by Gemini AI</div>
        <h1 class="abd-h1" style="font-size:3.6rem; line-height:1.05; margin-top:1rem;">
            Master SQL<br/>
            <span style="background:linear-gradient(90deg,#2563eb,#6366f1);
                         -webkit-background-clip:text; background-clip:text;
                         color:transparent;">with AI</span>
        </h1>
        <p style="color:#475569; font-size:1.1rem; line-height:1.7; max-width:32rem; margin-top:1rem;">
            Learn SQL concepts, practice real-world problems, prepare for interviews,
            and get instant AI feedback to accelerate your data career.
        </p>
        """,
        unsafe_allow_html=True,
    )
    b1, b2, _ = st.columns([1.3, 1.5, 2])
    with b1:
        if st.button("Start Learning", type="primary", use_container_width=True):
            st.switch_page("pages/1_Learn.py")
    with b2:
        st.markdown('<div class="abd-secondary-btn">', unsafe_allow_html=True)
        if st.button("Try SQL Challenge", use_container_width=True):
            st.switch_page("pages/3_Challenge.py")
        st.markdown("</div>", unsafe_allow_html=True)

with right:
    grid_cols = st.columns(2, gap="medium")
    color_map = {
        "AI Tutor": ("#4f46e5", "#e0e7ff"),
        "Live Challenges": ("#059669", "#d1fae5"),
        "Real Datasets": ("#2563eb", "#dbeafe"),
        "Adaptive Quiz": ("#7c3aed", "#ede9fe"),
        "Mock Interviews": ("#ea580c", "#ffedd5"),
        "Answer Feedback": ("#e11d48", "#ffe4e6"),
    }
    for i, (icon, title, desc, target) in enumerate(FEATURES):
        col = grid_cols[i % 2]
        fg, bg = color_map[title]
        with col:
            st.markdown(
                f"""
                <div class="glass-card glass-card-sm" style="margin-bottom:1rem; min-height:180px;">
                    <div style="width:40px;height:40px;background:{bg};color:{fg};
                                border-radius:16px;display:flex;align-items:center;
                                justify-content:center;font-size:1.2rem;margin-bottom:0.75rem;">
                        {icon}
                    </div>
                    <div style="font-weight:800; color:#1e293b; margin-bottom:0.4rem;">{title}</div>
                    <div style="font-size:0.8rem; color:#64748b; line-height:1.5;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Open", key=f"home_feat_{i}", use_container_width=True):
                st.switch_page(target)

render_footer()
