"""Shared session and authentication helpers."""

import streamlit as st

from core.ui import show_loading_screen


def perform_logout() -> None:
    """Clear session/query state and return to the welcome screen."""
    show_loading_screen(
        message="Signing out...",
        subtext="Ending session & returning to welcome screen",
        duration=1.35,
        steps=(
            "Closing active session...",
            "Clearing workspace & query state...",
            "Returning to welcome screen...",
        ),
    )
    st.session_state.clear()
    st.query_params.clear()
    st.session_state["app_initialized"] = True
    st.session_state["welcome_completed"] = False
    st.toast("You have been logged out.")
    st.rerun()
