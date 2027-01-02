
"""Site chrome drawn on every page: header, navigation bar, and footer."""

import streamlit as st

from core.auth import perform_logout
from core.site import PAGES, page_by_key, page_by_title


# ============================================================
# NAVIGATION DROPDOWNS
# ============================================================

DROPDOWNS = [
    ('Tools', ':material/build:', [
        'unit', 'currency', 'bmi'
    ]),

    ('Reference & Knowledge', ':material/menu_book:', [
        'periodic_table', 'flags'
    ]),

    ('Interests', ':material/interests:', [
        'chess', 'pokemon', 'sudoku'
    ]),
]


# ============================================================
# SHARED CHROME CSS
# ============================================================

CHROME_CSS = """

/* ============================================================
   HIDE STREAMLIT DEFAULT INTERFACE
   ============================================================ */

header[data-testid="stHeader"],
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stExpandSidebarButton"],
[data-testid="stSidebarCollapseButton"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
#MainMenu,
footer {
    display: none !important;
}

html,
body,
.stApp,
[data-testid="stMain"],
section.stMain {
    overflow-x: hidden !important;
}

.block-container {
    padding-top: 0 !important;
    padding-bottom: 0 !important;
    padding-left: 24px !important;
    padding-right: 24px !important;
    max-width: 1180px !important;
    box-sizing: border-box !important;
}


/* ============================================================
   HEADER BAND
   ============================================================ */

.site-header {
    margin-left: calc(50% - 50vw);
    width: 100vw;
    background: linear-gradient(90deg, #0b1120, #10244a);
    border-bottom: 1px solid #1f2d4d;
}

.sh-inner {
    max-width: 1180px;
    margin: 0 auto;
    padding: 16px 24px;
    display: flex;
    align-items: center;
    gap: 14px;
}

.sh-logo {
    width: 42px;
    height: 42px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 22px;
    background: linear-gradient(135deg, #3b82f6, #06b6d4);
    box-shadow: 0 6px 18px rgba(59,130,246,.35);
}

.sh-title {
    font-size: 1.2rem;
    font-weight: 800;
    color: #fff;
    line-height: 1.15;
    letter-spacing: -0.01em;
}

.sh-tag {
    font-size: .82rem;
    color: #8fa3c7;
}


/* ============================================================
   FULL-WIDTH NAVIGATION BAR
   ============================================================ */

.st-key-topnav {
    position: relative;
    left: 50%;
    transform: translateX(-50%);

    width: 100vw !important;
    min-width: 100vw !important;
    max-width: 100vw !important;

    box-sizing: border-box !important;

    background: #0d1830;
    border-bottom: 1px solid #1f2d4d;

    padding: 6px max(24px, calc((100vw - 1180px) / 2)) !important;

    margin-top: 15px !important;
    margin-left: 0 !important;
}

/* Ensure navigation content fills its available width */

.st-key-topnav > div {
    width: 100% !important;
    max-width: 100% !important;
}


/* ============================================================
   FULL-WIDTH STICKY NAVIGATION
   ============================================================ */

[data-testid="stLayoutWrapper"]:has(> .st-key-topnav) {
    position: sticky !important;
    top: 0 !important;
    z-index: 9999 !important;

    width: 100vw !important;
    max-width: 100vw !important;

    margin-left: calc(50% - 50vw) !important;
    background: #0d1830 !important;

    border-bottom: 1px solid #1f2d4d;
}

/* Navigation background and contents */

.st-key-topnav {
    position: relative !important;
    left: auto !important;
    transform: none !important;

    width: 100% !important;
    min-width: 100% !important;
    max-width: 100% !important;

    box-sizing: border-box !important;
    margin: 0 !important;

    background: transparent !important;
    border: none !important;

    padding: 6px max(24px, calc((100vw - 1180px) / 2)) !important;
}


/* Compact navigation spacing */

[data-testid="stMainBlockContainer"]
[data-testid="stVerticalBlock"]:has(
    > [data-testid="stLayoutWrapper"] > .st-key-topnav
) {
    gap: 0 !important;
}


/* ============================================================
   NAVIGATION COLUMNS
   ============================================================ */

.st-key-topnav [data-testid="stHorizontalBlock"] {
    width: 100% !important;
    flex-wrap: nowrap !important;
    gap: 0 !important;
    align-items: center;
}

.st-key-topnav [data-testid="stColumn"],
.st-key-topnav [data-testid="column"] {
    min-width: 0 !important;
    position: relative;
}


/* ============================================================
   ANGLED NAVIGATION DIVIDERS
   ============================================================ */

.st-key-topnav [data-testid="stColumn"]:nth-child(-n+4)::after,
.st-key-topnav [data-testid="column"]:nth-child(-n+4)::after {
    content: '';
    position: absolute;
    right: 0;
    top: 50%;
    height: 26px;
    border-right: 1px solid #3a5586;
    transform: translateY(-50%) skew(-20deg);
    pointer-events: none;
}


/* ============================================================
   CLEAN NAVIGATION BUTTONS
   ============================================================ */

/* Home, Tools, Engineering, Interests, Profile and Log Out */

.st-key-topnav a[data-testid="stPageLink-NavLink"],
.st-key-topnav [data-testid="stPopover"] button,
.st-key-topnav .st-key-nav_logout_button button {

    background: transparent !important;
    border: none !important;
    border-radius: 6px !important;

    padding: 9px 13px !important;

    color: #cbd5e1 !important;
    font-weight: 600 !important;

    justify-content: center !important;
    box-shadow: none !important;

    min-height: 0 !important;
    white-space: nowrap !important;
}

/* Hover state */

.st-key-topnav a[data-testid="stPageLink-NavLink"]:hover,
.st-key-topnav [data-testid="stPopover"] button:hover,
.st-key-topnav .st-key-nav_logout_button button:hover {
    background: rgba(59, 130, 246, 0.14) !important;
    color: #ffffff !important;
}

/* Active navigation */

.st-key-topnav a[aria-current="page"],
.st-key-nav_tools_on [data-testid="stPopover"] button,
.st-key-nav_engineering_on [data-testid="stPopover"] button,
.st-key-nav_interests_on [data-testid="stPopover"] button,
.st-key-nav_profile_on [data-testid="stPopover"] button {
    background: rgba(59, 130, 246, 0.22) !important;
    color: #ffffff !important;
}

/* Log Out hover */

.st-key-topnav .st-key-nav_logout_button button:hover {
    background: rgba(239, 68, 68, 0.14) !important;
    color: #fca5a5 !important;
}


/* ============================================================
   DROPDOWN MENUS
   ============================================================ */

div[data-testid="stPopoverBody"] {
    border: 1px solid #263b60 !important;
    border-radius: 12px !important;
    min-width: 210px;
    max-width: 260px;
    overflow: visible;
}


/* ============================================================
   HIDE PROFILE DROPDOWN WHILE SIGNING OUT
   ============================================================ */

body:has(.engineering-loader) div[data-testid="stPopoverBody"] {
    display: none !important;
}


/* ============================================================
   FOOTER
   ============================================================ */

.site-footer {
    margin-left: calc(50% - 50vw);
    width: 100vw;
    margin-top: 48px;
    padding: 64px 0 30px;
    background: #080e1f;
    clip-path: polygon(0 34px, 100% 0, 100% 100%, 0 100%);
}

.sf-inner {
    max-width: 1180px;
    margin: 0 auto;
    padding: 0 96px 0 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
    color: #8fa3c7;
    font-size: .85rem;
}

.sf-inner b {
    color: #fff;
}


/* ============================================================
   RESPONSIVE NAVIGATION
   ============================================================ */

@media (max-width: 640px) {

    .sh-tag {
        display: none;
    }

    .sh-inner {
        padding: 12px 16px;
    }

    .st-key-topnav {
        padding: 4px 6px !important;
    }

    .st-key-topnav [data-testid="stHorizontalBlock"] {
        overflow-x: auto !important;
    }

    .st-key-topnav [data-testid="stColumn"],
    .st-key-topnav [data-testid="column"] {
        flex: 1 1 auto !important;
        width: auto !important;
        min-width: max-content !important;
    }

    /* Hide only the spacer column, not the Interests dropdown. */

    .st-key-topnav [data-testid="stColumn"]:nth-child(5),
    .st-key-topnav [data-testid="column"]:nth-child(5) {
        display: none !important;
    }

    .st-key-topnav [data-testid="stColumn"]::after,
    .st-key-topnav [data-testid="column"]::after {
        display: none !important;
    }

    .st-key-topnav a[data-testid="stPageLink-NavLink"],
    .st-key-topnav [data-testid="stPopover"] button,
    .st-key-topnav .st-key-nav_logout_button button {
        padding: 8px 8px !important;
        font-size: .82rem;
        white-space: nowrap;
    }

    .st-key-topnav a[data-testid="stPageLink-NavLink"] p,
    .st-key-topnav [data-testid="stPopover"] button p {
        white-space: nowrap;
    }

    .sf-inner {
        padding: 0 84px 0 16px;
    }
}

"""


# ============================================================
# HEADER
# ============================================================

def render_header():

    st.markdown(
        f'<style>{CHROME_CSS}</style>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="site-header">'
        '<div class="sh-inner">'
        '<div class="sh-logo">⚙️</div>'
        '<div>'
        '<div class="sh-title">The Engineer\'s Hub</div>'
        '<div class="sh-tag">'
        'Engineering tools, a Pokédex, chess and more'
        '</div>'
        '</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# NAVIGATION
# ============================================================

def render_nav(current_page):

    current = (
        page_by_title(getattr(current_page, 'title', ''))
        or PAGES[0]
    )

    home = page_by_key('home')
    profile = page_by_key('profile')

    with st.container(key='topnav'):

        # Six columns:
        # Home | Tools | Engineering | Interests | Settings | Profile/Logout

        cols = st.columns(
            [0.8, 1.05, 1.25, 1.1, 1.8, 1.8],
            vertical_alignment='center',
        )

        # HOME
        with cols[0]:
            with st.container(key='nav_home'):
                st.page_link(
                    home['path'],
                    label='Home',
                    icon=':material/home:',
                    width='stretch',
                )

        # TOOLS, ENGINEERING AND INTERESTS
        for col, (label, icon, keys) in zip(
            cols[1:4],
            DROPDOWNS,
        ):
            active = current['key'] in keys

            with col:
                with st.container(
                    key=f"nav_{label.lower()}_{'on' if active else 'off'}"
                ):
                    with st.popover(
                        label,
                        icon=icon,
                        width='stretch',
                    ):
                        for key in keys:
                            page = page_by_key(key)

                            if page:
                                st.page_link(
                                    page['path'],
                                    label=page['title'],
                                    icon=page['icon'],
                                    width='stretch',
                                )

        # SETTINGS
        with cols[4]:
            settings = page_by_key('settings')
            if settings:
                with st.container(
                    key=f"nav_settings_{'on' if current['key'] == 'settings' else 'off'}"
                ):
                    st.page_link(
                        settings['path'],
                        label=settings['title'],
                        icon=':material/settings:',
                        width='stretch',
                    )

        # PROFILE AND LOG OUT
        with cols[5]:

            profile_col, logout_col = st.columns(
                [1, 1.15],
                vertical_alignment="center",
                gap="small",
            )

            with profile_col:
                with st.container(
                    key=f"nav_profile_{'on' if current['key'] == 'profile' else 'off'}"
                ):
                    st.page_link(
                        profile['path'],
                        label='Profile',
                        icon=':material/person:',
                        width='stretch',
                    )

            with logout_col:
                if st.button(
                    'Log Out',
                    icon=':material/logout:',
                    key='nav_logout_button',
                    width='stretch',
                ):
                    perform_logout()


# ============================================================
# FOOTER
# ============================================================

def render_footer():

    st.markdown(
        '<div class="site-footer">'
        '<div class="sf-inner">'
        '<div><b>⚙️ The Engineer\'s Hub</b></div>'
        '<div>Built with Python and Streamlit · © 2026</div>'
        '</div>'
        '</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# COMPLETE SITE CHROME
# ============================================================

def render_chrome(current_page):
    """Render the shared header and navigation bar."""

    render_header()
    render_nav(current_page)
