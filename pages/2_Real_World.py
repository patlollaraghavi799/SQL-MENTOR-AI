"""
Python port of src/components/RealWorldPage.tsx
Route: /real-world  ->  POST /api/generate-sql-example
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import generate_sql_example

st.set_page_config(page_title="Real World Examples - SQL Mentor AI", page_icon="💼", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/2_Real_World.py")

COMPANIES = ["Amazon", "Netflix", "Hospital", "Banking", "Swiggy", "Uber", "Airbnb"]

st.markdown(
    """
    <div style="text-align:center;">
        <h1 class="abd-h1" style="font-size:2rem;">Real World Examples</h1>
        <p class="abd-subtitle">See how top companies use SQL in their daily operations.</p>
    </div>
    <div style="height:1rem"></div>
    """,
    unsafe_allow_html=True,
)

_, mid, _ = st.columns([1, 2, 1])
with mid:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2 = st.columns([2, 1], vertical_alignment="bottom")
    with c1:
        company = st.selectbox("Select Industry/Company", COMPANIES, key="rw_company")
    with c2:
        generate_clicked = st.button("Generate Scenario", use_container_width=True, key="rw_gen_btn")
    st.markdown("</div>", unsafe_allow_html=True)

if generate_clicked:
    st.session_state.rw_error = ""
    st.session_state.rw_result = ""
    with st.spinner("Generating scenario..."):
        try:
            st.session_state.rw_result = generate_sql_example(company)
        except Exception as e:  # noqa: BLE001
            st.session_state.rw_error = str(e)

if st.session_state.rw_error:
    st.markdown(
        f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#dc2626;'
        f'padding:1rem;border-radius:16px;margin:1.5rem 0;font-weight:500;">'
        f'{st.session_state.rw_error}</div>',
        unsafe_allow_html=True,
    )

if st.session_state.rw_result:
    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(
        f'<h2 style="font-weight:800; font-size:1.4rem; color:#1e293b; margin-bottom:1.5rem;">'
        f'💼 Scenario: {company}</h2>',
        unsafe_allow_html=True,
    )
    st.markdown(st.session_state.rw_result)
    st.markdown("</div>", unsafe_allow_html=True)

render_footer()
