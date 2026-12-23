"""Site chrome drawn on every page: header, navigation bar, and footer."""

import streamlit as st

from core.auth import perform_logout
from core.site import PAGES, page_by_key, page_by_title


# ============================================================
# NAVIGATION DROPDOWNS
# ============================================================

DROPDOWNS = [
    ('Tools', ':material/build:', ['unit', 'currency', 'bmi']),
    ('Interests', ':material/interests:', ['chess', 'pokemon']),
]


# ============================================================
# SHARED CHROME CSS
# ============================================================

CHROME_CSS = """

/* Hide Streamlit's default interface */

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
   NAVIGATION BAR
   ============================================================ */

.st-key-topnav {
    margin-left: calc(50% - 50vw);
    width: 100vw !important;
    max-width: none !important;

    background: #0d1830;
    border-bottom: 1px solid #1f2d4d;

    padding: 6px max(12px, calc(50vw - 590px + 12px)) !important;

    /* Lower navigation slightly */
    margin-top: 15px !important;
}

/* Sticky navigation */

[data-testid="stLayoutWrapper"]:has(> .st-key-topnav) {
    position: sticky;
    top: 0;
    z-index: 900;
    margin-bottom: 0 !important;
}

/* Compact navigation spacing */

[data-testid="stMainBlockContainer"]
[data-testid="stVerticalBlock"]:has(
    > [data-testid="stLayoutWrapper"] > .st-key-topnav
) {
    gap: 0 !important;
}

/* Navigation columns */

.st-key-topnav [data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 0 !important;
    align-items: center;
}

.st-key-topnav [data-testid="stColumn"],
.st-key-topnav [data-testid="column"] {
    min-width: 0 !important;
    position: relative;
}

/* Angled dividers */

.st-key-topnav [data-testid="stColumn"]:nth-child(-n+2)::after,
.st-key-topnav [data-testid="column"]:nth-child(-n+2)::after {
    content: '';
    position: absolute;
    right: 0;
    top: 50%;
    height: 24px;
    border-right: 1px solid #3a5586;
    transform: translateY(-50%) rotate(20deg);
    pointer-events: none;
}

/* Navigation links and dropdown buttons */

.st-key-topnav a[data-testid="stPageLink-NavLink"],
.st-key-topnav [data-testid="stPopover"] button {
    background: transparent !important;
    border: none !important;
    border-radius: 8px;
    padding: 8px 14px !important;
    color: #cbd5e1 !important;
    font-weight: 600;
    justify-content: center;
    box-shadow: none !important;
    min-height: 0;
}

/* Hover state */

.st-key-topnav a[data-testid="stPageLink-NavLink"]:hover,
.st-key-topnav [data-testid="stPopover"] button:hover {
    background: rgba(var(--accent-rgb, 59,130,246), 0.16) !important;
    color: #fff !important;
}

/* Active navigation */

.st-key-topnav a[aria-current="page"],
.st-key-nav_tools_on [data-testid="stPopover"] button,
.st-key-nav_interests_on [data-testid="stPopover"] button,
.st-key-nav_profile_on [data-testid="stPopover"] button {
    background: rgba(var(--accent-rgb, 59,130,246), 0.26) !important;
    color: #fff !important;
}

/* Profile button */

.st-key-nav_profile [data-testid="stPopover"] button {
    border: 1px solid #3a5586 !important;
}

.st-key-nav_profile_on [data-testid="stPopover"] button {
    border-color: var(--accent, #10b981) !important;
}

/* Dropdown appearance */

div[data-testid="stPopoverBody"] {
    border-radius: 14px;
    min-width: 210px;
    max-width: 260px;
    overflow: visible;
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

    .st-key-topnav [data-testid="stColumn"],
    .st-key-topnav [data-testid="column"] {
        flex: 1 1 auto !important;
        width: auto !important;
        min-width: max-content !important;
    }

    .st-key-topnav [data-testid="stColumn"]:nth-child(4),
    .st-key-topnav [data-testid="column"]:nth-child(4) {
        display: none !important;
    }

    .st-key-topnav [data-testid="stColumn"]::after,
    .st-key-topnav [data-testid="column"]::after {
        display: none;
    }

    .st-key-topnav a[data-testid="stPageLink-NavLink"],
    .st-key-topnav [data-testid="stPopover"] button {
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
/* Hide profile dropdown while signing out */
body:has(.engineering-loader) div[data-testid="stPopoverBody"] {
    display: none !important;
}
/* Angled Log Out button border */
.st-key-topnav .st-key-nav_logout_button {
    position: relative;
    padding-left: 12px;
    padding-right: 12px;
}

.st-key-topnav .st-key-nav_logout_button button {
    position: relative;
    border: none !important;
    border-radius: 0 !important;
    background: transparent !important;
    color: #cbd5e1 !important;
    box-shadow: none !important;
    font-weight: 600 !important;
    white-space: nowrap !important;
}

/* Angled border on the right */
.st-key-topnav .st-key-nav_logout_button::after {
    content: '';
    position: absolute;
    right: 0;
    top: 50%;
    height: 26px;
    border-right: 1px solid #3a5586;
    transform: translateY(-50%) rotate(20deg);
    pointer-events: none;
}

.st-key-topnav .st-key-nav_logout_button button:hover {
    background: rgba(59, 130, 246, 0.16) !important;
    color: #ffffff !important;
}
/* Unified navigation button appearance */
.st-key-topnav [data-testid="stPageLink"] a,
.st-key-topnav [data-testid="stPopover"] > button,
.st-key-topnav .st-key-nav_logout_button button {
    border: none !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
    color: #cbd5e1 !important;
    font-weight: 600 !important;
    white-space: nowrap !important;
}

/* Hover appearance */
.st-key-topnav [data-testid="stPageLink"] a:hover,
.st-key-topnav [data-testid="stPopover"] > button:hover,
.st-key-topnav .st-key-nav_logout_button button:hover {
    background: rgba(59, 130, 246, 0.16) !important;
    color: #ffffff !important;
}
/* Tools and Interests dropdown buttons */
.st-key-topnav [data-testid="stPopover"] > button {
    width: 100% !important;
    border: none !important;
    border-radius: 0 !important;
    background: transparent !important;
    color: #cbd5e1 !important;
    box-shadow: none !important;
    font-weight: 600 !important;
    justify-content: center !important;
    white-space: nowrap !important;
}

/* Dropdown hover */
.st-key-topnav [data-testid="stPopover"] > button:hover {
    background: rgba(59, 130, 246, 0.16) !important;
    color: #ffffff !important;
}

/* Dropdown menu appearance */
.st-key-topnav [data-testid="stPopoverBody"] {
    border: 1px solid #3a5586 !important;
    border-radius: 10px !important;
    background: #0d1830 !important;
    min-width: 210px;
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

    profile_active = current['key'] == 'profile'

    with st.container(key='topnav'):

        cols = st.columns(
            [0.8, 1.1, 1.2, 2.8, 2.1],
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

        # TOOLS AND INTERESTS
        for col, (label, icon, keys) in zip(
            cols[1:3],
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

                            st.page_link(
                                page['path'],
                                label=page['title'],
                                icon=page['icon'],
                                width='stretch',
                            )

        # PROFILE AND LOG OUT
        
        with cols[4]:
        
            profile_col, logout_col = st.columns(
                [1, 1.15],
                vertical_alignment="center",
                gap="small",
            )
        
            with profile_col:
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
