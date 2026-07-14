"""
styles.py
---------
Re-creates the original app's visual language (index.css + Tailwind
utility classes used throughout the .tsx components) as plain CSS
injected into every Streamlit page, so the Streamlit port looks as
close as possible to the original React + Vite UI:

  - Inter / JetBrains Mono fonts
  - Radial gradient background (sky-blue -> white -> sky-blue)
  - "glass" / "glass-dark" frosted-glass cards with blur + 32px radius
  - Blue-600 primary buttons with soft shadow
  - Same slate/blue/indigo/emerald/rose/amber/purple color palette
  - Sticky top navbar + bottom status footer bar
"""

import streamlit as st

PRIMARY_BLUE = "#2563eb"       # blue-600
PRIMARY_BLUE_HOVER = "#1d4ed8"  # blue-700
INDIGO = "#4f46e5"             # indigo-600
SLATE_900 = "#0f172a"
SLATE_700 = "#334155"
SLATE_500 = "#64748b"


def inject_base_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

        html, body, [class*="css"], .stApp {
            font-family: 'Inter', ui-sans-serif, system-ui, sans-serif !important;
        }

        .stApp {
            background-color: #f8fafc;
            background-image: radial-gradient(circle at top left, #e0f2fe 0%, #ffffff 50%, #f0f9ff 100%);
            background-attachment: fixed;
            color: #0f172a;
        }

        /* Hide default Streamlit chrome so the custom navbar/footer read as the real UI */
        [data-testid="stSidebar"] { display: none !important; }
        [data-testid="collapsedControl"] { display: none !important; }
        header[data-testid="stHeader"] { background: transparent; height: 0; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 2rem !important;
            max-width: 1280px;
        }

        /* ---- Glass cards ---- */
        .glass-card {
            background: rgba(255,255,255,0.40);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(255,255,255,0.60);
            box-shadow: 0 1px 2px 0 rgba(0,0,0,0.05);
            border-radius: 32px;
            padding: 2rem;
        }
        .glass-card-sm { padding: 1.5rem; }

        /* ---- Navbar ---- */
        .abd-navbar {
            position: sticky; top: 0; z-index: 999;
            background: rgba(255,255,255,0.70);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(255,255,255,0.40);
            box-shadow: 0 1px 2px 0 rgba(0,0,0,0.05);
            padding: 0.9rem 1.5rem;
            margin: -1rem -1rem 2rem -1rem;
            display: flex; align-items: center; justify-content: space-between;
        }
        .abd-brand { display: flex; align-items: center; gap: 0.5rem; text-decoration: none; }
        .abd-brand-badge {
            width: 32px; height: 32px; background: #2563eb; border-radius: 10px;
            display: flex; align-items: center; justify-content: center;
            box-shadow: 0 10px 15px -3px rgba(191,219,254,0.7);
            color: white; font-weight: 800; font-size: 1.1rem;
        }
        .abd-brand-title { font-weight: 800; color: #1e293b; font-size: 1.25rem; letter-spacing: -0.02em; }

        /* Nav pills rendered via page_link get restyled here */
        div[data-testid="stPageLink"] {
            border-radius: 12px !important;
        }
        div[data-testid="stPageLink"] p {
            font-size: 0.85rem !important;
            font-weight: 600 !important;
        }

        .abd-navlink-active {
            background: rgba(219,234,254,0.5);
            color: #1d4ed8 !important;
            font-weight: 700;
            border-radius: 12px;
            padding: 0.5rem 1rem;
            font-size: 0.85rem;
        }
        .abd-navlink {
            color: #64748b;
            font-weight: 500;
            border-radius: 12px;
            padding: 0.5rem 1rem;
            font-size: 0.85rem;
        }

        /* ---- Buttons ---- */
        .stButton > button {
            background: #2563eb !important;
            color: white !important;
            border: none !important;
            border-radius: 16px !important;
            font-weight: 700 !important;
            padding: 0.75rem 1.75rem !important;
            box-shadow: 0 4px 6px -1px rgba(191,219,254,0.8) !important;
            transition: all 0.2s ease-in-out !important;
        }
        .stButton > button:hover {
            background: #1d4ed8 !important;
            transform: translateY(-1px);
        }
        .stButton > button:disabled {
            opacity: 0.5 !important;
        }
        .abd-secondary-btn button {
            background: white !important;
            color: #334155 !important;
            border: 1px solid #e2e8f0 !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
        }
        .abd-secondary-btn button:hover {
            background: #f8fafc !important;
        }
        .abd-indigo-btn button {
            background: #4f46e5 !important;
            box-shadow: 0 4px 6px -1px rgba(199,210,254,0.8) !important;
        }
        .abd-indigo-btn button:hover { background: #4338ca !important; }
        .abd-dark-btn button {
            background: #1e293b !important;
            box-shadow: 0 4px 6px -1px rgba(203,213,225,0.6) !important;
        }
        .abd-dark-btn button:hover { background: #334155 !important; }

        /* ---- Inputs ---- */
        .stSelectbox div[data-baseweb="select"] > div,
        .stTextInput input, .stTextArea textarea {
            background: white !important;
            border: 1px solid #e2e8f0 !important;
            border-radius: 16px !important;
            font-weight: 500 !important;
            color: #1e293b !important;
        }
        label, .stSelectbox label, .stTextInput label, .stTextArea label {
            font-weight: 700 !important;
            color: #334155 !important;
            font-size: 0.875rem !important;
        }

        /* ---- Typography helpers ---- */
        .abd-h1 { font-size: 2.5rem; font-weight: 800; letter-spacing: -0.03em; color: #0f172a; margin-bottom: 0.25rem; }
        .abd-subtitle { color: #64748b; font-weight: 500; }
        .abd-badge-blue {
            display: inline-flex; align-items: center; gap: 0.5rem;
            background: rgba(219,234,254,0.5); border: 1px solid #bfdbfe;
            border-radius: 999px; padding: 0.25rem 0.9rem;
            font-size: 0.65rem; font-weight: 800; color: #1e40af;
            text-transform: uppercase; letter-spacing: 0.15em;
        }
        .abd-pulse-dot {
            width: 8px; height: 8px; background: #2563eb; border-radius: 999px;
            display: inline-block; animation: abd-pulse 1.6s infinite;
        }
        @keyframes abd-pulse { 0%,100%{opacity:1;} 50%{opacity:0.3;} }

        code, .abd-code {
            font-family: 'JetBrains Mono', ui-monospace, monospace !important;
        }
        .abd-code-block {
            background: #1e293b; color: #93c5fd; padding: 1rem; border-radius: 16px;
            font-family: 'JetBrains Mono', monospace; font-size: 0.85rem;
            white-space: pre-wrap; box-shadow: inset 0 2px 4px rgba(0,0,0,0.3);
            overflow-x: auto;
        }

        .abd-footer {
            height: 3rem; background: rgba(255,255,255,0.4);
            border-top: 1px solid rgba(255,255,255,0.6);
            display: flex; align-items: center; justify-content: space-between;
            padding: 0 1.5rem; margin: 2rem -1rem -1rem -1rem;
            font-size: 0.65rem; color: #94a3b8; font-weight: 500;
        }

        /* Chat bubbles for interview page */
        .abd-chat-user {
            background: #2563eb; color: white; border-radius: 16px 16px 4px 16px;
            padding: 1.1rem; box-shadow: 0 4px 6px -1px rgba(191,219,254,0.8);
        }
        .abd-chat-model {
            background: white; border: 1px solid #e2e8f0; color: #334155;
            border-radius: 16px 16px 16px 4px; padding: 1.1rem;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
