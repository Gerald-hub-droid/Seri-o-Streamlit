"""Shared look and feel for The Engineer's Hub."""

import html
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st


# ============================================================
# PAGE THEMES
# ============================================================

THEMES = {
    'home': ('#3b82f6', '#06b6d4'),
    'unit': ('#38bdf8', '#2563eb'),
    'currency': ('#10b981', '#06b6d4'),
    'bmi': ('#fb923c', '#f43f5e'),
    'periodic_table': ('#a78bfa', '#6366f1'),
    'flags': ('#38bdf8', '#fbbf24'),
    'chess': ('#fbbf24', '#92400e'),
    'pokemon': ('#f43f5e', '#f59e0b'),
    'sudoku': ('#2dd4bf', '#059669'),
    'profile': ('#34d399', '#0f766e'),
}

PAGE_STORIES = {
    'home': ('THE WORKSHOP', 'Every great idea begins with curiosity. Explore, experiment, and turn what you learn into something meaningful.'),
    'unit': ('THE MEASUREMENT LAB', 'Precision is the foundation of every successful design. Convert, compare, and make every measurement count.'),
    'currency': ('GLOBAL EXCHANGE', 'Value travels across borders. Explore currencies and understand the connections behind every exchange.'),
    'bmi': ('WELLNESS STUDIO', 'Understanding your measurements is one step toward understanding your well-being. Explore your results with context.'),
    'periodic_table': ('ELEMENTAL LABORATORY', 'Discover the building blocks of matter, from familiar elements to the remarkable chemistry that shapes our universe.'),
    'flags': ('THE GLOBAL ATLAS', 'Every flag tells a story. Travel across continents, discover countries, and learn what makes each place unique.'),
    'chess': ("THE GRANDMASTER'S HALL", 'Every move creates an opportunity. Study the patterns, sharpen your strategy, and think several moves ahead.'),
    'pokemon': ('THE POKÉDEX ARCHIVE', 'A world of extraordinary creatures awaits. Explore their traits, evolutions, and stories one discovery at a time.'),
    'sudoku': ('THE LOGIC CHAMBER', 'Behind every empty cell lies a possibility. Find the pattern, trust your reasoning, and solve one square at a time.'),
    'profile': ("THE CREATOR'S SPACE", 'Every creation begins with a person driven by curiosity, creativity, and the desire to build something meaningful.'),
}


def _rgb(hex_color):
    value = hex_color.lstrip('#')
    return ', '.join(
        str(int(value[i:i + 2], 16))
        for i in (0, 2, 4)
    )


# ============================================================
# SHARED CSS
# ============================================================

_BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --space-sm: 10px;
    --space-md: 18px;
    --space-lg: 24px;
}

html, body, .stApp {
    font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
}

[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"]:not(:has(> [data-testid="stLayoutWrapper"] > .st-key-topnav)) {
    gap: var(--space-md);
}

.hero-band {
    margin-left: calc(50% - 50vw);
    width: 100vw;
    margin-top: -24px;
    margin-bottom: var(--space-lg);
    padding: 24px 0 54px;
    background:
        linear-gradient(120deg, rgba(var(--accent-rgb), 0.62), rgba(var(--accent2-rgb), 0.26)),
        #0f172a;
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 34px), 0 100%);
}

.hb-inner {
    max-width: 1180px;
    min-height: 148px;
    margin: 0 auto;
    padding: 22px 24px 12px;
    display: flex;
    align-items: center;
    gap: 18px;
}

.hb-icon {
    flex: 0 0 auto;
    width: 60px;
    height: 60px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    background: rgba(2, 6, 23, 0.35);
    border: 1px solid rgba(255, 255, 255, 0.28);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.3);
}

.hb-inner h1 {
    margin: 0;
    padding: 0;
    font-size: 2rem;
    font-weight: 800;
    letter-spacing: -0.01em;
    color: #fff;
}

.hb-inner p {
    margin: 4px 0 0;
    color: #dbe7ff;
    font-size: 1rem;
}

.hero-band {
    position: relative;
    isolation: isolate;
    background:
        radial-gradient(circle at 82% 22%, rgba(var(--accent-rgb),.24), transparent 28%),
        linear-gradient(115deg, rgba(var(--accent-rgb),.34), rgba(var(--accent2-rgb),.18) 58%, #0b1222 100%),
        #0b1222;
    border-bottom: 1px solid rgba(var(--accent-rgb),.28);
}
.hero-band::after {
    content: ''; position:absolute; z-index:-1; right:7%; top:12%; width:190px; height:190px;
    border:1px solid rgba(255,255,255,.09); border-radius:50%;
    box-shadow:0 0 0 22px rgba(255,255,255,.018), 0 0 0 48px rgba(255,255,255,.014);
}
.hb-eyebrow { color:rgba(255,255,255,.72); font-size:.68rem; font-weight:800; letter-spacing:.2em; margin-bottom:7px; }
.hb-story { max-width:760px; margin-top:9px !important; color:#e2e8f0 !important; font-size:.88rem !important; line-height:1.65; }
.hub-story-card { display:flex; gap:13px; align-items:flex-start; padding:15px 18px; margin:0 0 22px; border:1px solid rgba(var(--accent-rgb),.25); border-radius:15px; background:linear-gradient(110deg,rgba(var(--accent-rgb),.11),rgba(15,23,42,.35)); box-shadow:0 8px 26px rgba(0,0,0,.12); }
.hub-story-mark { width:34px; height:34px; flex:0 0 34px; display:grid; place-items:center; border-radius:11px; background:rgba(var(--accent-rgb),.16); color:var(--accent); font-size:17px; }
.hub-story-label { color:var(--accent); font-size:.65rem; font-weight:850; letter-spacing:.16em; margin-bottom:3px; }
.hub-story-copy { color:#cbd5e1; font-size:.86rem; line-height:1.55; }
.hero-unit .hb-icon { border-radius:50%; }
.hero-currency { border-radius:0 0 0 44px; }
.hero-bmi .hb-icon { transform:rotate(-5deg); }
.hero-periodic_table { clip-path:polygon(0 0,100% 0,100% calc(100% - 22px),0 100%); }
.hero-flags .hb-icon { border-radius:50%; }
.hero-chess { border-bottom:2px solid rgba(251,191,36,.42); }
.hero-pokemon .hb-icon { border-radius:50%; box-shadow:0 0 28px rgba(var(--accent-rgb),.3); }
.hero-sudoku .hb-icon { border-radius:9px; transform:rotate(-3deg); }
.hero-profile { border-radius:0 0 34px 0; }

.hb-inner .pills {
    margin-top: 10px;
}

.pill {
    display: inline-block;
    margin: 0 6px 4px 0;
    padding: 3px 12px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #e2e8f0;
    background: rgba(2, 6, 23, 0.32);
    border: 1px solid rgba(255, 255, 255, 0.28);
}

[data-testid="stMetric"] {
    background: #111c33;
    border: 1px solid #1f2d4d;
    border-left: 4px solid var(--accent);
    border-radius: 14px;
    padding: var(--space-md) 20px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px;
    border-color: rgba(var(--accent-rgb),.18) !important;
}

.stButton > button[kind=secondary], .stDownloadButton > button {
    border-color: rgba(var(--accent-rgb),.34) !important;
    transition: border-color .18s ease, transform .18s ease, box-shadow .18s ease;
}
.stButton > button[kind=secondary]:hover, .stDownloadButton > button:hover {
    border-color: var(--accent) !important; box-shadow:0 5px 18px rgba(var(--accent-rgb),.12); transform:translateY(-1px);
}

[data-testid="stVerticalBlockBorderWrapper"] > div {
    padding: 4px 6px;
}

.hub-card-icon {
    font-size: 30px;
    line-height: 1;
    margin-bottom: var(--space-sm);
}

.hub-card-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #fff;
    margin-bottom: 6px;
}

.hub-card-text {
    color: #a8b8d6;
    font-size: 0.92rem;
    min-height: 3.2em;
    margin-bottom: var(--space-sm);
}

.hub-card-bar {
    height: 4px;
    border-radius: 4px;
    margin-bottom: var(--space-md);
    background: linear-gradient(90deg, var(--c), transparent);
}

.result-card {
    padding: 22px 24px;
    border-radius: 16px;
    background:
        linear-gradient(135deg, rgba(var(--accent-rgb), 0.16), rgba(var(--accent2-rgb), 0.06)),
        #0f172a;
    border: 1px solid rgba(var(--accent-rgb), 0.4);
}

.result-label {
    color: #94a3b8;
    font-size: 0.9rem;
    margin-bottom: 6px;
}

.result-value {
    font-size: 2.3rem;
    font-weight: 800;
    color: #fff;
    line-height: 1.15;
    overflow-wrap: anywhere;
}

.result-value span {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--accent);
    margin-left: 6px;
}

.result-note {
    color: #94a3b8;
    font-size: 0.85rem;
    margin-top: var(--space-sm);
}

.muted {
    color: #94a3b8;
}

[data-testid="stTab"][aria-selected="true"],
[data-testid="stTab"][aria-selected="true"] p,
button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--accent) !important;
}

.react-aria-SelectionIndicator,
div[data-baseweb="tab-highlight"] {
    background-color: var(--accent) !important;
}

button[data-testid="stBaseButton-primary"],
button[data-testid="stBaseButton-primaryFormSubmit"],
button[kind="primary"],
button[kind="primaryFormSubmit"],
a[data-testid="stBaseLinkButton-primary"] {
    background: linear-gradient(90deg, var(--accent), var(--accent2)) !important;
    border: none !important;
    color: #fff !important;
}

a[data-testid="stBaseLinkButton-primary"] p,
a[data-testid="stBaseLinkButton-primary"] {
    color: #fff !important;
}

button[data-testid="stBaseButton-secondary"]:hover,
button[kind="secondary"]:hover {
    border-color: var(--accent) !important;
    color: var(--accent) !important;
}

a {
    color: var(--accent);
}

div[data-baseweb="input"],
div[data-baseweb="select"] > div,
div[data-baseweb="textarea"] {
    border-radius: 10px;
}

.timeline {
    position: relative;
    margin: 12px 0 0 8px;
    padding-left: 26px;
    border-left: 2px solid rgba(var(--accent-rgb), 0.45);
}

.tl-item {
    position: relative;
    margin-bottom: var(--space-lg);
}

.tl-item::before {
    content: '';
    position: absolute;
    left: -35px;
    top: 6px;
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 0 4px rgba(var(--accent-rgb), 0.25);
}

.tl-years {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: var(--accent);
    text-transform: uppercase;
}

.tl-title {
    font-size: 1.08rem;
    font-weight: 700;
    color: #fff;
    margin: 2px 0;
}

.tl-school {
    color: #cbd5e1;
    font-size: 0.95rem;
}

.tl-detail {
    color: #94a3b8;
    font-size: 0.9rem;
    margin-top: 2px;
}

.avatar {
    width: 140px;
    height: 140px;
    border-radius: 50%;
    margin: 0 auto 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 3rem;
    font-weight: 800;
    color: #fff;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    box-shadow: 0 10px 30px rgba(var(--accent-rgb), 0.35);
}

.kv {
    display: flex;
    justify-content: space-between;
    gap: var(--space-md);
    padding: 11px 0;
    border-bottom: 1px solid #1f2d4d;
}

.kv:last-child {
    border-bottom: none;
}

.kv .k {
    color: #94a3b8;
    font-size: 0.85rem;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.kv .v {
    color: #e2e8f0;
    font-weight: 600;
    text-align: right;
}

.type-badge {
    display: inline-block;
    padding: 4px 14px;
    margin-right: 6px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 700;
    color: #fff;
}

.stat-row {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: var(--space-sm) 0;
}

.stat-name {
    width: 130px;
    color: #94a3b8;
    font-size: 0.88rem;
}

.stat-val {
    width: 40px;
    text-align: right;
    font-weight: 700;
    color: #fff;
}

.stat-track {
    flex: 1;
    height: 10px;
    border-radius: 6px;
    background: #1b2744;
    overflow: hidden;
}

.stat-fill {
    height: 100%;
    border-radius: 6px;
}

.scale-bar {
    position: relative;
    display: flex;
    height: 16px;
    border-radius: 8px;
    overflow: hidden;
    margin: 26px 0 8px;
}

.scale-bar div {
    height: 100%;
}

.scale-marker {
    position: absolute;
    top: -9px;
    width: 4px;
    height: 34px;
    background: #fff;
    border-radius: 2px;
    box-shadow: 0 0 8px rgba(255,255,255,.8);
}

.scale-labels {
    display: flex;
    justify-content: space-between;
    color: #94a3b8;
    font-size: 0.75rem;
}
"""


# ============================================================
# DATE AND TIME HELPERS
# ============================================================

def now_manila():
    return datetime.now(ZoneInfo('Asia/Manila'))


def greeting():
    hour = now_manila().hour

    return (
        'Good morning' if hour < 12
        else 'Good afternoon' if hour < 18
        else 'Good evening'
    )


# ============================================================
# PAGE SETUP
# ============================================================

def setup_page(
    theme,
    title,
    subtitle='',
    icon='',
    pills=(),
    header=True,
):
    """Inject shared styling and optionally render the page header."""

    accent, accent2 = THEMES.get(
        theme,
        THEMES['home'],
    )

    page_css = ''
    if theme == 'sudoku':
        # Sudoku's page source is intentionally preserved; theme its existing
        # inline header from the shared stylesheet instead.
        page_css = '''
        [style*="#263d83"] {
            background: linear-gradient(120deg, #0f766e, #134e4a) !important;
            border: 1px solid rgba(45,212,191,.35) !important;
            box-shadow: 0 12px 32px rgba(13,148,136,.13) !important;
        }
        '''

    st.html(
        f"<style>{_BASE_CSS}:root{{--accent:{accent};--accent2:{accent2};"
        f"--accent-rgb:{_rgb(accent)};--accent2-rgb:{_rgb(accent2)};}}{page_css}</style>"
    )

    story_label, story_text = PAGE_STORIES.get(theme, PAGE_STORIES['home'])

    if not header:
        st.markdown(
            '<div class=hub-story-card><div class=hub-story-mark>✦</div>'
            f'<div><div class=hub-story-label>{html.escape(story_label)}</div>'
            f'<div class=hub-story-copy>{html.escape(story_text)}</div></div></div>',
            unsafe_allow_html=True,
        )
        return

    pill_html = ''.join(
        f'<span class="pill">{html.escape(p)}</span>'
        for p in pills
    )

    st.markdown(
        f'<div class="hero-band hero-{html.escape(theme)}"><div class="hb-inner">'
        f'<div class="hb-icon">{html.escape(icon)}</div>'
        f'<div><div class=hb-eyebrow>{html.escape(story_label)}</div>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p>'
        f'<p class=hb-story>{html.escape(story_text)}</p>'
        f'{f"<div class=pills>{pill_html}</div>" if pill_html else ""}'
        '</div></div></div>',
        unsafe_allow_html=True,
    )


# ============================================================
# SHARED FULL-SCREEN LOADING SCREEN
# ============================================================



def render_loading_screen(
    message="INITIALIZING ENGINEER'S HUB",
    subtitle="Preparing your engineering workspace",
    duration=0.0,
):
    """Display the full-screen animated engineering loader."""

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
                background: radial-gradient(
                    circle at center,
                    #102a49 0%,
                    #09172b 55%,
                    #050d19 100%
                );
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
                text-shadow: 0 0 20px rgba(103,232,249,.8),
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

            <div class="loader-message">{html.escape(str(message))}</div>
            <div class="loader-subtitle">{html.escape(str(subtitle))}</div>

            <div class="loader-track">
                <div class="loader-progress"></div>
            </div>

            <div class="loader-footer">
                THE ENGINEER'S HUB • ENGINEERING SYSTEMS
            </div>
        </div>
        """)

    if duration > 0:
        time.sleep(duration)

    placeholder.empty()
    return placeholder


# ============================================================
# RESULT CARD
# ============================================================

def result_card(label, value, unit='', note=''):
    """Display a highlighted result card."""

    unit_html = (
        f'<span>{html.escape(str(unit))}</span>'
        if unit else ''
    )

    note_html = (
        f'<div class="result-note">{html.escape(str(note))}</div>'
        if note else ''
    )

    st.markdown(
        f'<div class="result-card">'
        f'<div class="result-label">{html.escape(str(label))}</div>'
        f'<div class="result-value">{html.escape(str(value))}{unit_html}</div>'
        f'{note_html}'
        f'</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# KEY-VALUE ROWS
# ============================================================

def key_value_rows(rows):
    """Render clean label/value rows."""

    body = ''.join(
        f'<div class="kv">'
        f'<div class="k">{html.escape(str(k))}</div>'
        f'<div class="v">{html.escape(str(v))}</div>'
        f'</div>'
        for k, v in rows
    )

    st.markdown(
        body,
        unsafe_allow_html=True,
    )
