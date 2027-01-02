"""Personalize Omnimax's appearance and accessibility behavior."""

import streamlit as st

from core.ui import setup_page


def _save_header_motion_preference():
    st.session_state['header_motion_preference'] = (
        st.session_state['_header_motion_selection']
    )


setup_page(
    'settings',
    'Settings',
    'Choose how Omnimax handles motion in its page headers.',
    '⚙️',
    pills=['Appearance', 'Accessibility'],
)

st.subheader('Header motion')
st.write(
    'Choose whether the page-specific header animations follow your device '
    'accessibility setting, always play, or stay still.'
)

st.session_state.setdefault(
    '_header_motion_selection',
    st.session_state.get('header_motion_preference', 'System'),
)

st.segmented_control(
    'Header animations',
    options=['System', 'Always on', 'Off'],
    key='_header_motion_selection',
    on_change=_save_header_motion_preference,
    help=(
        'System respects your device’s Reduce Motion preference. '
        'Always on plays the animations regardless of that preference. '
        'Off disables the header animations.'
    ),
)

st.caption(
    'Your choice applies across pages for this app session. '
    'System is the recommended setting for accessibility.'
)
