"""
Python port of src/components/LeaderboardPage.tsx
Route: /leaderboard  (static demo data, same as the original React component)
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state

st.set_page_config(page_title="Global Leaderboard - SQL Mentor AI", page_icon="🏆", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/7_Leaderboard.py")

LEADERS = [
    {"rank": 1, "name": "Alex Johnson", "score": 14500},
    {"rank": 2, "name": "Sarah Chen", "score": 13200},
    {"rank": 3, "name": "Mike Database", "score": 12850},
    {"rank": 4, "name": "Emily Query", "score": 11400},
    {"rank": 5, "name": "David Data", "score": 10900},
]

RANK_STYLE = {
    1: ("#fef3c7", "#d97706", "🏆"),
    2: ("#e2e8f0", "#475569", "🏆"),
    3: ("#ffedd5", "#c2410c", "🏆"),
}

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">Global Leaderboard</h1>
        <p class="abd-subtitle">Compete with other learners and climb the ranks.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

_, mid, _ = st.columns([1, 3, 1])
with mid:
    st.markdown('<div class="glass-card" style="padding:0; overflow:hidden;">', unsafe_allow_html=True)
    st.markdown(
        """
        <div style="background:rgba(248,250,252,0.8); padding:1rem 2rem;
                    border-bottom:1px solid #f1f5f9; display:flex; justify-content:space-between;
                    font-size:0.8rem; font-weight:800; color:#64748b; text-transform:uppercase;
                    letter-spacing:0.1em;">
            <span>Rank &amp; Player</span><span>Total XP</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    for leader in LEADERS:
        bg, fg, icon = RANK_STYLE.get(leader["rank"], ("transparent", "#94a3b8", None))
        rank_display = icon if leader["rank"] <= 3 else f'#{leader["rank"]}'
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:1.4rem 2rem; border-bottom:1px solid #f8fafc;">
                <div style="display:flex; align-items:center; gap:1.5rem;">
                    <div style="width:40px;height:40px;border-radius:999px;display:flex;
                                align-items:center;justify-content:center;font-weight:800;
                                font-size:1.1rem; background:{bg}; color:{fg};">
                        {rank_display}
                    </div>
                    <div style="display:flex;align-items:center;gap:1rem;">
                        <div style="width:44px;height:44px;border-radius:999px;background:#e2e8f0;
                                    display:flex;align-items:center;justify-content:center;
                                    font-weight:800;color:#64748b;border:2px solid white;
                                    box-shadow:0 1px 2px rgba(0,0,0,0.08);">
                            {leader["name"][0]}
                        </div>
                        <span style="font-weight:800; color:#1e293b; font-size:1.05rem;">{leader["name"]}</span>
                    </div>
                </div>
                <div style="font-weight:800; color:#2563eb; background:#eff6ff;
                            padding:0.5rem 1rem; border-radius:16px;">
                    {leader["score"]:,} XP
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

render_footer()
