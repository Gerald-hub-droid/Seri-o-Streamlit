
import time
import streamlit as st

from core.assistant import render_assistant_button
from core.chrome import render_chrome, render_footer
from core.site import PAGES


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="The Engineer's Hub",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# ENGINEERING LOADING SCREEN
# ============================================================


def render_loading_screen(message="INITIALIZING ENGINEER'S HUB"):

    placeholder = st.empty()

    with placeholder:
        st.html(f"""
        <style>
            .engineering-loader {{
                position: fixed;
                inset: 0;
                width: 100vw;
                height: 100vh;
                z-index: 999999;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                background:
                    radial-gradient(circle at center,
                    #102a49 0%,
                    #09172b 55%,
                    #050d19 100%);
                color: #e0f2fe;
                text-align: center;
                font-family: Arial, sans-serif;
            }}

            .loader-visual {{
                width: 140px;
                height: 140px;
                display: flex;
                align-items: center;
                justify-content: center;
                position: relative;
            }}

            .loader-gear {{
                font-size: 85px;
                color: #67e8f9;
                text-shadow:
                    0 0 20px rgba(103,232,249,.8),
                    0 0 50px rgba(14,165,233,.7);
                animation: loader-spin 3s linear infinite;
            }}

            .loader-ring {{
                position: absolute;
                inset: 0;
                border: 3px solid rgba(96,165,250,.15);
                border-top: 3px solid #67e8f9;
                border-radius: 50%;
                animation: loader-spin 1.5s linear infinite;
            }}

            .loader-ring-inner {{
                position: absolute;
                inset: 13px;
                border: 1px dashed rgba(103,232,249,.5);
                border-radius: 50%;
                animation: loader-spin-reverse 5s linear infinite;
            }}

            .loader-message {{
                margin-top: 35px;
                font-size: 13px;
                font-weight: 750;
                letter-spacing: 4px;
                color: #7dd3fc;
            }}

            .loader-subtitle {{
                color: #91a3bb;
                font-size: 12px;
                margin-top: 12px;
                letter-spacing: 1px;
            }}

            .loader-track {{
                width: 250px;
                height: 4px;
                background: rgba(96,165,250,.15);
                border-radius: 20px;
                overflow: hidden;
                margin-top: 30px;
            }}

            .loader-progress {{
                height: 100%;
                width: 40%;
                background: #38bdf8;
                box-shadow: 0 0 18px #38bdf8;
                animation: loader-progress 1.5s ease-in-out infinite;
            }}

            .loader-footer {{
                position: absolute;
                bottom: 35px;
                color: rgba(125,211,252,.45);
                font-size: 10px;
                letter-spacing: 3px;
            }}

            @keyframes loader-spin {{
                to {{ transform: rotate(360deg); }}
            }}

            @keyframes loader-spin-reverse {{
                from {{ transform: rotate(360deg); }}
                to {{ transform: rotate(0deg); }}
            }}

            @keyframes loader-progress {{
                0% {{ transform: translateX(-110%); }}
                100% {{ transform: translateX(360%); }}
            }}
        </style>

        <div class="engineering-loader">

            <div class="loader-visual">
                <div class="loader-ring"></div>
                <div class="loader-ring-inner"></div>
                <div class="loader-gear">⚙</div>
            </div>

            <div class="loader-message">
                {message}
            </div>

            <div class="loader-subtitle">
                Preparing your engineering workspace
            </div>

            <div class="loader-track">
                <div class="loader-progress"></div>
            </div>

            <div class="loader-footer">
                THE ENGINEER'S HUB • ENGINEERING SYSTEMS
            </div>

        </div>
        """)

    return placeholder



# ============================================================
# WELCOME SCREEN
# ============================================================

def render_welcome_screen():

    st.markdown("""
    <style>

        /* Hide Streamlit interface elements */

        [data-testid="stSidebar"],
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        #MainMenu,
        footer {
            display: none !important;
        }

        .block-container {
            max-width: 1200px !important;
            padding-top: 7vh !important;
            padding-bottom: 5vh !important;
        }

        /* Main welcome card */

        .st-key-welcome_card {
            background: linear-gradient(
                120deg,
                #09172b,
                #102a49
            );
            border: 1px solid rgba(96,165,250,.25);
            border-radius: 22px;
            padding: 38px !important;
            box-shadow: 0 20px 55px rgba(0,0,0,.25);
            overflow: hidden;
        }

        /* Welcome label */

        .welcome-label {
            color: #7dd3fc;
            font-size: .78rem;
            font-weight: 750;
            letter-spacing: .15em;
            margin-bottom: 22px;
        }

        /* Welcome heading */

        .welcome-title {
            color: #f8fafc;
            font-size: clamp(2.2rem, 4vw, 3.7rem);
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.04em;
            margin: 0 0 22px 0;
        }

        .welcome-title .title-white {
            color: #f8fafc;
        }

        .welcome-title .title-blue {
            color: #60a5fa;
            font-style: italic;
        }

        /* Description */

        .welcome-description {
            color: #c4d0e0;
            font-size: 1.05rem;
            line-height: 1.8;
            margin-top: 20px;
        }

        .welcome-note {
            color: #91a3bb;
            font-size: .82rem;
            font-style: italic;
            margin-top: 18px;
        }

        /* Get Started button */

        .st-key-welcome_card div.stButton > button {
            width: 175px !important;
            min-height: 44px !important;
            padding: 0 22px !important;
            background: #2563eb !important;
            color: white !important;
            border: none !important;
            border-radius: 50px !important;
            font-size: .92rem !important;
            font-weight: 700 !important;
            transition: all .25s ease;
        }

        .st-key-welcome_card div.stButton > button:hover {
            background: #1d4ed8 !important;
            transform: translateY(-2px);
            box-shadow: 0 8px 22px rgba(37,99,235,.3);
        }

        /* Engineering visual */

        .welcome-visual {
            min-height: 390px;
            width: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
        }

        /* Main mechanical orbit */

        .welcome-orbit {
            position: relative;
            width: 350px;
            height: 350px;
            max-width: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            border: 1px solid rgba(103,232,249,.2);
            border-radius: 50%;
            background:
                radial-gradient(
                    circle,
                    rgba(14,165,233,.18),
                    transparent 65%
                );
            box-shadow:
                0 0 70px rgba(14,165,233,.12),
                inset 0 0 50px rgba(37,99,235,.08);
        }

        /* Technical rings */

        .welcome-orbit .orbit-ring {
            position: absolute;
            border: 1px solid rgba(96,165,250,.22);
            border-radius: 50%;
            pointer-events: none;
        }

        .welcome-orbit .ring-one {
            width: 88%;
            height: 88%;
            border-style: dashed;
            animation: ring-spin 35s linear infinite;
        }

        .welcome-orbit .ring-two {
            width: 68%;
            height: 68%;
            border-color: rgba(103,232,249,.3);
            animation: ring-spin-reverse 28s linear infinite;
        }

        .welcome-orbit .ring-three {
            width: 110%;
            height: 110%;
            border-color: rgba(96,165,250,.12);
        }

        /* Main gear */

        .welcome-orbit::before {
            content: "⚙";
            position: absolute;
            font-size: clamp(130px, 17vw, 190px);
            color: #67e8f9;
            line-height: 1;
            text-shadow:
                0 0 15px rgba(103,232,249,.7),
                0 0 45px rgba(37,99,235,.5);
            animation: gear-spin 25s linear infinite;
        }

        /* Secondary gear */

        .welcome-orbit::after {
            content: "⚙";
            position: absolute;
            right: 2%;
            bottom: 8%;
            font-size: 78px;
            color: #60a5fa;
            line-height: 1;
            text-shadow: 0 0 25px rgba(96,165,250,.65);
            animation: gear-spin-reverse 18s linear infinite;
        }

        /* Orbit dots */

        .orbit-dot {
            position: absolute;
            width: 9px;
            height: 9px;
            background: #67e8f9;
            border-radius: 50%;
            box-shadow: 0 0 14px #67e8f9;
        }

        .dot-one {
            top: 14%;
            left: 22%;
        }

        .dot-two {
            right: 12%;
            top: 36%;
            width: 6px;
            height: 6px;
        }

        .dot-three {
            bottom: 15%;
            left: 28%;
            width: 7px;
            height: 7px;
        }

        /* Circuit lines */

        .circuit-line {
            position: absolute;
            height: 1px;
            background: linear-gradient(
                90deg,
                transparent,
                rgba(103,232,249,.65),
                transparent
            );
            opacity: .65;
        }

        .circuit-one {
            width: 110px;
            top: 22%;
            right: -2%;
            transform: rotate(25deg);
        }

        .circuit-two {
            width: 95px;
            bottom: 22%;
            left: -2%;
            transform: rotate(-25deg);
        }

        /* Visual labels */

        .visual-label {
            position: absolute;
            color: rgba(125,211,252,.7);
            font-size: 9px;
            font-weight: 700;
            letter-spacing: 2px;
            white-space: nowrap;
        }

        .label-top {
            top: 4%;
            left: 50%;
            transform: translateX(-50%);
        }

        .label-bottom {
            bottom: 3%;
            left: 50%;
            transform: translateX(-50%);
        }

        /* Animations */

        @keyframes gear-spin {
            from {
                transform: rotate(0deg);
            }
            to {
                transform: rotate(360deg);
            }
        }

        @keyframes gear-spin-reverse {
            from {
                transform: rotate(360deg);
            }
            to {
                transform: rotate(0deg);
            }
        }

        @keyframes ring-spin {
            from {
                transform: rotate(0deg);
            }
            to {
                transform: rotate(360deg);
            }
        }

        @keyframes ring-spin-reverse {
            from {
                transform: rotate(360deg);
            }
            to {
                transform: rotate(0deg);
            }
        }

        /* Responsive design */

        @media(max-width: 750px) {

            .block-container {
                padding-top: 3vh !important;
            }

            .st-key-welcome_card {
                padding: 22px !important;
            }

            .welcome-visual {
                min-height: 320px;
            }

            .welcome-orbit {
                width: 280px;
                height: 280px;
            }

            .welcome-description {
                font-size: .95rem;
            }
        }

        /* Reduced motion accessibility */

        @media(prefers-reduced-motion: reduce) {

            .welcome-orbit *,
            .welcome-orbit::before,
            .welcome-orbit::after {
                animation: none !important;
            }
        }

    </style>
    """, unsafe_allow_html=True)


    # ========================================================
    # WELCOME CARD CONTENT
    # ========================================================

    with st.container(key="welcome_card"):

        left, right = st.columns(
            [1.15, 1],
            gap="large"
        )

        # LEFT SIDE

        with left:

            st.markdown("""
            <div class="welcome-label">
                THE ENGINEER'S HUB
            </div>

            <h1 class="welcome-title">
                <span class="title-white">Welcome to</span><br>
                <span class="title-blue">The Engineer's</span><br>
                <span class="title-white">Hub.</span>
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

                loader = render_loading_screen(
                    "PREPARING YOUR WORKSPACE"
                )

                time.sleep(2)

                st.session_state["welcome_completed"] = True
                st.rerun()


        # RIGHT SIDE

        with right:

            st.html("""
            <div class="welcome-visual">
                <div class="welcome-orbit">

                    <div class="orbit-ring ring-one"></div>
                    <div class="orbit-ring ring-two"></div>
                    <div class="orbit-ring ring-three"></div>

                    <div class="orbit-dot dot-one"></div>
                    <div class="orbit-dot dot-two"></div>
                    <div class="orbit-dot dot-three"></div>

                    <div class="circuit-line circuit-one"></div>
                    <div class="circuit-line circuit-two"></div>

                    <div class="visual-label label-top">
                        ENGINEERING SYSTEMS
                    </div>

                    <div class="visual-label label-bottom">
                        DESIGN • INNOVATION • TECHNOLOGY
                    </div>

                </div>
            </div>
            """)


# ============================================================
# REGISTER APPLICATION PAGES
# ============================================================

sections = {}

for page in PAGES:

    sections.setdefault(
        page["section"],
        []
    ).append(
        st.Page(
            page["path"],
            title=page["title"],
            icon=page["icon"],
            default=page.get("default", False),
        )
    )


navigation = st.navigation(
    sections,
    position="hidden"
)


# ============================================================
# FIRST-TIME APPLICATION STARTUP
# ============================================================

if "app_initialized" not in st.session_state:

    loader = render_loading_screen(
        "STARTING ENGINEERING SYSTEMS"
    )

    time.sleep(2)

    st.session_state["app_initialized"] = True
    st.rerun()


# ============================================================
# WELCOME SCREEN CONTROL
# ============================================================

if not st.session_state.get(
    "welcome_completed",
    False
):

    render_welcome_screen()
    st.stop()


# ============================================================
# MAIN APPLICATION
# ============================================================


render_chrome(navigation)


# ============================================================
# FIXED LOGOUT BUTTON STYLING
# ============================================================


st.markdown("""
<style>
    .st-key-logout_button {
        position: fixed !important;
        top: 75px !important;
        right: 28px !important;
        z-index: 99999 !important;
        width: 125px !important;
    }
    .st-key-logout_button button {
        background: rgba(9, 23, 43, .95) !important;
        color: #94a3b8 !important;
        border: 1px solid rgba(148,163,184,.3) !important;
        border-radius: 9px !important;
        font-size: .85rem !important;
        font-weight: 650 !important;
        padding: 7px 17px !important;
        transition: all .2s ease;
    }

    .st-key-logout_button button:hover {
        background: rgba(239,68,68,.12) !important;
        color: #f87171 !important;
        border-color: #f87171 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# LOGOUT BUTTON
# ============================================================

logout_space, logout_column = st.columns([8, 1])

with logout_column:
    if st.button(
        "↪ Log Out",
        key="logout_button",
        use_container_width=True
    ):
        render_loading_screen("SECURING YOUR SESSION")

        time.sleep(3)

        st.session_state["welcome_completed"] = False
        st.rerun()


# ============================================================
# MAIN APPLICATION CONTENT
# ============================================================

render_assistant_button(navigation)

navigation.run()

render_footer()
