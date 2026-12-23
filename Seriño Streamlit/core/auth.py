"""Shared session and authentication helpers."""

import streamlit as st


def perform_logout() -> None:
    """Clear session/query state and return to the welcome screen."""

    preserved_initialized = st.session_state.get(
        "app_initialized",
        True,
    )

    # Clear all existing session data.
    for key in list(st.session_state.keys()):
        if key != "pending_loader":
            del st.session_state[key]

    # Clear URL query parameters.
    st.query_params.clear()

    # Preserve application initialization.
    st.session_state["app_initialized"] = preserved_initialized

    # Return the user to the welcome screen.
    st.session_state["welcome_completed"] = False

    # Schedule the logout loading screen.
    st.session_state["pending_loader"] = {
        "message": "SIGNING OUT OF ENGINEER'S HUB",
        "subtitle": "Ending session & returning to welcome screen",
        "duration": 0.6,
    }

    st.rerun()
