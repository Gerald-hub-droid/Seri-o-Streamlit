
"""
The Engineer's Hub application entry point, including its opening screen.
"""

import streamlit as st

from core.assistant import render_assistant_button
from core.chrome import render_chrome, render_footer
from core.site import PAGES

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_welcome_screen():
    """Show a standalone welcome screen before the main application."""
    st.html("""
    <style>
        header[data-testid="stHeader"],
        [data-testid="stSidebar"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        #MainMenu, footer {
            display: none !important;
        }

        .block-container {
            max-width: 1180px !important;
            padding-top: 7vh !important;
            padding-bottom: 4rem !important;
        }

        .welcome-shell {
            position: relative;
            overflow: hidden;
            min-height: 590px;
            display: flex;
            align-items: center;
            border: 1px solid rgba(125,170,255,.22);
            border-radius: 28px;
            padding: clamp(34px,7vw,88px);
            background:
                radial-gradient(circle at 82% 24%,rgba(14,165,233,.24),transparent 28%),
                radial-gradient(circle at 78% 82%,rgba(37,99,235,.22),transparent 34%),
                linear-gradient(125deg,#071326 0%,#0b1d39 52%,#102b50 100%);
            box-shadow: 0 28px 90px rgba(0,0,0,.32);
        }

        .welcome-shell:before,
        .welcome-shell:after {
            content:"";
            position:absolute;
            border:1px solid rgba(125,190,255,.13);
            border-radius:50%;
            pointer-events:none;
        }

        .welcome-shell:before {
            width:470px;
            height:470px;
            right:-110px;
            top:45px;
        }

        .welcome-shell:after {
            width:340px;
            height:340px;
            right:-45px;
            top:110px;
        }

        .welcome-content {
            position:relative;
            z-index:1;
            max-width:680px;
        }

        .welcome-kicker {
            color:#67e8f9;
            font-size:.78rem;
            font-weight:800;
            letter-spacing:.2em;
            text-transform:uppercase;
            margin-bottom:22px;
        }

        .welcome-title {
            color:#f8fafc;
            font-size:clamp(2.7rem,6vw,5rem);
            font-weight:850;
            letter-spacing:-.055em;
            line-height:1.02;
            margin:0 0 22px;
        }

        .welcome-title span {
            color:#67e8f9;
        }

        .welcome-description {
            color:#c4d2e7;
            font-size:clamp(1rem,1.5vw,1.18rem);
            line-height:1.8;
            max-width:590px;
            margin:0 0 28px;
        }

        .welcome-orbit {
            position:absolute;
            right:8%;
            top:50%;
            transform:translateY(-50%);
            width:245px;
            height:245px;
            display:flex;
            align-items:center;
            justify-content:center;
            border:1px solid rgba(103,232,249,.22);
            border-radius:50%;
            color:rgba(207,250,254,.95);
            font-size:8rem;
            text-shadow:0 0 38px rgba(34,211,238,.35);
            background:radial-gradient(circle,rgba(14,165,233,.12),transparent 68%);
            pointer-events:none;
        }

        .welcome-footnote {
            color:#8297b6;
            font-size:.82rem;
            text-align:center;
            margin-top:24px;
            letter-spacing:.04em;
        }

        div.stButton > button[kind="primary"] {
            min-height:3.25rem;
            padding:0 2rem;
            border:0;
            border-radius:12px;
            color:#061426;
            font-weight:800;
            background:linear-gradient(100deg,#67e8f9,#60a5fa);
            box-shadow:0 10px 28px rgba(14,165,233,.22);
        }

        div.stButton > button[kind="primary"]:hover {
            border:0;
            color:#061426;
            filter:brightness(1.08);
        }

        @media(max-width:760px) {
            .block-container {
                padding:3vh 16px 2rem !important;
            }

            .welcome-shell {
                min-height:560px;
                padding:38px 28px;
                align-items:flex-start;
            }

            .welcome-orbit {
                width:145px;
                height:145px;
                font-size:4.8rem;
                right:-10px;
                top:auto;
                bottom:22px;
                transform:none;
                opacity:.65;
            }
        }
    </style>
    """)

    st.markdown(
        '''
        <section class="welcome-shell">
            <div class="welcome-content">
                <div class="welcome-kicker">Explore · Learn · Create</div>
                <h1 class="welcome-title">
                    The Engineer's<br><span>Hub.</span>
                </h1>
                <p class="welcome-description">
                    Your space for engineering tools, practical calculations,
                    technical learning, and personal discoveries — all in one place.
                </p>
            </div>
            <div class="welcome-orbit" aria-hidden="true">⚙</div>
        </section>
        <div class="welcome-footnote">
            A PERSONAL ENGINEERING AND LEARNING SPACE
        </div>
        ''',
        unsafe_allow_html=True,
    )

    _, center, _ = st.columns([1.2, 1, 1.2])

    with center:
        if st.button(
            "Get Started  →",
            type="primary",
            use_container_width=True
        ):
            st.session_state["welcome_completed"] = True
            st.rerun()


# Keep the existing page registry and navigation unchanged.
sections = {}

for page in PAGES:
    sections.setdefault(page['section'], []).append(
        st.Page(
            page['path'],
            title=page['title'],
            icon=page['icon'],
            default=page.get('default', False)
        )
    )

navigation = st.navigation(sections, position='hidden')


# Show welcome screen before entering the main application.
if not st.session_state.get("welcome_completed", False):
    render_welcome_screen()
    st.stop()


render_chrome(navigation)
render_assistant_button(navigation)
navigation.run()
render_footer()
