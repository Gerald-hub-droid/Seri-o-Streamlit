"""
The Engineer's Hub - application entry point.

Run with:  streamlit run app.py

Pages are registered in core/site.py and live in the `views/` folder. The floating site assistant
(core/assistant.py) is drawn on every page from here. Shared styling lives in core/ui.py and
personal information in core/profile_data.py (shown only on the Profile page).
"""

from pathlib import Path

import streamlit as st

from core.assistant import render_assistant_button
from core.site import PAGES

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon='⚙️',
    layout='wide',
    initial_sidebar_state='expanded',
)

LOGO = Path(__file__).resolve().parent / 'assets' / 'logo.svg'
st.logo(LOGO, icon_image=LOGO)

sections = {}
for page in PAGES:
    sections.setdefault(page['section'], []).append(
        st.Page(page['path'], title=page['title'], icon=page['icon'], default=page.get('default', False))
    )

navigation = st.navigation(sections, position='top')
render_assistant_button(navigation)
st.sidebar.caption("The Engineer's Hub · v2.1")
navigation.run()
