"""Shared look and feel for The Engineer's Hub.

Every page calls `setup_page(theme, title, subtitle, icon)` first. The theme key picks the
page's accent colors, so each section of the app has its own identity while sharing one
consistent design system.
"""

import html
from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

# theme key -> (accent, secondary accent)
THEMES = {
    'home': ('#3b82f6', '#06b6d4'),
    'unit': ('#06b6d4', '#3b82f6'),
    'currency': ('#22c55e', '#06b6d4'),
    'bmi': ('#f97316', '#ef4444'),
    'chess': ('#f59e0b', '#b45309'),
    'pokemon': ('#ef4444', '#f59e0b'),
    'profile': ('#10b981', '#3b82f6'),
}


def _rgb(hex_color):
    value = hex_color.lstrip('#')
    return ', '.join(str(int(value[i:i + 2], 16)) for i in (0, 2, 4))


_BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --space-sm: 10px;
    --space-md: 18px;
    --space-lg: 24px;
}

html, body, .stApp { font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif; }

/* ---- uniform vertical rhythm (keeps sticky topnav compact) ---- */
[data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"]:not(:has(> [data-testid="stLayoutWrapper"] > .st-key-topnav)) {
    gap: var(--space-md);
}
[data-testid="stElementContainer"],
[data-testid="stCaptionContainer"] {
    margin-top: 0;
    margin-bottom: 0;
}

/* ---- hero band: full width, angled bottom edge, tinted with the page accent ---- */
.hero-band {
    margin-left: calc(50% - 50vw); width: 100vw; margin-top: -24px; margin-bottom: var(--space-lg); padding: 24px 0 54px;
    background:
        linear-gradient(120deg, rgba(var(--accent-rgb), 0.62), rgba(var(--accent2-rgb), 0.26)),
        #0f172a;
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 34px), 0 100%);
}
.hb-inner {
    max-width: 1180px; min-height: 148px; margin: 0 auto; padding: 22px 24px 12px;
    display: flex; align-items: center; gap: 18px;
}
.hb-icon {
    flex: 0 0 auto; width: 60px; height: 60px; border-radius: 16px; display: flex; align-items: center; justify-content: center;
    font-size: 30px; background: rgba(2, 6, 23, 0.35); border: 1px solid rgba(255, 255, 255, 0.28);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.3);
}
.hb-inner h1 { margin: 0; padding: 0; font-size: 2rem; font-weight: 800; letter-spacing: -0.01em; color: #fff; }
.hb-inner p { margin: 4px 0 0; color: #dbe7ff; font-size: 1rem; }
.hb-inner .pills { margin-top: 10px; }
.pill {
    display: inline-block; margin: 0 6px 4px 0; padding: 3px 12px; border-radius: 999px; font-size: 0.78rem; font-weight: 600;
    color: #e2e8f0; background: rgba(2, 6, 23, 0.32); border: 1px solid rgba(255, 255, 255, 0.28);
}

/* ---- cards, tiles, results ---- */
[data-testid="stMetric"] {
    background: #111c33; border: 1px solid #1f2d4d; border-left: 4px solid var(--accent);
    border-radius: 14px; padding: var(--space-md) 20px;
}
[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; }
[data-testid="stVerticalBlockBorderWrapper"] > div { padding: 4px 6px; }
.hub-card-icon { font-size: 30px; line-height: 1; margin-bottom: var(--space-sm); }
.hub-card-title { font-size: 1.1rem; font-weight: 700; color: #fff; margin-bottom: 6px; }
.hub-card-text { color: #a8b8d6; font-size: 0.92rem; min-height: 3.2em; margin-bottom: var(--space-sm); }
.hub-card-bar { height: 4px; border-radius: 4px; margin-bottom: var(--space-md); background: linear-gradient(90deg, var(--c), transparent); }
.result-card {
    padding: 22px 24px; border-radius: 16px;
    background: linear-gradient(135deg, rgba(var(--accent-rgb), 0.16), rgba(var(--accent2-rgb), 0.06)), #0f172a;
    border: 1px solid rgba(var(--accent-rgb), 0.4);
}
.result-label { color: #94a3b8; font-size: 0.9rem; margin-bottom: 6px; }
.result-value { font-size: 2.3rem; font-weight: 800; color: #fff; line-height: 1.15; overflow-wrap: anywhere; }
.result-value span { font-size: 1.1rem; font-weight: 600; color: var(--accent); margin-left: 6px; }
.result-note { color: #94a3b8; font-size: 0.85rem; margin-top: var(--space-sm); }
.muted { color: #94a3b8; }

/* ---- tabs and buttons pick up the page accent ---- */
[data-testid="stTab"][aria-selected="true"], [data-testid="stTab"][aria-selected="true"] p,
button[data-baseweb="tab"][aria-selected="true"] { color: var(--accent) !important; }
.react-aria-SelectionIndicator, div[data-baseweb="tab-highlight"] { background-color: var(--accent) !important; }
button[data-testid="stBaseButton-primary"], button[data-testid="stBaseButton-primaryFormSubmit"], button[kind="primary"], button[kind="primaryFormSubmit"], a[data-testid="stBaseLinkButton-primary"] {
    background: linear-gradient(90deg, var(--accent), var(--accent2)) !important; border: none !important; color: #fff !important;
}
a[data-testid="stBaseLinkButton-primary"] p, a[data-testid="stBaseLinkButton-primary"] { color: #fff !important; }
button[data-testid="stBaseButton-secondary"]:hover, button[kind="secondary"]:hover {
    border-color: var(--accent) !important; color: var(--accent) !important;
}
