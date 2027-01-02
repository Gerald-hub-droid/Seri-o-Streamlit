"""Omnimax launchpad: a dashboard for tools, knowledge, and play."""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from core.assistant import open_assistant
from core.ui import greeting, setup_page


setup_page(
    "home",
    "Omnimax",
    "A universe of useful tools, ideas, and things to explore.",
    "✦",
    pills=["TOOLS", "KNOWLEDGE", "PLAY"],
)


CATALOG = [
    (
        "Tools",
        "Get things done",
        "Practical calculators and converters for everyday questions.",
        [
            ("📏", "Unit Converter", "Convert length, mass, pressure, energy, power, temperature, and more.",
             "views/unit_converter.py", "#22d3ee", "CONVERT"),
            ("💱", "Currency Converter", "Compare reference exchange rates across 15 major currencies.",
             "views/currency_converter.py", "#4ade80", "MONEY"),
            ("🧮", "BMI Calculator", "Calculate BMI and explore the healthy-weight range.",
             "views/bmi_calculator.py", "#fb923c", "HEALTH"),
        ],
    ),
    (
        "Knowledge",
        "Explore the world",
        "Interactive references that make science and geography easier to discover.",
        [
            ("⚛️", "Periodic Table", "Explore all 118 elements, their properties, families, and phases.",
             "views/periodic_table.py", "#a78bfa", "SCIENCE"),
            ("🌍", "Flags of the World", "Search countries, explore the map, and learn regional details.",
             "views/flags_of_the_world.py", "#38bdf8", "GEOGRAPHY"),
        ],
    ),
    (
        "Play",
        "Follow your curiosity",
        "Sharpen your strategy, test your logic, or explore a world of Pokémon.",
        [
            ("♟️", "Chess Corner", "Learn openings, tactics, mating patterns, and chess history.",
             "views/chess.py", "#fbbf24", "STRATEGY"),
            ("⚡", "Pokémon Encyclopedia", "Browse Pokédex entries, stats, type matchups, and evolutions.",
             "views/pokemon.py", "#fb7185", "DISCOVERY"),
            ("🔢", "Sudoku Studio", "Start a puzzle, choose a difficulty, and tune your board theme.",
             "views/sudoku.py", "#f1cf69", "LOGIC"),
        ],
    ),
]

HOME_CSS = """
.st-key-omnimax-hero {
    position:relative;
    overflow:hidden;
    padding:clamp(22px,4vw,38px) !important;
    margin:4px 0 22px;
    border:1px solid rgba(103,232,249,.23);
    border-radius:22px;
    background:
        radial-gradient(ellipse at 85% 25%,rgba(34,211,238,.14),transparent 38%),
        radial-gradient(ellipse at 10% 100%,rgba(167,139,250,.16),transparent 43%),
        linear-gradient(135deg,#111c33,#101a30 62%,#171936);
    box-shadow:0 18px 42px rgba(2,6,23,.28);
}
.st-key-omnimax-hero::after {
    content:""; position:absolute; width:270px; height:270px; right:-115px; top:-130px;
    border:1px solid rgba(103,232,249,.12); border-radius:50%;
    box-shadow:0 0 0 24px rgba(103,232,249,.025),0 0 0 52px rgba(167,139,250,.025);
    pointer-events:none;
}
.omni-kicker {
    color:#67e8f9; font-size:.7rem; font-weight:850;
    letter-spacing:.18em; text-transform:uppercase;
}
.omni-title {
    margin:9px 0 10px; color:#f8fafc; font-size:clamp(2rem,4vw,3.15rem);
    font-weight:900; line-height:1.03; letter-spacing:-.05em;
}
.omni-title span { color:#a78bfa; }
.omni-copy {
    max-width:570px; margin:0; color:#cbd5e1;
    font-size:.98rem; line-height:1.7;
}
.omni-orbit {
    display:flex; align-items:center; justify-content:center;
    width:min(100%,190px); aspect-ratio:1; margin:auto;
    border:1px solid rgba(103,232,249,.24); border-radius:50%;
    color:#67e8f9; font-size:clamp(72px,10vw,112px); font-weight:300;
    background:radial-gradient(circle,rgba(34,211,238,.13),transparent 68%);
    box-shadow:0 0 50px rgba(34,211,238,.1),inset 0 0 35px rgba(167,139,250,.08);
    text-shadow:0 0 30px rgba(103,232,249,.45);
}
.omni-section {
    padding:clamp(16px,2.5vw,24px); margin:0 0 18px;
    border:1px solid #263657; border-radius:18px;
    background:linear-gradient(145deg,#111c33,#0f172a);
    box-shadow:0 10px 26px rgba(2,6,23,.18);
}
.omni-section-head {
    display:flex; align-items:flex-end; justify-content:space-between;
    gap:12px; margin-bottom:15px;
}
.omni-eyebrow {
    color:#94a3b8; font-size:.66rem; font-weight:800;
    letter-spacing:.15em; text-transform:uppercase;
}
.omni-heading {
    margin:4px 0 0; color:#f8fafc; font-size:1.3rem;
    font-weight:850; letter-spacing:-.025em;
}
.omni-section-copy { color:#94a3b8; font-size:.78rem; }
[class*="st-key-omni-card-"] {
    height:100%;
    padding:16px !important;
    border:1px solid rgba(148,163,184,.2) !important;
    border-radius:14px;
    background:rgba(8,15,30,.56) !important;
    box-shadow:0 8px 20px rgba(2,6,23,.16);
    transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease;
}
[class*="st-key-omni-card-"]:hover {
    transform:translateY(-3px);
    border-color:rgba(103,232,249,.38) !important;
    box-shadow:0 14px 28px rgba(2,6,23,.28);
}
.omni-card-tag {
    display:inline-block; padding:4px 7px; margin-bottom:11px;
    border:1px solid color-mix(in srgb,var(--card-accent) 38%,transparent);
    border-radius:6px; color:var(--card-accent);
    background:color-mix(in srgb,var(--card-accent) 10%,transparent);
    font-size:.57rem; font-weight:850; letter-spacing:.12em;
}
.omni-card-icon { margin-bottom:8px; font-size:1.75rem; line-height:1; }
.omni-card-title { margin-bottom:6px; color:#f8fafc; font-size:1rem; font-weight:850; }
.omni-card-copy { min-height:55px; color:#aebbd0; font-size:.78rem; line-height:1.55; }
.st-key-omni-card-tools-0 { border-top:2px solid #22d3ee !important; }
.st-key-omni-card-tools-1 { border-top:2px solid #4ade80 !important; }
.st-key-omni-card-tools-2 { border-top:2px solid #fb923c !important; }
.st-key-omni-card-knowledge-0 { border-top:2px solid #a78bfa !important; }
.st-key-omni-card-knowledge-1 { border-top:2px solid #38bdf8 !important; }
.st-key-omni-card-play-0 { border-top:2px solid #fbbf24 !important; }
.st-key-omni-card-play-1 { border-top:2px solid #fb7185 !important; }
.st-key-omni-card-play-2 { border-top:2px solid #f1cf69 !important; }
.omni-footer {
    display:flex; align-items:center; justify-content:space-between;
    gap:12px; padding:13px 2px 4px; color:#64748b; font-size:.68rem;
    letter-spacing:.08em; text-transform:uppercase;
}
.omni-footer strong { color:#a5b4fc; }
@media(max-width:700px) {
    .st-key-omnimax-hero { padding:21px !important; }
    .omni-orbit { width:110px; font-size:64px; margin-top:8px; }
    .omni-section-head { align-items:flex-start; flex-direction:column; }
    .omni-card-copy { min-height:0; }
    .omni-footer { align-items:flex-start; flex-direction:column; }
}
@media(prefers-reduced-motion:reduce) {
    [class*="st-key-omni-card-"] { transition:none; }
}
"""

st.html(f"<style>{HOME_CSS}</style>")


@st.fragment(run_every="60s")
def clock_tile():
    now = datetime.now(ZoneInfo("Asia/Manila"))
    st.metric(
        "Philippine time",
        now.strftime("%I:%M %p"),
        now.strftime("%a, %b %d"),
        delta_color="off",
        delta_arrow="off",
    )


def render_cards(section_key, items):
    columns_per_row = 3
    for start in range(0, len(items), columns_per_row):
        cols = st.columns(columns_per_row, gap="medium")
        for index, (col, item) in enumerate(zip(cols, items[start:start + columns_per_row])):
            icon, title, description, path, color, tag = item
            card_index = start + index
            with col:
                with st.container(border=True, key=f"omni-card-{section_key}-{card_index}"):
                    st.markdown(
                        f"""
                        <div class="omni-card-tag" style="--card-accent:{color}">{tag}</div>
                        <div class="omni-card-icon">{icon}</div>
                        <div class="omni-card-title">{title}</div>
                        <div class="omni-card-copy">{description}</div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.page_link(path, label="Open", icon=":material/arrow_forward:", width="stretch")


with st.container(key="omnimax-hero"):
    left, right = st.columns([1.6, .7], vertical_alignment="center", gap="large")
    with left:
        st.markdown(
            f"""
            <div class="omni-kicker">Your all-in-one workspace</div>
            <div class="omni-title">{greeting()},<br>welcome to <span>Omnimax.</span></div>
            <p class="omni-copy">
                A place to solve, learn, explore, and play.
                Pick a path and see where it takes you.
            </p>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        st.page_link(
            "views/unit_converter.py",
            label="Explore the workspace",
            icon=":material/arrow_forward:",
            type="primary",
        )
    with right:
        st.markdown('<div class="omni-orbit" aria-hidden="true">✦</div>', unsafe_allow_html=True)

summary_columns = st.columns([1, 1, 1.2], gap="small")
summary_columns[0].metric("Destinations", sum(len(section[3]) for section in CATALOG))
summary_columns[1].metric("Ways to explore", len(CATALOG))
with summary_columns[2]:
    clock_tile()

for section_key, (section_label, heading, description, items) in enumerate(CATALOG):
    key = ("tools", "knowledge", "play")[section_key]
    with st.container(key=f"omni-section-{key}"):
        st.markdown(
            f"""
            <div class="omni-section-head">
                <div>
                    <div class="omni-eyebrow">{section_label}</div>
                    <div class="omni-heading">{heading}</div>
                </div>
                <div class="omni-section-copy">{description}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        render_cards(key, items)

with st.container(key="omni-section-about"):
    left, right = st.columns([1.5, 1], gap="large")
    with left:
        st.markdown(
            '<div class="omni-eyebrow">Need a hand?</div>'
            '<div class="omni-heading">Your shortcut to answers</div>',
            unsafe_allow_html=True,
        )
        st.write(
            "Ask the Omnimax assistant to open a page, explain a chess term, "
            "find an element, convert a value, or help you get started."
        )
        if st.button("💬  Open the assistant", type="primary"):
            open_assistant("home")
    with right:
        st.markdown(
            '<div class="omni-eyebrow">About the creator</div>'
            '<div class="omni-heading">Meet the person behind Omnimax</div>',
            unsafe_allow_html=True,
        )
        st.write("Visit the profile for background, education, and contact information.")
        st.page_link("views/profile.py", label="View Profile", icon=":material/person:")

st.markdown(
    '<div class="omni-footer"><span><strong>OMNIMAX</strong> · one workspace, many directions</span>'
    '<span>Tools · Knowledge · Play</span></div>',
    unsafe_allow_html=True,
)
