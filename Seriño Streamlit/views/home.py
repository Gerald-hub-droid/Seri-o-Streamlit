
"""Home: a scrolling overview made of full-width angled bands."""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from core.assistant import open_assistant
from core.chess_data import GLOSSARY, OPENING_GROUPS
from core.ui import PAGE_STORIES, greeting, setup_page


setup_page(
    "home",
    "Welcome to The Engineer's Hub",
    "",
    "⚙️",
    header=False,
)


# ============================================================
# HOME PAGE CONTENT
# ============================================================

TOOLS = [
    (
        "📏",
        "Unit Converter",
        "Length, mass, pressure, energy, power, temperature and more, with live results.",
        "views/unit_converter.py",
        "#06b6d4",
    ),
    (
        "💱",
        "Currency Converter",
        "Reference exchange rates for 15 major currencies.",
        "views/currency_converter.py",
        "#22c55e",
    ),
    (
        "🧮",
        "BMI Calculator",
        "Body Mass Index with a visual scale and healthy-weight range.",
        "views/bmi_calculator.py",
        "#f97316",
    ),
]

REFERENCE = [
    (
        "⚛️",
        "Periodic Table of Elements",
        "Explore all 118 chemical elements, their symbols, atomic numbers, "
        "atomic masses, element families, electron shells and physical states. "
        "Select any element to view its properties.",
        "views/periodic_table.py",
        "#a78bfa",
    ),
]

INTERESTS = [
    (
        "♟️",
        "Chess Corner",
        "Openings, tactics, legends and a searchable glossary.",
        "views/chess.py",
        "#f59e0b",
    ),
    (
        "⚡",
        "Pokémon Encyclopedia",
        "A Pokédex with artwork, stats, type matchups and evolutions.",
        "views/pokemon.py",
        "#ef4444",
    ),
]


# ============================================================
# HOME PAGE CSS
# ============================================================

HOME_CSS = """
/* Full-width stacked angled bands */

[class*="st-key-band_"] {
    margin-left: calc(50% - 50vw);
    width: 100vw !important;
    max-width: none !important;
    position: relative;
    padding-left: max(24px, calc(50vw - 590px + 24px)) !important;
    padding-right: max(24px, calc(50vw - 590px + 24px)) !important;
}

.st-key-band_hero {
    margin-top: -32px;
    z-index: 5;
    padding-top: 44px !important;
    padding-bottom: 96px !important;
    background:
        radial-gradient(circle at 85% 40%, transparent 0 50px, rgba(103,232,249,.2) 51px 52px, transparent 53px 72px, rgba(103,232,249,.12) 73px 74px, transparent 75px),
        linear-gradient(120deg, #1e40af 0%, #0e7490 100%);
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 32px), 0 100%);
}

.st-key-band_tools {
    margin-top: calc(-32px - 1rem);
    z-index: 4;
    padding-top: 64px !important;
    padding-bottom: 96px !important;
    background: linear-gradient(120deg, #0b3b33 0%, #0f5132 100%);
    clip-path: polygon(0 0, 100% 0, 100% 100%, 0 calc(100% - 32px));
}

.st-key-band_reference {
    margin-top: calc(-32px - 1rem);
    z-index: 3;
    padding-top: 64px !important;
    padding-bottom: 96px !important;
    background: linear-gradient(120deg, #31245f 0%, #263b75 100%);
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 32px), 0 100%);
}

.st-key-band_interests {
    margin-top: calc(-32px - 1rem);
    z-index: 2;
    padding-top: 64px !important;
    padding-bottom: 96px !important;
    background: linear-gradient(120deg, #4a2f0b 0%, #5b1f1f 100%);
    clip-path: polygon(0 0, 100% 0, 100% 100%, 0 calc(100% - 32px));
}

.st-key-band_help {
    margin-top: calc(-32px - 1rem);
    z-index: 1;
    padding-top: 64px !important;
    padding-bottom: 80px !important;
    background: #131d36;
}

.site-footer {
    margin-top: -50px !important;
}

/* Typography */

.home-title {
    margin: 0;
    font-size: 2.4rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #fff;
    line-height: 1.15;
}

.home-sub {
    margin: 8px 0 18px;
    color: #dbe7ff;
    font-size: 1.08rem;
    max-width: 640px;
}

.home-story {
    max-width: 660px;
    margin: 0 0 20px;
    padding-left: 12px;
    border-left: 2px solid #67e8f9;
    color: #e0f2fe;
    font-size: .92rem;
    line-height: 1.55;
}

.band-label {
    font-size: .8rem;
    font-weight: 700;
    letter-spacing: .14em;
    text-transform: uppercase;
    color: rgba(255,255,255,.7);
    margin: 0;
}

.band-title {
    margin: 2px 0 14px;
    font-size: 1.7rem;
    font-weight: 800;
    color: #fff;
}

/* Cards and tiles */

[class*="st-key-card_"] {
    background: rgba(2, 6, 23, 0.5) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 16px;
}

[class*="st-key-band_"] [data-testid="stMetric"] {
    background: rgba(2, 6, 23, 0.45);
    border: 1px solid rgba(255,255,255,.2);
    border-left: 4px solid #38bdf8;
}

.st-key-clock [data-testid="stMetricValue"] {
    font-size: 1.45rem;
    white-space: nowrap;
}

/* Card content */

.hub-card-bar {
    height: 4px;
    width: 42px;
    background: var(--c);
    border-radius: 10px;
    margin-bottom: 15px;
}

.hub-card-icon {
    font-size: 2rem;
    margin-bottom: 8px;
}

.hub-card-title {
    color: #fff;
    font-size: 1.12rem;
    font-weight: 800;
    margin-bottom: 7px;
}

.hub-card-text {
    color: rgba(255,255,255,.76);
    font-size: .9rem;
    line-height: 1.55;
    min-height: 66px;
}

/* Reference card */

.st-key-card_reference_0 {
    border: 1px solid rgba(196,181,253,.45) !important;
    background: rgba(15, 23, 42, .48) !important;
}

@media (max-width: 700px) {
    .home-title {
        font-size: 1.9rem;
    }

    .band-title {
        font-size: 1.45rem;
    }
}
"""

st.html(f"<style>{HOME_CSS}</style>")


# ============================================================
# LIVE CLOCK
# ============================================================

@st.fragment(run_every="1s")
def clock_tile():
    now = datetime.now(ZoneInfo("Asia/Manila"))

    st.metric(
        "Philippine Time",
        now.strftime("%I:%M:%S %p"),
        now.strftime("%a, %b %d, %Y"),
        delta_color="off",
        delta_arrow="off",
    )


# ============================================================
# REUSABLE CARD GRID
# ============================================================

def card_grid(items, columns, prefix):
    for start in range(0, len(items), columns):
        cols = st.columns(columns, gap="medium")

        for index, (col, item) in enumerate(
            zip(cols, items[start:start + columns])
        ):
            icon, title, description, path, color = item

            with col:
                with st.container(
                    border=True,
                    key=f"card_{prefix}_{start + index}",
                ):
                    st.markdown(
                        f"""
                        <div class="hub-card-bar"
                             style="--c:{color}"></div>
                        <div class="hub-card-icon">{icon}</div>
                        <div class="hub-card-title">{title}</div>
                        <div class="hub-card-text">{description}</div>
                        """,
                        unsafe_allow_html=True,
                    )

                    st.page_link(
                        path,
                        label="Explore" if prefix == "reference" else "Open",
                        icon=":material/arrow_forward:",
                        width="stretch",
                    )


# ============================================================
# BAND 1: WELCOME
# ============================================================

with st.container(key="band_hero"):
    st.markdown(
        '<div class="band-label">Home</div>'
        '<h1 class="home-title">Welcome to The Engineer\'s Hub</h1>'
        f'<p class="home-sub">{greeting()}! Engineering tools, '
        'scientific references, a chess corner, a Pokédex, '
        'and a helpful assistant, all in one place.</p>'
        f'<p class="home-story">{PAGE_STORIES["home"][1]}</p>',
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        with st.container(key="clock"):
            clock_tile()

    c2.metric("Tools", len(TOOLS))
    c3.metric(
        "Chess openings",
        sum(len(group[2]) for group in OPENING_GROUPS),
    )
    c4.metric(
        "Glossary terms",
        sum(len(terms) for terms in GLOSSARY.values()),
    )


# ============================================================
# BAND 2: ENGINEERING & UTILITY TOOLS
# ============================================================

with st.container(key="band_tools"):
    st.markdown(
        '<div class="band-label">Tools</div>'
        '<div class="band-title">Engineering & utility tools</div>',
        unsafe_allow_html=True,
    )

    card_grid(TOOLS, 3, "tools")


# ============================================================
# BAND 3: SCIENCE & REFERENCE
# ============================================================

with st.container(key="band_reference"):
    st.markdown(
        '<div class="band-label">Science & Reference</div>'
        '<div class="band-title">Explore the elements</div>',
        unsafe_allow_html=True,
    )

    card_grid(REFERENCE, 1, "reference")


# ============================================================
# BAND 4: PERSONAL INTERESTS
# ============================================================

with st.container(key="band_interests"):
    st.markdown(
        '<div class="band-label">Interests</div>'
        '<div class="band-title">Personal interests</div>',
        unsafe_allow_html=True,
    )

    card_grid(INTERESTS, 2, "interests")


# ============================================================
# BAND 5: ASSISTANT & PROFILE
# ============================================================

with st.container(key="band_help"):
    left, right = st.columns(2, gap="large")

    with left:
        st.markdown(
            '<div class="band-label">Assistant</div>'
            '<div class="band-title">Need a hand?</div>',
            unsafe_allow_html=True,
        )

        st.write(
            "The site assistant is one tap away (the 💬 button in the "
            "corner). Ask it to open a page, convert units or currency, "
            "check BMI, define a chess term, or look up a Pokémon."
        )

        if st.button("💬  Open the assistant", type="primary"):
            open_assistant("home")

    with right:
        st.markdown(
            '<div class="band-label">Profile</div>'
            '<div class="band-title">Who built this?</div>',
            unsafe_allow_html=True,
        )

        st.write(
            "Learn about the developer, education and contact details "
            "on the Profile page."
        )

        st.page_link(
            "views/profile.py",
            label="View Profile",
            icon=":material/person:",
        )


# ============================================================
# FOOTER
# ============================================================

st.divider()
st.caption("THE ENGINEER'S HUB · HOME")
