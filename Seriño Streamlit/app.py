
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
    """Display a simple, welcoming, professional opening screen."""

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
            max-width: 1100px !important;
            padding-top: 9vh !important;
            padding-bottom: 3rem !important;
        }

        .welcome-card {
            position: relative;
            overflow: hidden;
            min-height: 510px;
            display: flex;
            align-items: center;
            padding: clamp(35px, 7vw, 78px);
            border: 1px solid rgba(148, 163, 184, .16);
            border-radius: 22px;
            background:
                radial-gradient(
                    circle at 90% 15%,
                    rgba(59, 130, 246, .13),
                    transparent 34%
                ),
                linear-gradient(135deg, #0b1729, #10233d);
            box-shadow: 0 20px 60px rgba(0, 0, 0, .20);
        }

        .welcome-content {
            position: relative;
            z-index: 2;
            max-width: 680px;
        }

        .welcome-label {
            display: inline-block;
            color: #7dd3fc;
            font-size: .76rem;
            font-weight: 700;
            letter-spacing: .16em;
            text-transform: uppercase;
            margin-bottom: 25px;
        }

        .welcome-title {
            color: #f8fafc;
            font-size: clamp(2.5rem, 5.5vw, 4.3rem);
            font-weight: 800;
            letter-spacing: -.045em;
            line-height: 1.12;
            margin: 0 0 20px;
        }

        .welcome-title span {
            color: #60a5fa;
        }

        .welcome-description {
            color: #bdcadd;
            font-size: clamp(1rem, 1.4vw, 1.12rem);
            line-height: 1.85;
            max-width: 570px;
            margin: 0;
        }

        .welcome-divider {
            width: 58px;
            height: 3px;
            border-radius: 5px;
            background: #60a5fa;
            margin: 27px 0;
        }

        .welcome-note {
            color: #8294ad;
            font-size: .86rem;
            margin-top: 22px;
        }

        div.stButton > button[kind="primary"] {
            min-height: 3.1rem;
            border: none;
            border-radius: 9px;
            padding: 0 2rem;
            background: #3b82f6;
            color: white;
            font-weight: 700;
            transition: background .2s ease;
        }

        div.stButton > button[kind="primary"]:hover {
            background: #2563eb;
            border: none;
            color: white;
        }

        @media (max-width: 700px) {
            .block-container {
                padding: 5vh 16px 2rem !important;
            }

            .welcome-card {
                min-height: 450px;
                padding: 35px 27px;
            }
        }
    </style>
    """)

    st.markdown(
        """
        <section class="welcome-card">
            <div class="welcome-content">
                <div class="welcome-label">
                    THE ENGINEER'S HUB
                </div>

                <h1 class="welcome-title">
                    Welcome to<br>
                    <span>The Engineer's Hub.</span>
                </h1>
                
                <p class="welcome-description">
                    Your space to learn, explore, and grow.
                    Discover engineering resources, use practical tools,
                    and develop your knowledge through every experience.
                </p>
                
                <div class="welcome-divider"></div>
                
                <p class="welcome-note">
                    Explore your potential. Build your knowledge. Shape your future.
                </p>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    _, center, _ = st.columns([1.4, 1, 1.4])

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
