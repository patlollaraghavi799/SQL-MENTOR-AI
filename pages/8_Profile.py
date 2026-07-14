"""
Python port of src/components/ProfilePage.tsx
Route: /profile
No login is required -- this shows the same guest profile that
lib/AuthContext.tsx hard-codes in the original app.
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state

st.set_page_config(page_title="My Profile - SQL Mentor AI", page_icon="👤", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/8_Profile.py")

user = st.session_state.user

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">My Profile</h1>
        <p class="abd-subtitle">Manage your personal information and preferences.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
avatar_col, info_col = st.columns([1, 3], vertical_alignment="center")
with avatar_col:
    st.markdown(
        """
        <div style="width:128px;height:128px;border-radius:999px;background:#dbeafe;
                    border:4px solid white; box-shadow:0 20px 25px -5px rgba(0,0,0,0.1);
                    display:flex;align-items:center;justify-content:center;color:#3b82f6;
                    font-size:2.5rem;">👤</div>
        """,
        unsafe_allow_html=True,
    )
with info_col:
    st.markdown(
        f"""
        <h2 style="font-weight:800; font-size:1.8rem; color:#1e293b; margin-bottom:0.5rem;">
            {user["displayName"]}
        </h2>
        <div style="color:#64748b; font-weight:500; margin-bottom:1rem;">✉️ {user["email"]}</div>
        <div style="display:flex; gap:1rem; flex-wrap:wrap;">
            <div style="background:#eff6ff; color:#1d4ed8; padding:0.6rem 1.2rem;
                        border-radius:16px; font-weight:800; display:inline-flex;
                        align-items:center; gap:0.5rem;">🏅 Pro Member</div>
            <div style="background:#ecfdf5; color:#047857; padding:0.6rem 1.2rem;
                        border-radius:16px; font-weight:800; display:inline-flex;
                        align-items:center; gap:0.5rem;">⏱️ Joined 2026</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)

render_footer()
