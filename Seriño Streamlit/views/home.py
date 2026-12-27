
"""Home: a welcoming dashboard for the Engineer's Hub."""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from core.assistant import open_assistant
from core.chess_data import GLOSSARY, OPENING_GROUPS
from core.ui import greeting, setup_page


setup_page(
    "home",
    "Welcome to The Engineer's Hub",
    "Tools, discovery, and engineering ideas, all in one place.",
    "⚙️",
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
/* A calm, connected dashboard in the app's navy and violet palette. */

[class*="st-key-band_"] {
    position: relative;
    margin: 0 0 18px;
    padding: 26px !important;
    border: 1px solid #263657;
    border-radius: 20px;
    background: linear-gradient(145deg, #111c33, #0f172a);
    box-shadow: 0 12px 30px rgba(2, 6, 23, .22);
}

.st-key-band_hero {
    padding: 30px !important;
    border-color: rgba(103, 232, 249, .22);
    background:
        radial-gradient(ellipse at 85% 10%, rgba(34, 211, 238, .13), transparent 38%),
        radial-gradient(ellipse at 5% 100%, rgba(167, 139, 250, .15), transparent 46%),
        linear-gradient(135deg, #111c33, #172747);
}

.st-key-band_tools { border-color: rgba(34, 211, 238, .18); }
.st-key-band_reference { border-color: rgba(167, 139, 250, .24); }
.st-key-band_interests { border-color: rgba(245, 158, 11, .18); }
.st-key-band_help { background: linear-gradient(145deg, #111c33, #151d38); }

.home-sub {
    margin: 8px 0 22px;
    color: #cbd5e1;
    font-size: 1rem;
    line-height: 1.65;
    max-width: 680px;
}

.band-label {
    color: #a5b4fc;
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: .14em;
    text-transform: uppercase;
    margin: 0 0 5px;
}

.band-title {
    margin: 0 0 17px;
    font-size: 1.45rem;
    font-weight: 800;
    color: #fff;
    letter-spacing: -.025em;
}

/* Cards and tiles */

[class*="st-key-card_"] {
    background: rgba(8, 15, 30, .48) !important;
    border: 1px solid rgba(148, 163, 184, .2) !important;
    border-radius: 15px;
    box-shadow: 0 8px 20px rgba(2, 6, 23, .14);
    transition: transform .18s ease, border-color .18s ease, box-shadow .18s ease;
}

[class*="st-key-card_"]:hover {
    transform: translateY(-3px);
    border-color: rgba(103, 232, 249, .4) !important;
    box-shadow: 0 14px 28px rgba(2, 6, 23, .28);
}

[class*="st-key-band_"] [data-testid="stMetric"] {
    height: 100%;
    padding: 12px 14px;
    border: 1px solid rgba(148, 163, 184, .18);
    border-radius: 12px;
    background: rgba(8, 15, 30, .42);
}

.st-key-clock [data-testid="stMetricValue"] {
    font-size: 1.3rem;
    white-space: nowrap;
}

/* Card content */

.hub-card-bar {
    height: 4px;
    width: 42px;
    background: var(--c);
    border-radius: 10px;
    margin-bottom: 13px;
}

.hub-card-icon {
    font-size: 1.8rem;
    margin-bottom: 6px;
}

.hub-card-title {
    color: #fff;
    font-size: 1.04rem;
    font-weight: 800;
    margin-bottom: 7px;
}

.hub-card-text {
    color: #b8c4d8;
    font-size: .9rem;
    line-height: 1.55;
    min-height: 72px;
}

/* Reference card */

.st-key-card_reference_0 {
    border-color: rgba(196, 181, 253, .38) !important;
    background: linear-gradient(135deg, rgba(36, 28, 73, .5), rgba(8, 15, 30, .5)) !important;
}

@media (max-width: 700px) {
    [class*="st-key-band_"] { padding: 20px !important; }
    .st-key-band_hero { padding: 23px !important; }
    .band-title {
        font-size: 1.25rem;
    }
}

@media (prefers-reduced-motion: reduce) {
    [class*="st-key-card_"] { transition: none; }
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
        '<div class="band-label">Hub at a glance</div>'
        f'<p class="home-sub">{greeting()}! Your workspace for '
        'practical tools, science, strategy, and discovery. '
        'Pick a starting point and explore.</p>',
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
        '<div class="band-title">A closer look at science</div>',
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
