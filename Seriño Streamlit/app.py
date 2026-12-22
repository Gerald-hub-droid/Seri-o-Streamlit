
import base64
import io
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

    st.markdown("""
    <style>
        [data-testid="stSidebar"],
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        #MainMenu, footer {
            display: none !important;
        }

        .block-container {
            max-width: 1200px !important;
            padding-top: 7vh !important;
        }

        .st-key-welcome_card {
            background: linear-gradient(120deg, #09172b, #102a49);
            border: 1px solid rgba(96,165,250,.25);
            border-radius: 22px;
            padding: 38px !important;
            box-shadow: 0 20px 55px rgba(0,0,0,.25);
        }

        .welcome-label {
            color: #7dd3fc;
            font-size: .78rem;
            font-weight: 750;
            letter-spacing: .15em;
            margin-bottom: 22px;
        }

        .welcome-title {
            color: #f8fafc;
            font-size: clamp(2.2rem, 4vw, 3.7rem);
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.04em;
        }
        
        .welcome-title strong {
            color: #f8fafc;
            font-weight: 800;
        }
        
        .welcome-title em {
            color: #60a5fa;
            font-style: italic;
            font-weight: 800;
        }
        
        .welcome-description {
            color: #c4d0e0;
            font-size: 1.05rem;
            line-height: 1.8;
        }
        
        .welcome-note {
            color: #91a3bb;
            font-size: 0.78rem;
            font-style: italic;
            margin-top: 18px;
        }

        .st-key-welcome_card div.stButton > button {
            width: 175px !important;
            min-height: 44px !important;
            padding: 0 22px !important;
            background: #2563eb !important;
            color: white !important;
            border: none !important;
            border-radius: 50px !important;
            font-size: 0.92rem !important;
            font-weight: 700 !important;
        }
        
        .st-key-welcome_card div.stButton > button:hover {
            background: #1d4ed8 !important;
        }

        .st-key-welcome_card img {
            width: 100%;
            height: auto;
            object-fit: contain;
            border-radius: 14px;
            mask-image: none !important;
            -webkit-mask-image: none !important;
        }

        @media(max-width: 750px) {
            .st-key-welcome_card {
                padding: 22px !important;
            }
        }
    </style>
    """, unsafe_allow_html=True)

    from pathlib import Path

    ROOT = Path(__file__).resolve().parent
    hero_image = ROOT / "assets" / "engineering_welcome.png"

    with st.container(key="welcome_card"):

        left, right = st.columns([1.15, 1], gap="large")

        with left:

            st.markdown("""
            <div class="welcome-label">
                THE ENGINEER'S HUB
            </div>

            <h1 class="welcome-title">
                <strong>Welcome to</strong><br>
                <strong><em>The Engineer's</em></strong><br>
                <strong>Hub.</strong>
            </h1>
            
            <p class="welcome-description">
                Your space to learn, explore, and grow.
                Discover engineering resources, use practical tools,
                and develop your knowledge through every experience.
            </p>
            
            <p class="welcome-note">
                Explore your potential. Build your knowledge. Shape your future.
            </p>
            """, unsafe_allow_html=True)

            if st.button(
                "Get Started  →",
                type="primary",
                key="welcome_get_started",
            ):
                st.session_state["welcome_completed"] = True
                st.rerun()

        with right:
            image_bytes = base64.b64decode(WELCOME_IMAGE_B64)
        
            st.image(
                io.BytesIO(image_bytes),
                use_container_width=True
            )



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
