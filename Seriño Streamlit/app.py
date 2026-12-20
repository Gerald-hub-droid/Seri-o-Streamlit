"""
The Engineer's Hub - application entry point.

Run with:  streamlit run app.py

Pages are registered in core/site.py and live in the `views/` folder. The floating site assistant
(core/assistant.py) is drawn on every page from here. Shared styling lives in core/ui.py and
personal information in core/profile_data.py (shown only on the Profile page).
"""

import streamlit as st

from core.assistant import render_assistant_button
from core.chrome import render_chrome, render_footer
from core.site import PAGES

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon='⚙️',
    layout='wide',
    initial_sidebar_state='expanded',
)

sections = {}
for page in PAGES:
    sections.setdefault(page['section'], []).append(
        st.Page(page['path'], title=page['title'], icon=page['icon'], default=page.get('default', False))
    )

navigation = st.navigation(sections, position='hidden')
render_chrome(navigation)
render_assistant_button(navigation)
navigation.run()
render_footer()
