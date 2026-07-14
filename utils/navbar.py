"""
navbar.py
---------
Python port of App.tsx's <Layout>/<NavLink> and UserProfile.tsx.

Since every feature must work without login (Firebase Auth removed,
see lib/AuthContext.tsx which already hard-codes a guest user in the
original code), the nav links that used to be gated behind
`{user && (...)}` are now always visible.
"""

import streamlit as st

NAV_ITEMS = [
    ("app.py", "🏠", "Home"),
    ("pages/1_Learn.py", "📖", "Learn"),
    ("pages/2_Real_World.py", "💼", "Real World"),
    ("pages/3_Challenge.py", "🎯", "Challenge"),
    ("pages/4_Quiz.py", "❓", "Quiz"),
    ("pages/5_Evaluate.py", "✅", "Evaluate"),
    ("pages/6_Interview.py", "💬", "Interview"),
]

PROFILE_ITEMS = [
    ("pages/8_Profile.py", "👤", "My Profile"),
    ("pages/7_Leaderboard.py", "🏆", "Leaderboard"),
    ("pages/9_My_Learning.py", "📘", "My Learning"),
]


def render_navbar(active_path: str):
    """Renders the sticky top navbar. active_path should match one of the
    file paths used above (e.g. 'app.py' or 'pages/1_Learn.py')."""

    st.markdown('<div class="abd-navbar">', unsafe_allow_html=True)
    brand_col, nav_col, profile_col = st.columns([2.2, 5.5, 1.3], vertical_alignment="center")

    with brand_col:
        st.markdown(
            """
            <a href="/" target="_self" class="abd-brand">
                <div class="abd-brand-badge">S</div>
                <span class="abd-brand-title">SQL Mentor AI</span>
            </a>
            """,
            unsafe_allow_html=True,
        )

    with nav_col:
        cols = st.columns(len(NAV_ITEMS))
        for c, (path, icon, label) in zip(cols, NAV_ITEMS):
            with c:
                st.page_link(path, label=label, icon=icon, use_container_width=True)

    with profile_col:
        with st.popover("👤", use_container_width=True):
            st.markdown("**SQL Learner**")
            st.caption("learner@sqlmentor.ai")
            st.divider()
            for path, icon, label in PROFILE_ITEMS:
                st.page_link(path, label=label, icon=icon)

    st.markdown("</div>", unsafe_allow_html=True)

    # Highlight the active link (best-effort CSS-based emphasis via caption)
    _ = active_path  # kept for readability / future use


def render_footer():
    st.markdown(
        """
        <div class="abd-footer">
            <div>
                <span style="text-transform:uppercase;">System Status:
                    <span style="color:#10b981;">Online</span>
                </span>
                &nbsp;&nbsp;
                <span style="text-transform:uppercase;">Gemini API:
                    <span style="color:#3b82f6; font-weight:700; font-style:italic;">Ultra Ready</span>
                </span>
            </div>
            <div>© 2026 SQL Mentor AI Inc.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
