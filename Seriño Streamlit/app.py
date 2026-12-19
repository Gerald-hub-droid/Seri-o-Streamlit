
"""
The Engineer's Hub
W3Schools-inspired navigation with angled top tabs.
"""

from pathlib import Path

import streamlit as st

from core.assistant import render_assistant_button
from core.site import PAGES

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# CUSTOM DESIGN
# --------------------------------------------------

CUSTOM_CSS = """
<style>

/* Main application background */
.stApp {
    background: #0b1220;
    color: #e5edf8;
}

/* Main content area */
[data-testid="stMain"] {
    background: #0b1220;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1450px;
    padding-top: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* Top navigation bar */
[data-testid="stNavigation"] {
    background: #111c2e;
    border-bottom: 2px solid #243b5a;
    padding: 8px 12px;
}

/* Top navigation links */
[data-testid="stNavigation"] a {
    background: #17263d !important;
    color: #cbd8e9 !important;
    padding: 12px 25px !important;
    margin: 3px 2px !important;
    font-weight: 600 !important;
    border: 1px solid #294568 !important;
    border-radius: 0 !important;
    clip-path: polygon(10% 0, 100% 0, 90% 100%, 0 100%);
    transition: all .2s ease;
}

/* Hover effect */
[data-testid="stNavigation"] a:hover {
    background: #1e4d80 !important;
    color: white !important;
}

/* Active navigation tab */
[data-testid="stNavigation"] a[aria-current="page"] {
    background: #0875d1 !important;
    color: white !important;
    border-color: #38a5ff !important;
    box-shadow: 0 0 12px rgba(0, 132, 255, .25);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #101b2d;
    border-right: 1px solid #263b57;
}

[data-testid="stSidebar"] > div:first-child {
    background: #101b2d;
}

/* Sidebar text */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #dce8f7 !important;
}

/* Sidebar navigation links */
[data-testid="stSidebar"] a {
    border-radius: 8px;
    color: #cbd8e9 !important;
    transition: all .2s ease;
}

[data-testid="stSidebar"] a:hover {
    background: #1c3555 !important;
    color: #55b8ff !important;
}

/* Sidebar active link */
[data-testid="stSidebar"] a[aria-current="page"] {
    background: #123e68 !important;
    color: #55b8ff !important;
    border-left: 3px solid #168cff;
}

/* Sidebar divider */
[data-testid="stSidebar"] hr {
    border-color: #263b57;
}

/* General text */
.stApp p,
.stApp label,
.stApp li {
    color: #dce6f3;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #f1f6ff;
}

/* Buttons */
.stButton button {
    border-radius: 9px;
    transition: all .2s ease;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #142238 !important;
    color: #ffffff !important;
    border-color: #345171 !important;
    border-radius: 8px !important;
}

/* Cards and bordered containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 12px;
    border-color: #263d5c;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #0b1220;
}

::-webkit-scrollbar-thumb {
    background: #294568;
    border-radius: 10px;
}

/* Responsive layout */
@media (max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    [data-testid="stNavigation"] a {
        padding: 9px 15px !important;
        font-size: 12px !important;
    }
}

</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# --------------------------------------------------
# LOGO
# --------------------------------------------------

LOGO = Path(__file__).resolve().parent / "assets" / "logo.svg"

if LOGO.exists():
    st.logo(LOGO, icon_image=LOGO)

# --------------------------------------------------
# PAGE NAVIGATION
# --------------------------------------------------

sections = {}

for page in PAGES:
    sections.setdefault(page["section"], []).append(
        st.Page(
            page["path"],
            title=page["title"],
            icon=page["icon"],
            default=page.get("default", False),
        )
    )

navigation = st.navigation(
    sections,
    position="top",
)

# --------------------------------------------------
# FLOATING SITE ASSISTANT
# --------------------------------------------------

render_assistant_button(navigation)

# --------------------------------------------------
# SIDEBAR FOOTER
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.caption("⚙️ The Engineer's Hub · v2.1")

# --------------------------------------------------
# RUN SELECTED PAGE
# --------------------------------------------------

navigation.run()
