"""
state.py
--------
Central place for st.session_state defaults, replacing the React
useState()/useAuth() hooks that used to live inside each component.
No Firebase/auth state is stored -- every feature works without login,
matching lib/AuthContext.tsx's hard-coded guest user.
"""

import streamlit as st

GUEST_USER = {
    "uid": "guest_user",
    "displayName": "SQL Learner",
    "email": "learner@sqlmentor.ai",
    "photoURL": None,
}


def init_state():
    defaults = {
        # Learn page
        "learn_result": None,
        "learn_error": "",
        "learn_loading": False,

        # Real World page
        "rw_result": "",
        "rw_error": "",

        # Challenge page
        "challenge_data": None,
        "challenge_query": "-- Write your SQL query here\n",
        "challenge_evaluation": None,
        "challenge_error": "",

        # Quiz page
        "quiz_questions": None,
        "quiz_current": 0,
        "quiz_selected": None,
        "quiz_answers": [],
        "quiz_show_result": False,
        "quiz_finished": False,
        "quiz_error": "",

        # Evaluate page
        "eval_result": None,
        "eval_error": "",

        # Interview page
        "interview_messages": [
            {
                "role": "model",
                "content": (
                    "Hello! I'm your AI technical interviewer. Today we'll be "
                    "covering SQL and database design. I'll ask you a few "
                    "questions, and evaluate your responses. Ready to begin?"
                ),
            }
        ],

        # User (guest, no auth)
        "user": GUEST_USER,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
