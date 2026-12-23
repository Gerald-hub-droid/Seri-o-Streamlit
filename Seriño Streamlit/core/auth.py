"""Shared session and authentication helpers."""

import streamlit as st


def perform_logout() -> None:
    """Clear session/query state, queue the logout loader, and return to the welcome screen."""
    st.session_state.clear()
    st.query_params.clear()
    st.session_state["app_initialized"] = True
    st.session_state["welcome_completed"] = False
    st.session_state["pending_loader"] = {
        "message": "SIGNING OUT OF ENGINEER'S HUB",
        "subtitle": "Ending session & returning to welcome screen",
        "duration": 0.75,
    }
    st.toast("You have been logged out.")
    st.rerun()
