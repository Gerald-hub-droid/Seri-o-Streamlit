
"""Home: engineering dashboard and quick access hub."""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from core.assistant import open_assistant
from core.chess_data import GLOSSARY, OPENING_GROUPS
from core.ui import greeting, setup_page


setup_page(
    "home",
    "Your Engineering Workspace",
    "Explore your tools, learning resources, and personal interests in one place.",
    "⚙️",
)


TOOLS = [
    (
        "📏",
        "Unit Converter",
        "Convert length, mass, pressure, energy, power, temperature, and more.",
        "views/unit_converter.py",
        "01",
    ),
    (
        "💱",
        "Currency Converter",
        "Convert between 15 major currencies using reference exchange rates.",
        "views/currency_converter.py",
        "02",
    ),
    (
        "🧮",
        "BMI Calculator",
        "Calculate your Body Mass Index and view your healthy-weight range.",
        "views/bmi_calculator.py",
        "03",
    ),
]

INTERESTS = [
    (
        "♟️",
        "Chess Corner",
        "Explore chess openings, tactics, legendary players, and terminology.",
        "views/chess.py",
    ),
    (
        "⚡",
        "Pokémon Encyclopedia",
        "Discover Pokémon, their stats, types, evolutions, and abilities.",
        "views/pokemon.py",
    ),
]


@st.fragment(run_every="1s")
def live_clock():
    now = datetime.now(ZoneInfo("Asia/Manila"))
    st.markdown(
        f"""
        <div class="home-clock">
            <div class="home-clock-label">PHILIPPINE STANDARD TIME</div>
            <div class="home-clock-time">{now.strftime("%I:%M:%S %p")}</div>
            <div class="home-clock-date">{now.strftime("%A, %B %d, %Y")}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <style>
    .home-hero {
        position: relative;
        overflow: hidden;
        padding: 34px 36px;
        border-radius: 18px;
        border: 1px solid rgba(59, 130, 246, 0.28);
        background:
            radial-gradient(circle at 90% 15%, rgba(6, 182, 212, .19), transparent 30%),
            linear-gradient(120deg, rgba(30, 64, 175, .28), rgba(15, 23, 42, .20));
        margin: 8px 0 24px 0;
    }

    .home-hero-tag {
        color: #38bdf8;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 12px;
    }

    .home-hero-title {
        font-size: clamp(27px, 4vw, 40px);
        line-height: 1.15;
        font-weight: 800;
        margin-bottom: 12px;
        color: var(--text-color);
    }

    .home-hero-description {
        font-size: 15px;
        line-height: 1.7;
        max-width: 650px;
        color: var(--text-color);
        opacity: .78;
    }

    .home-section-label {
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.8px;
        color: #38bdf8;
        margin: 28px 0 5px 0;
    }

    .home-section-title {
        font-size: 23px;
        font-weight: 750;
        margin: 0 0 15px 0;
        color: var(--text-color);
    }

    .home-card {
        min-height: 190px;
        padding: 21px;
        border: 1px solid rgba(148, 163, 184, .20);
        border-radius: 14px;
        background: rgba(100, 116, 139, .07);
        transition: border .2s ease, transform .2s ease,
                    background .2s ease;
    }

    .home-card:hover {
        transform: translateY(-3px);
        border-color: rgba(56, 189, 248, .65);
        background: rgba(59, 130, 246, .09);
    }

    .home-card-top {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 17px;
    }

    .home-card-icon {
        font-size: 28px;
    }

    .home-card-number {
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1px;
        color: #38bdf8;
    }

    .home-card-title {
        font-size: 17px;
        font-weight: 750;
        margin-bottom: 8px;
        color: var(--text-color);
    }

    .home-card-description {
        font-size: 13px;
        line-height: 1.6;
        color: var(--text-color);
        opacity: .72;
        min-height: 61px;
    }

    .home-clock {
        padding: 17px 18px;
        border-radius: 13px;
        border: 1px solid rgba(56, 189, 248, .25);
        background: rgba(14, 165, 233, .07);
        min-height: 112px;
    }

    .home-clock-label {
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.3px;
        color: #38bdf8;
    }

    .home-clock-time {
        font-size: 25px;
        font-weight: 800;
        margin: 5px 0;
        color: var(--text-color);
        font-variant-numeric: tabular-nums;
    }

    .home-clock-date {
        font-size: 12px;
        color: var(--text-color);
        opacity: .7;
    }

    .home-interest-card {
        padding: 20px;
        min-height: 145px;
        border: 1px solid rgba(148, 163, 184, .20);
        border-radius: 14px;
        background: rgba(100, 116, 139, .07);
    }

    .home-interest-icon {
        font-size: 27px;
        margin-bottom: 10px;
    }

    .home-interest-title {
        font-size: 16px;
        font-weight: 750;
        margin-bottom: 7px;
        color: var(--text-color);
    }

    .home-interest-description {
        font-size: 13px;
        line-height: 1.6;
        color: var(--text-color);
        opacity: .72;
    }

    .home-assistant {
        padding: 22px;
        border-radius: 15px;
        border: 1px solid rgba(59, 130, 246, .3);
        background: linear-gradient(
            110deg,
            rgba(37, 99, 235, .13),
            rgba(6, 182, 212, .06)
        );
    }

    .home-assistant-title {
        font-size: 17px;
        font-weight: 750;
        margin-bottom: 6px;
        color: var(--text-color);
    }

    .home-assistant-description {
        font-size: 13px;
        line-height: 1.6;
        color: var(--text-color);
        opacity: .75;
    }

    .home-footer {
        text-align: center;
        padding: 22px 0 8px 0;
        font-size: 12px;
        opacity: .55;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# Welcome banner
st.markdown(
    f"""
    <div class="home-hero">
        <div class="home-hero-tag">THE ENGINEER'S HUB · PERSONAL DASHBOARD</div>
        <div class="home-hero-title">{greeting()}, Engineer! 👋</div>
        <div class="home-hero-description">
            Welcome to your workspace. Access engineering calculators,
            explore learning resources, and enjoy your personal collection
            of interests — all from one dashboard.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# Overview statistics
tool_count = len(TOOLS)
opening_count = sum(len(group[2]) for group in OPENING_GROUPS)
glossary_count = sum(len(terms) for terms in GLOSSARY.values())

st.markdown('<div class="home-section-label">AT A GLANCE</div>', unsafe_allow_html=True)
st.markdown('<div class="home-section-title">Workspace Overview</div>', unsafe_allow_html=True)

overview = st.columns(4, gap="medium")

with overview[0]:
    live_clock()

with overview[1]:
    st.metric("Engineering Tools", tool_count)

with overview[2]:
    st.metric("Chess Openings", opening_count)

with overview[3]:
    st.metric("Glossary Terms", glossary_count)


# Engineering tools
st.markdown('<div class="home-section-label">ENGINEERING & UTILITIES</div>', unsafe_allow_html=True)
st.markdown('<div class="home-section-title">Your Essential Tools</div>', unsafe_allow_html=True)

for start in range(0, len(TOOLS), 3):
    columns = st.columns(3, gap="medium")

    for column, item in zip(columns, TOOLS[start:start + 3]):
        icon, title, description, path, number = item

        with column:
            st.markdown(
                f"""
                <div class="home-card">
                    <div class="home-card-top">
                        <div class="home-card-icon">{icon}</div>
                        <div class="home-card-number">TOOL {number}</div>
                    </div>
                    <div class="home-card-title">{title}</div>
                    <div class="home-card-description">{description}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.page_link(
                path,
                label="Open tool",
                icon=":material/arrow_forward:",
                width="stretch",
            )


# Personal interests
st.markdown('<div class="home-section-label">EXPLORE & DISCOVER</div>', unsafe_allow_html=True)
st.markdown('<div class="home-section-title">Beyond Engineering</div>', unsafe_allow_html=True)

interest_columns = st.columns(2, gap="medium")

for column, item in zip(interest_columns, INTERESTS):
    icon, title, description, path = item

    with column:
        st.markdown(
            f"""
            <div class="home-interest-card">
                <div class="home-interest-icon">{icon}</div>
                <div class="home-interest-title">{title}</div>
                <div class="home-interest-description">{description}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.page_link(
            path,
            label="Explore",
            icon=":material/arrow_forward:",
            width="stretch",
        )


# Assistant section
st.markdown('<div class="home-section-label">YOUR DIGITAL HELPER</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="home-assistant">
        <div class="home-assistant-title">💬 Need assistance?</div>
        <div class="home-assistant-description">
            Your built-in assistant can help you navigate the website,
            convert units and currencies, calculate BMI, explain chess
            terminology, and look up Pokémon.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.button("Chat with the assistant", type="primary", icon=":material/chat:", width="content"):
    open_assistant("home")


# Profile shortcut
st.markdown('<div class="home-section-label">ABOUT THIS WORKSPACE</div>', unsafe_allow_html=True)

with st.container(border=True):
    profile_left, profile_right = st.columns([4, 1], vertical_alignment="center")

    with profile_left:
        st.markdown("**Get to know the developer**")
        st.caption(
            "Visit the Profile page to learn more about the developer, "
            "educational background, and contact information."
        )

    with profile_right:
        st.page_link(
            "views/profile.py",
            label="View Profile",
            icon=":material/person:",
            width="stretch",
        )


st.markdown(
    '<div class="home-footer">THE ENGINEER\'S HUB · YOUR SPACE TO EXPLORE, LEARN, AND CREATE</div>',
    unsafe_allow_html=True,
)
