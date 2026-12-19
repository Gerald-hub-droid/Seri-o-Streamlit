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
    'home':     {'accent': '#6366f1', 'accent2': '#ec4899'},
    'unit':     {'accent': '#14b8a6', 'accent2': '#0ea5e9'},
    'currency': {'accent': '#84cc16', 'accent2': '#10b981'},
    'bmi':      {'accent': '#f97316', 'accent2': '#ef4444'},
    'chess':    {'accent': '#eab308', 'accent2': '#92400e'},
    'pokemon':  {'accent': '#ef4444', 'accent2': '#facc15'},
    'profile':  {'accent': '#a855f7', 'accent2': '#22d3ee'},
}


def _rgb(hex_color):
    value = hex_color.lstrip('#')
    return ', '.join(str(int(value[i:i + 2], 16)) for i in (0, 2, 4))


_BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, .stApp { font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif; }

/* ---- hide Streamlit chrome so it feels like a standalone app ---- */
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"], .stDeployButton { display: none !important; }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }

/* ---- sidebar ---- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--bg) 0%, var(--surface) 100%);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebarNav"] a, [data-testid="stSidebarNavLink"] { border-radius: 10px; }
[data-testid="stSidebarNav"] a[aria-current="page"], [data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(var(--accent-rgb), 0.18) !important;
    box-shadow: inset 3px 0 0 var(--accent);
}

/* ---- page header banner ---- */
.page-header {
    display: flex; align-items: center; gap: 18px;
    padding: 22px 26px; margin-bottom: 22px; border-radius: 18px;
    background:
        linear-gradient(120deg, rgba(var(--accent-rgb), 0.24), rgba(var(--accent2-rgb), 0.08)),
        var(--surface);
    border: 1px solid rgba(var(--accent-rgb), 0.38);
}
.page-header .ph-icon {
    flex: 0 0 auto; width: 58px; height: 58px; border-radius: 16px;
    display: flex; align-items: center; justify-content: center; font-size: 30px;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    box-shadow: 0 8px 22px rgba(var(--accent-rgb), 0.35);
}
.page-header h1 { margin: 0; padding: 0; font-size: 1.85rem; font-weight: 800; letter-spacing: -0.01em; color: #fff; }
.page-header p { margin: 4px 0 0; color: #a5b4cf; font-size: 0.97rem; }
.page-header .pills { margin-top: 10px; }
.pill {
    display: inline-block; margin: 0 6px 4px 0; padding: 3px 12px; border-radius: 999px; font-size: 0.78rem; font-weight: 600;
    color: #e2e8f0; background: rgba(var(--accent-rgb), 0.18); border: 1px solid rgba(var(--accent-rgb), 0.4);
}

/* ---- cards, tiles, results ---- */
[data-testid="stMetric"] {
    background: var(--surface-2); border: 1px solid var(--border); border-left: 4px solid var(--accent);
    border-radius: 14px; padding: 14px 18px;
}
[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; }
.hub-card-icon { font-size: 30px; line-height: 1; margin-bottom: 8px; }
.hub-card-title { font-size: 1.1rem; font-weight: 700; color: #fff; margin-bottom: 4px; }
.hub-card-text { color: #94a3b8; font-size: 0.92rem; min-height: 2.8em; }
.hub-card-bar { height: 4px; border-radius: 4px; margin-bottom: 14px; background: linear-gradient(90deg, var(--c), transparent); }
.result-card {
    padding: 22px 24px; border-radius: 16px;
    background: linear-gradient(135deg, rgba(var(--accent-rgb), 0.16), rgba(var(--accent2-rgb), 0.06)), var(--surface);
    border: 1px solid rgba(var(--accent-rgb), 0.4);
}
.result-label { color: #94a3b8; font-size: 0.9rem; margin-bottom: 4px; }
.result-value { font-size: 2.3rem; font-weight: 800; color: #fff; line-height: 1.15; overflow-wrap: anywhere; }
.result-value span { font-size: 1.1rem; font-weight: 600; color: var(--accent); margin-left: 6px; }
.result-note { color: #94a3b8; font-size: 0.85rem; margin-top: 8px; }
.muted { color: #94a3b8; }

/* ---- tabs and buttons pick up the page accent ---- */
button[data-baseweb="tab"][aria-selected="true"] { color: var(--accent) !important; }
div[data-baseweb="tab-highlight"] { background-color: var(--accent) !important; }
button[data-testid="stBaseButton-primary"], button[kind="primary"] {
    background: linear-gradient(90deg, var(--accent), var(--accent2)) !important; border: none !important; color: #fff !important;
}
button[data-testid="stBaseButton-secondary"]:hover, button[kind="secondary"]:hover {
    border-color: var(--accent) !important; color: var(--accent) !important;
}
a { color: var(--accent); }
div[data-baseweb="input"], div[data-baseweb="select"] > div, div[data-baseweb="textarea"] { border-radius: 10px; }

/* ---- profile timeline ---- */
.timeline { position: relative; margin: 8px 0 0 8px; padding-left: 26px; border-left: 2px solid rgba(var(--accent-rgb), 0.45); }
.tl-item { position: relative; margin-bottom: 22px; }
.tl-item::before {
    content: ''; position: absolute; left: -35px; top: 6px; width: 14px; height: 14px; border-radius: 50%;
    background: var(--accent); box-shadow: 0 0 0 4px rgba(var(--accent-rgb), 0.25);
}
.tl-years { font-size: 0.78rem; font-weight: 700; letter-spacing: 0.06em; color: var(--accent); text-transform: uppercase; }
.tl-title { font-size: 1.08rem; font-weight: 700; color: #fff; margin: 2px 0; }
.tl-school { color: #cbd5e1; font-size: 0.95rem; }
.tl-detail { color: #94a3b8; font-size: 0.9rem; margin-top: 2px; }
.avatar {
    width: 140px; height: 140px; border-radius: 50%; margin: 0 auto 12px; display: flex; align-items: center; justify-content: center;
    font-size: 3rem; font-weight: 800; color: #fff; background: linear-gradient(135deg, var(--accent), var(--accent2));
    box-shadow: 0 10px 30px rgba(var(--accent-rgb), 0.35);
}
.kv { display: flex; justify-content: space-between; gap: 16px; padding: 10px 0; border-bottom: 1px solid var(--border); }
.kv:last-child { border-bottom: none; }
.kv .k { color: #94a3b8; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em; }
.kv .v { color: #e2e8f0; font-weight: 600; text-align: right; }

/* ---- pokemon / generic badges and bars ---- */
.type-badge { display: inline-block; padding: 3px 14px; margin-right: 6px; border-radius: 999px; font-size: 0.8rem; font-weight: 700; color: #fff; }
.stat-row { display: flex; align-items: center; gap: 12px; margin: 8px 0; }
.stat-name { width: 130px; color: #94a3b8; font-size: 0.88rem; }
.stat-val { width: 40px; text-align: right; font-weight: 700; color: #fff; }
.stat-track { flex: 1; height: 10px; border-radius: 6px; background: var(--surface-2); overflow: hidden; }
.stat-fill { height: 100%; border-radius: 6px; }
.scale-bar { position: relative; display: flex; height: 16px; border-radius: 8px; overflow: hidden; margin: 26px 0 6px; }
.scale-bar div { height: 100%; }
.scale-marker { position: absolute; top: -9px; width: 4px; height: 34px; background: #fff; border-radius: 2px; box-shadow: 0 0 8px rgba(255,255,255,.8); }
.scale-labels { display: flex; justify-content: space-between; color: #94a3b8; font-size: 0.75rem; }

/* angled top navigation bar */
[data-testid="stAppViewContainer"] nav,
[data-testid="stMain"] nav,
[data-testid="stNavigation"],
[data-testid="stTopNav"] {
    background: linear-gradient(90deg, rgba(var(--accent-rgb), 0.22), var(--surface)) !important;
    border-bottom: 1px solid rgba(var(--accent-rgb), 0.45);
    clip-path: polygon(0 0, 100% 0, 97% 100%, 3% 100%);
    padding: 0.5rem 2.5rem;
    margin-bottom: 1.2rem;
}
[data-testid="stAppViewContainer"] nav a[aria-current="page"],
[data-testid="stMain"] nav a[aria-current="page"] {
    background: rgba(var(--accent-rgb), 0.3) !important;
    border-radius: 0;
    transform: skewX(-12deg);
}
[data-testid="stHeader"] nav,
[data-testid="stHeader"] [role="navigation"] {
    background: linear-gradient(90deg, rgba(var(--accent-rgb), 0.22), var(--surface)) !important;
    border-bottom: 1px solid rgba(var(--accent-rgb), 0.45);
    clip-path: polygon(0 0, 100% 0, 97% 100%, 3% 100%);
    padding: 0.5rem 1.5rem;
}
"""


def now_manila():
    return datetime.now(ZoneInfo('Asia/Manila'))


def greeting():
    hour = now_manila().hour
    return 'Good morning' if hour < 12 else 'Good afternoon' if hour < 18 else 'Good evening'


def setup_page(theme, title, subtitle='', icon='', pills=(), header=True):
    """Inject the shared CSS with this page's accent colors and (optionally) render the page header."""
    theme_colors = THEMES.get(theme, THEMES['home'])
    accent, accent2 = theme_colors['accent'], theme_colors['accent2']
    extra_css = (
        ".stApp { background: radial-gradient(circle at 100% 0%, "
        "rgba(var(--accent-rgb), 0.16), transparent 55%), var(--bg) !important; }"
        "section[data-testid='stSidebar'] { background: linear-gradient(180deg, "
        "rgba(var(--accent-rgb), 0.14), var(--bg) 70%) !important; }"
    )
    st.markdown(
        f"<style>{_BASE_CSS}{extra_css}:root{{--accent:{accent};--accent2:{accent2};"
        f"--accent-rgb:{_rgb(accent)};--accent2-rgb:{_rgb(accent2)};"
        "--bg:#0b0f19;--surface:#151b2b;--surface-2:#1c2438;--border:#252f47;}</style>",
        unsafe_allow_html=True,
    )
    if not header:
        return
    pill_html = ''.join(f'<span class="pill">{html.escape(p)}</span>' for p in pills)
    st.markdown(
        '<div class="page-header">'
        f'<div class="ph-icon">{html.escape(icon)}</div>'
        f'<div><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p>'
        f'{f"<div class=pills>{pill_html}</div>" if pill_html else ""}</div></div>',
        unsafe_allow_html=True,
    )


def result_card(label, value, unit='', note=''):
    """Big highlighted result used by the converter / calculator pages."""
    unit_html = f'<span>{html.escape(unit)}</span>' if unit else ''
    note_html = f'<div class="result-note">{html.escape(note)}</div>' if note else ''
    st.markdown(
        f'<div class="result-card"><div class="result-label">{html.escape(label)}</div>'
        f'<div class="result-value">{html.escape(value)}{unit_html}</div>{note_html}</div>',
        unsafe_allow_html=True,
    )


def key_value_rows(rows):
    """Render [(key, value), ...] as clean label/value rows."""
    body = ''.join(
        f'<div class="kv"><div class="k">{html.escape(k)}</div><div class="v">{html.escape(v)}</div></div>'
        for k, v in rows
    )
    st.markdown(body, unsafe_allow_html=True)
