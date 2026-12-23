
"""Shared session and authentication helpers."""

import streamlit as st


def perform_logout() -> None:
    """Clear the session and return to the welcome screen."""

    # Preserve startup state
    preserved_initialized = st.session_state.get(
        "app_initialized", True
    )

    # Clear all existing session data
    for key in list(st.session_state.keys()):
        if key != "pending_loader":
            del st.session_state[key]

    # Clear URL parameters
    st.query_params.clear()

    # Reset welcome state
    st.session_state["app_initialized"] = preserved_initialized
    st.session_state["welcome_completed"] = False

    # Prevent the Profile popover from reopening
    st.session_state["logout_requested"] = False

    # Prepare the logout loader
    st.session_state["pending_loader"] = {
        "message": "SIGNING OUT OF ENGINEER'S HUB",
        "subtitle": "Ending session & returning to welcome screen",
        "duration": 0.6,
    }

    st.rerun()
