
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
    """Display the welcome screen before entering the main application."""

    st.markdown(
        """
        <style>
            [data-testid="stSidebar"],
            [data-testid="stSidebarCollapsedControl"],
            [data-testid="stHeader"],
            [data-testid="stToolbar"],
            [data-testid="stDecoration"],
            #MainMenu,
            footer {
                display: none !important;
            }

            .block-container {
                max-width: 1120px !important;
                padding-top: 8vh !important;
                padding-bottom: 3rem !important;
            }

            .welcome-card {
                box-sizing: border-box;
                width: 100%;
                min-height: 490px;
                display: flex;
                align-items: center;
                padding: clamp(30px, 6vw, 76px);
                overflow: hidden;
                border: 1px solid rgba(148, 163, 184, 0.16);
                border-radius: 22px;
                background:
                    radial-gradient(
                        circle at 92% 8%,
                        rgba(59, 130, 246, 0.14),
                        transparent 34%
                    ),
                    linear-gradient(
                        135deg,
                        #0b1729 0%,
                        #10233d 100%
                    );
                box-shadow: 0 22px 65px rgba(0, 0, 0, 0.22);
            }

            .welcome-content {
                width: 100%;
                max-width: 700px;
            }

            .welcome-label {
                margin: 0 0 24px;
                color: #7dd3fc;
                font-size: 0.76rem;
                font-weight: 750;
                letter-spacing: 0.16em;
                text-transform: uppercase;
            }

            .welcome-title {
                margin: 0 0 22px;
                color: #f8fafc;
                font-size: clamp(2.45rem, 5.5vw, 4.35rem);
                font-weight: 800;
                letter-spacing: -0.045em;
                line-height: 1.12;
            }

            .welcome-title span {
                color: #60a5fa;
            }

            .welcome-description {
                max-width: 590px;
                margin: 0;
                color: #c4d0e0;
                font-size: clamp(1rem, 1.4vw, 1.12rem);
                line-height: 1.85;
            }

            .welcome-divider {
                width: 54px;
                height: 3px;
                margin: 27px 0 20px;
                border-radius: 5px;
                background: #60a5fa;
            }

            .welcome-note {
                margin: 0;
                color: #91a3bb;
                font-size: 0.88rem;
                line-height: 1.6;
            }

            div.stButton > button[kind="primary"] {
                min-height: 3.15rem;
                border: 0;
                border-radius: 10px;
                background: #3b82f6;
                color: #ffffff;
                font-weight: 700;
                transition: background 0.18s ease;
            }

            div.stButton > button[kind="primary"]:hover {
                border: 0;
                background: #2563eb;
                color: #ffffff;
            }

            @media (max-width: 700px) {
                .block-container {
                    padding: 5vh 1rem 2rem !important;
                }

                .welcome-card {
                    min-height: 440px;
                    padding: 34px 26px;
                }

                .welcome-title {
                    font-size: clamp(2.25rem, 10vw, 3.25rem);
                }
            }
        </style>

        <section class="welcome-card">
            <div class="welcome-content">

                <p class="welcome-label">
                    THE ENGINEER'S HUB
                </p>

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
                    Explore your potential. Build your knowledge.
                    Shape your future.
                </p>

            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    # Get Started button
    _, button_column, _ = st.columns([1.25, 1, 1.25])

    with button_column:
        if st.button(
            "Get Started  →",
            type="primary",
            use_container_width=True,
            key="welcome_get_started",
        ):
            st.session_state["welcome_completed"] = True
            st.rerun()


# Register existing application pages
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

navigation = st.navigation(sections, position="hidden")


# Display welcome screen before the main application
if not st.session_state.get("welcome_completed", False):
    render_welcome_screen()
    st.stop()


# Existing application
render_chrome(navigation)
render_assistant_button(navigation)
navigation.run()
render_footer()
