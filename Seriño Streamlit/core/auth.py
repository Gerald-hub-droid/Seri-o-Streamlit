"""Shared session and authentication helpers."""

import streamlit as st


def perform_logout() -> None:
    """Clear session/query state and return to the welcome screen."""
    st.session_state.clear()
    st.query_params.clear()
    st.session_state["app_initialized"] = True
    st.session_state["welcome_completed"] = False
    st.toast("You have been logged out.")
    st.rerun()
