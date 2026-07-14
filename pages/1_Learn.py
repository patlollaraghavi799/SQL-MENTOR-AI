"""
Python port of src/components/LearnSQLPage.tsx
Route: /learn  ->  POST /api/explain-concept
"""

import streamlit as st

from utils.styles import inject_base_css
from utils.navbar import render_navbar, render_footer
from utils.state import init_state
from utils.gemini_client import explain_concept

st.set_page_config(page_title="Learn SQL Concepts - SQL Mentor AI", page_icon="📖", layout="wide")

init_state()
inject_base_css()
render_navbar(active_path="pages/1_Learn.py")

CATEGORIES = {
    "Basic Selection": ["SELECT", "WHERE", "ORDER BY", "LIMIT"],
    "Joins": ["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN", "CROSS JOIN"],
    "Aggregation": ["GROUP BY", "HAVING", "COUNT", "SUM", "AVG", "MAX", "MIN"],
    "Subqueries": ["WHERE IN", "EXISTS", "Correlated Subqueries", "Common Table Expressions (CTE)"],
    "Window Functions": ["ROW_NUMBER()", "RANK()", "DENSE_RANK()", "LEAD()", "LAG()"],
    "Data Manipulation (DML)": ["INSERT", "UPDATE", "DELETE"],
    "Data Definition (DDL)": ["CREATE TABLE", "ALTER TABLE", "DROP TABLE"],
}

st.markdown(
    """
    <h1 class="abd-h1" style="font-size:2rem;">Learn SQL Concepts</h1>
    <p class="abd-subtitle" style="margin-bottom:1.5rem;">
        Select a category and concept to get an AI-powered explanation.
    </p>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns([2, 2, 1.2], vertical_alignment="bottom")
    with c1:
        category = st.selectbox("Category", list(CATEGORIES.keys()), key="learn_category")
    with c2:
        concept = st.selectbox("Concept", CATEGORIES[category], key=f"learn_concept_{category}")
    with c3:
        explain_clicked = st.button("Explain", use_container_width=True, key="learn_explain_btn")
    st.markdown("</div>", unsafe_allow_html=True)

if explain_clicked:
    st.session_state.learn_error = ""
    st.session_state.learn_result = None
    with st.spinner("Compiling explanation..."):
        try:
            st.session_state.learn_result = explain_concept(category, concept)
        except Exception as e:  # noqa: BLE001
            st.session_state.learn_error = str(e)

if st.session_state.learn_error:
    st.markdown(
        f'<div style="background:#fef2f2;border:1px solid #fecaca;color:#dc2626;'
        f'padding:1rem;border-radius:16px;margin:1.5rem 0;font-weight:500;">'
        f'{st.session_state.learn_error}</div>',
        unsafe_allow_html=True,
    )

result = st.session_state.learn_result
if result:
    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(
        '<h3 style="font-weight:800; font-size:1.25rem; color:#1e293b; margin-bottom:1rem;">📖 Explanation</h3>',
        unsafe_allow_html=True,
    )
    st.markdown(f'<p style="color:#475569; font-size:1.05rem; line-height:1.7;">{result.get("explanation", "")}</p>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2, gap="medium")
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">💻 Syntax</h3>', unsafe_allow_html=True)
        st.markdown(f'<div class="abd-code-block">{result.get("syntax", "")}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">💡 Example</h3>', unsafe_allow_html=True)
        st.markdown(result.get("example", ""))
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)
    col3, col4 = st.columns(2, gap="medium")
    with col3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">⚠️ Common Mistakes</h3>', unsafe_allow_html=True)
        st.markdown(f'<p style="color:#475569; line-height:1.7;">{result.get("commonMistakes", "")}</p>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown('<h3 style="font-weight:800; color:#1e293b; margin-bottom:1rem;">💼 Interview Tips</h3>', unsafe_allow_html=True)
        st.markdown(f'<p style="color:#475569; line-height:1.7;">{result.get("interviewTips", "")}</p>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

render_footer()
