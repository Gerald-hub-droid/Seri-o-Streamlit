
"""Site chrome drawn on every page: header, navigation bar, and footer."""

import streamlit as st

from core.auth import perform_logout
from core.site import PAGES, page_by_key, page_by_title
from core.ui import THEMES


# ============================================================
# NAVIGATION DROPDOWNS
# ============================================================

DROPDOWNS = [
    ('tools', 'Tools', ':material/build:', [
        'unit', 'currency', 'bmi'
    ]),

    ('knowledge', 'Reference & Knowledge', ':material/menu_book:', [
        'periodic_table', 'flags'
    ]),

    ('interests', 'Interests', ':material/interests:', [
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

.st-key-nav_home_on,
.st-key-nav_tools_on,
.st-key-nav_knowledge_on,
.st-key-nav_interests_on,
.st-key-nav_settings_on,
.st-key-nav_profile_on {
    position: relative !important;
}

.st-key-topnav [data-testid="stElementContainer"]:has(.nav-active-lamp) {
    height: 0 !important;
    min-height: 0 !important;
    overflow: visible !important;
}

.nav-active-lamp {
    position: absolute;
    z-index: 20;
    top: -62px;
    left: 50%;
    width: 36px;
    height: 68px;
    display: block;
    pointer-events: none;
    transform: translateX(-50%);
    transform-origin: 50% 100%;
    filter:
        drop-shadow(0 0 5px var(--lamp-glow))
        drop-shadow(0 0 11px var(--lamp-color));
    animation: lamp-arrive .7s cubic-bezier(.2,.85,.35,1.25) both;
}

.nav-torch-svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}

.torch-flame-outer,
.torch-flame-inner {
    transform-box: fill-box;
    transform-origin: 50% 100%;
}

.torch-flame-outer {
    animation: lamp-flame 1s ease-in-out infinite alternate;
}

.torch-flame-inner {
    animation: lamp-flame 0.72s ease-in-out -0.3s infinite alternate-reverse;
}

@keyframes lamp-arrive {
    from { opacity: 0; translate: 0 30px; }
    to { opacity: 1; translate: 0 0; }
}

@keyframes lamp-flame {
    0% { transform: rotate(-4deg) scale(.94, 1.03) skewX(-2deg); }
    35% { transform: rotate(3deg) scale(1.04, .97) skewX(2deg); }
    70% { transform: rotate(-2deg) scale(.97, 1.06) skewX(-1deg); }
    100% { transform: rotate(4deg) scale(1.02, .98) skewX(1deg); }
}

@media (prefers-reduced-motion: reduce) {
    .nav-active-lamp,
    .nav-active-lamp * {
        animation: none !important;
    }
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

    motion_preference = st.session_state.get(
        'header_motion_preference',
        'System',
    )
    motion_override = ''
    if motion_preference == 'Always on':
        motion_override = """
            @media (prefers-reduced-motion: reduce) {
                .st-key-topnav .nav-active-lamp {
                    animation: lamp-arrive .7s cubic-bezier(.2,.85,.35,1.25) both !important;
                }
                .st-key-topnav .torch-flame-outer {
                    animation: lamp-flame 1s ease-in-out infinite alternate !important;
                }
                .st-key-topnav .torch-flame-inner {
                    animation: lamp-flame .72s ease-in-out -.3s infinite alternate-reverse !important;
                }
            }
        """
    elif motion_preference == 'Off':
        motion_override = """
            .st-key-topnav .nav-active-lamp,
            .st-key-topnav .nav-active-lamp * {
                animation: none !important;
            }
        """

    st.markdown(
        f'<style>{CHROME_CSS}{motion_override}</style>',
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
    lamp_accent, lamp_glow = THEMES.get(
        current['key'],
        THEMES['home'],
    )
    active_lamp = (
        '<span class="nav-active-lamp" aria-hidden="true" '
        f'style="--lamp-color:{lamp_accent};--lamp-glow:{lamp_glow}">'
        '<svg class="nav-torch-svg" viewBox="0 0 80 150" focusable="false">'
        '<defs>'
        '<linearGradient id="torch-wood" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#3b1f12"/>'
        '<stop offset=".22" stop-color="#a65e2e"/>'
        '<stop offset=".5" stop-color="#d18a48"/>'
        '<stop offset=".78" stop-color="#7a3e20"/>'
        '<stop offset="1" stop-color="#321a12"/>'
        '</linearGradient>'
        '<linearGradient id="torch-bronze" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#fff1a8"/>'
        '<stop offset=".2" stop-color="#bc8438"/>'
        '<stop offset=".42" stop-color="#f3d47a"/>'
        '<stop offset=".7" stop-color="#805126"/>'
        '<stop offset="1" stop-color="#e5bd5d"/>'
        '</linearGradient>'
        '<linearGradient id="torch-fire" x1=".2" y1="1" x2=".7" y2="0">'
        '<stop offset="0" stop-color="var(--lamp-color)"/>'
        '<stop offset=".42" stop-color="#ff762e"/>'
        '<stop offset=".78" stop-color="#ffd46a"/>'
        '<stop offset="1" stop-color="#fffbe3"/>'
        '</linearGradient>'
        '<linearGradient id="torch-core" x1=".5" y1="1" x2=".5" y2="0">'
        '<stop offset="0" stop-color="#ffad36"/>'
        '<stop offset=".65" stop-color="#fff0a1"/>'
        '<stop offset="1" stop-color="#ffffff"/>'
        '</linearGradient>'
        '</defs>'
        '<g class="torch-flame-outer">'
        '<path d="M29 47c-8-8-3-17 3-24 5-6 4-12 3-18 9 6 11 13 10 20C52 17 56 9 55 2c14 13 20 24 16 35-3 8-11 12-21 13z" fill="url(#torch-fire)"/>'
        '<path d="M30 45c-4-6 1-12 5-17 2-3 3-6 3-9 5 5 5 10 4 14 5-5 7-9 7-14 8 9 11 16 8 22-3 5-11 7-18 6z" fill="var(--lamp-glow)" opacity=".72"/>'
        '</g>'
        '<g class="torch-flame-inner">'
        '<path d="M39 47c-5-5-2-10 1-14 2-3 2-5 2-8 6 5 7 10 5 14 4-3 5-6 5-9 5 6 6 11 3 15-3 3-10 4-16 2z" fill="url(#torch-core)"/>'
        '</g>'
        '<path d="M31 54c-1 19 1 37 5 57l4 18 8 0 4-18c4-20 5-39 2-57z" fill="url(#torch-wood)" stroke="#3b2419" stroke-width="2"/>'
        '<path d="M37 68c2 17 2 34 6 49M45 70c-1 17 0 31-2 45" fill="none" stroke="#efbd72" stroke-opacity=".45" stroke-width="1.4"/>'
        '<path d="M33 72l18-1 1 5-18 1zM35 108l15-1 1 5-15 1z" fill="url(#torch-bronze)" stroke="#49301b" stroke-width="1"/>'
        '<path d="M34 49h21l-3 13c-5 4-11 4-16 0z" fill="url(#torch-bronze)" stroke="#4c351e" stroke-width="2"/>'
        '<path d="M30 49h29l-1 4H31z" fill="url(#torch-bronze)" stroke="#51361b" stroke-width="1.5"/>'
        '<path d="M35 49 33 35l5 10 2-12 4 12 3-12 3 13 5-10-2 14" fill="none" stroke="url(#torch-bronze)" stroke-linecap="round" stroke-linejoin="round" stroke-width="3"/>'
        '<path d="M35 55c5 2 13 2 19 0M37 59c4 2 10 2 14 0" fill="none" stroke="#fff0ac" stroke-opacity=".75" stroke-width="1"/>'
        '<path d="M37 127h12l-2 7h-8z" fill="url(#torch-bronze)" stroke="#49301b" stroke-width="1.5"/>'
        '<path d="M39 134h8l4 7-8 5-8-5z" fill="url(#torch-wood)" stroke="#3b2419" stroke-width="1.5"/>'
        '<circle cx="43" cy="140" r="2" fill="#f4d47b"/>'
        '</svg>'
        '</span>'
    )

    with st.container(key='topnav'):

        # Six columns:
        # Home | Tools | Engineering | Interests | Settings | Profile/Logout

        cols = st.columns(
            [0.8, 1.05, 1.25, 1.1, 1.8, 1.8],
            vertical_alignment='center',
        )

        # HOME
        with cols[0]:
            with st.container(
                key=f"nav_home_{'on' if current['key'] == 'home' else 'off'}"
            ):
                if current['key'] == 'home':
                    st.markdown(active_lamp, unsafe_allow_html=True)
                st.page_link(
                    home['path'],
                    label='Home',
                    icon=':material/home:',
                    width='stretch',
                )

        # TOOLS, ENGINEERING AND INTERESTS
        for col, (group_key, label, icon, keys) in zip(
            cols[1:4],
            DROPDOWNS,
        ):
            active = current['key'] in keys

            with col:
                with st.container(
                    key=f"nav_{group_key}_{'on' if active else 'off'}"
                ):
                    if active:
                        st.markdown(active_lamp, unsafe_allow_html=True)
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
                    if current['key'] == 'settings':
                        st.markdown(active_lamp, unsafe_allow_html=True)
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
                    if current['key'] == 'profile':
                        st.markdown(active_lamp, unsafe_allow_html=True)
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
