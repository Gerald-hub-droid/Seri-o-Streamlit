"""
The Engineer's Hub - application entry point.
"""

# Make shared project packages discoverable on Streamlit Cloud.
# This supports both:
#   1. app.py and core/ in the same directory
#   2. app.py inside a subfolder, with core/ in the repository root
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
REPO_ROOT = APP_DIR.parent

for candidate in (APP_DIR, REPO_ROOT):
    if (candidate / "core" / "__init__.py").is_file() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

import streamlit as st

from core.assistant import render_assistant_button
from core.site import PAGES

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon='⚙️',
    layout='wide',
    initial_sidebar_state='expanded',
)

LOGO = APP_DIR / 'assets' / 'logo.svg'
if LOGO.is_file():
    st.logo(str(LOGO), icon_image=str(LOGO))

sections = {}
for page in PAGES:
    sections.setdefault(page['section'], []).append(
        st.Page(page['path'], title=page['title'], icon=page['icon'], default=page.get('default', False))
    )

navigation = st.navigation(sections)
render_assistant_button(navigation)
st.sidebar.caption("The Engineer's Hub · v2.1")
navigation.run()
