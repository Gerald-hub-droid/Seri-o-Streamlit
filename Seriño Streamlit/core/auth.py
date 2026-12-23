"""Shared session and authentication helpers."""

import streamlit as st

from core.ui import render_loading_screen


def perform_logout() -> None:
    """Clear session/query state and return to the welcome screen."""
    render_loading_screen(
        "SIGNING OUT OF ENGINEER'S HUB",
        subtitle="Ending session & returning to welcome screen",
        duration=2.5,
    )
    st.session_state.clear()
    st.query_params.clear()
    st.session_state["app_initialized"] = True
    st.session_state["welcome_completed"] = False
    st.toast("You have been logged out.")
    st.rerun()
