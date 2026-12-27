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
    'unit': ('#06b6d4', '#3b82f6'),
    'currency': ('#22c55e', '#06b6d4'),
    'bmi': ('#f97316', '#ef4444'),
    'periodic_table': ('#a78bfa', '#22d3ee'),
    'flags': ('#f43f5e', '#f59e0b'),
    'chess': ('#f59e0b', '#b45309'),
    'pokemon': ('#ef4444', '#f59e0b'),
    'sudoku': ('#8b7cf6', '#40c9a2'),
    'profile': ('#10b981', '#3b82f6'),
}

PAGE_STORIES = {
    'home': (
        'THE ENGINEER\'S HUB',
        'A curious mind needs room to roam: discover practical tools, new ideas, and fresh ways to learn.',
    ),
    'unit': (
        'THE MEASUREMENT LAB',
        'Every great design begins with a number that makes sense.',
    ),
    'currency': (
        'THE GLOBAL EXCHANGE',
        'Follow value across borders, one clear conversion at a time.',
    ),
    'bmi': (
        'YOUR WELLNESS SNAPSHOT',
        'Put the numbers in context, then use them as a starting point.',
    ),
    'periodic_table': (
        'THE ELEMENTAL ATLAS',
        'Meet the building blocks of matter and uncover what makes each one unique.',
    ),
    'flags': (
        'A WORLD OF STORIES',
        'Travel from country to country through the colors and symbols on every flag.',
    ),
    'chess': (
        'THE STRATEGY ROOM',
        'From the first opening move to the final checkmate, every choice tells a story.',
    ),
    'pokemon': (
        'THE FIELD RESEARCH JOURNAL',
        'Step into the tall grass and discover the remarkable worlds behind every species.',
    ),
    'sudoku': (
        'THE LOGIC LAB',
        'A quiet grid, nine numbers, and a satisfying story hidden in every deduction.',
    ),
    'profile': (
        'THE PERSON BEHIND THE PROJECT',
        'Every tool starts with curiosity. Here is a little of the journey behind this one.',
    ),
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
    position: relative;
    margin-left: calc(50% - 50vw);
    width: 100vw;
    margin-top: -24px;
    margin-bottom: var(--space-lg);
    padding: 24px 0 58px;
    background:
        radial-gradient(circle at 84% 18%, rgba(var(--accent2-rgb), 0.4), transparent 27%),
        linear-gradient(120deg, rgba(var(--accent-rgb), 0.7), rgba(var(--accent2-rgb), 0.24)),
        #0f172a;
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 34px), 0 100%);
}

.hb-inner {
    max-width: 1180px;
    min-height: 174px;
    margin: 0 auto;
    padding: 22px 24px 20px;
    display: flex;
    align-items: center;
    gap: 18px;
}

.hb-copy {
    min-width: 0;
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
    font-size: clamp(1.65rem, 3vw, 2.25rem);
    font-weight: 800;
    letter-spacing: -0.035em;
    color: #fff;
}

.hb-kicker {
    margin-bottom: 5px;
    color: rgba(255, 255, 255, 0.8);
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.16em;
}

.hb-inner .hb-subtitle {
    margin: 4px 0 0;
    color: #dbe7ff;
    font-size: 1rem;
}

.hb-story {
    max-width: 760px;
    margin-top: 11px;
    padding-left: 11px;
    border-left: 2px solid var(--accent2);
    color: #f1f5f9;
    font-size: 0.88rem;
    line-height: 1.5;
}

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

div[data-testid="stMarkdown"] div[style*="#263d83"] {
    background: linear-gradient(120deg, var(--accent), var(--accent2)) !important;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 14px 36px rgba(var(--accent-rgb), 0.2);
}

div[data-testid="stMarkdown"] div[style*="#263d83"]::before {
    content: "THE LOGIC LAB  ·  9 × 9";
    display: block;
    margin-bottom: 10px;
    color: rgba(255, 255, 255, 0.78);
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.16em;
}

div[data-testid="stMarkdown"] div[style*="#263d83"]::after {
    content: "A quiet grid, nine numbers, and a satisfying story hidden in every deduction.";
    display: block;
    margin-top: 12px;
    color: #e8e6ff;
    font-size: 0.9rem;
    line-height: 1.55;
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

    st.html(
        f"<style>{_BASE_CSS}:root{{--accent:{accent};--accent2:{accent2};"
        f"--accent-rgb:{_rgb(accent)};--accent2-rgb:{_rgb(accent2)};}}</style>"
    )

    if not header or theme == 'sudoku':
        return

    pill_html = ''.join(
        f'<span class="pill">{html.escape(p)}</span>'
        for p in pills
    )
    kicker, story = PAGE_STORIES.get(
        theme,
        ('THE ENGINEER\'S HUB', subtitle),
    )

    st.markdown(
        '<div class="hero-band"><div class="hb-inner">'
        f'<div class="hb-icon">{html.escape(icon)}</div>'
        f'<div class="hb-copy"><div class="hb-kicker">{html.escape(kicker)}</div>'
        f'<h1>{html.escape(title)}</h1>'
        f'<p class="hb-subtitle">{html.escape(subtitle)}</p>'
        f'<div class="hb-story">{html.escape(story)}</div>'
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
