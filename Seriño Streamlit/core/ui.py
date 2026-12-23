"""Shared look and feel for The Engineer's Hub.

Every page calls `setup_page(theme, title, subtitle, icon)` first. The theme key picks the
page's accent colors, so each section of the app has its own identity while sharing one
consistent design system.
"""

import html
import time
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
a { color: var(--accent); }
div[data-baseweb="input"], div[data-baseweb="select"] > div, div[data-baseweb="textarea"] { border-radius: 10px; }

/* ---- profile timeline ---- */
.timeline { position: relative; margin: 12px 0 0 8px; padding-left: 26px; border-left: 2px solid rgba(var(--accent-rgb), 0.45); }
.tl-item { position: relative; margin-bottom: var(--space-lg); }
.tl-item::before {
    content: ''; position: absolute; left: -35px; top: 6px; width: 14px; height: 14px; border-radius: 50%;
    background: var(--accent); box-shadow: 0 0 0 4px rgba(var(--accent-rgb), 0.25);
}
.tl-years { font-size: 0.78rem; font-weight: 700; letter-spacing: 0.06em; color: var(--accent); text-transform: uppercase; }
.tl-title { font-size: 1.08rem; font-weight: 700; color: #fff; margin: 2px 0; }
.tl-school { color: #cbd5e1; font-size: 0.95rem; }
.tl-detail { color: #94a3b8; font-size: 0.9rem; margin-top: 2px; }
.avatar {
    width: 140px; height: 140px; border-radius: 50%; margin: 0 auto 14px; display: flex; align-items: center; justify-content: center;
    font-size: 3rem; font-weight: 800; color: #fff; background: linear-gradient(135deg, var(--accent), var(--accent2));
    box-shadow: 0 10px 30px rgba(var(--accent-rgb), 0.35);
}
.kv { display: flex; justify-content: space-between; gap: var(--space-md); padding: 11px 0; border-bottom: 1px solid #1f2d4d; }
.kv:last-child { border-bottom: none; }
.kv .k { color: #94a3b8; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.05em; }
.kv .v { color: #e2e8f0; font-weight: 600; text-align: right; }

/* ---- pokemon / generic badges and bars ---- */
.type-badge { display: inline-block; padding: 4px 14px; margin-right: 6px; border-radius: 999px; font-size: 0.8rem; font-weight: 700; color: #fff; }
.stat-row { display: flex; align-items: center; gap: 12px; margin: var(--space-sm) 0; }
.stat-name { width: 130px; color: #94a3b8; font-size: 0.88rem; }
.stat-val { width: 40px; text-align: right; font-weight: 700; color: #fff; }
.stat-track { flex: 1; height: 10px; border-radius: 6px; background: #1b2744; overflow: hidden; }
.stat-fill { height: 100%; border-radius: 6px; }
.scale-bar { position: relative; display: flex; height: 16px; border-radius: 8px; overflow: hidden; margin: 26px 0 8px; }
.scale-bar div { height: 100%; }
.scale-marker { position: absolute; top: -9px; width: 4px; height: 34px; background: #fff; border-radius: 2px; box-shadow: 0 0 8px rgba(255,255,255,.8); }
.scale-labels { display: flex; justify-content: space-between; color: #94a3b8; font-size: 0.75rem; }
"""


def now_manila():
    return datetime.now(ZoneInfo('Asia/Manila'))


def greeting():
    hour = now_manila().hour
    return 'Good morning' if hour < 12 else 'Good afternoon' if hour < 18 else 'Good evening'


def setup_page(theme, title, subtitle='', icon='', pills=(), header=True):
    """Inject the shared CSS with this page's accent colors and (optionally) render the page header."""
    accent, accent2 = THEMES.get(theme, THEMES['home'])
    st.html(
        f"<style>{_BASE_CSS}:root{{--accent:{accent};--accent2:{accent2};"
        f"--accent-rgb:{_rgb(accent)};--accent2-rgb:{_rgb(accent2)};}}</style>"
    )
    if not header:
        return
    pill_html = ''.join(f'<span class="pill">{html.escape(p)}</span>' for p in pills)
    st.markdown(
        '<div class="hero-band"><div class="hb-inner">'
        f'<div class="hb-icon">{html.escape(icon)}</div>'
        f'<div><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p>'
        f'{f"<div class=pills>{pill_html}</div>" if pill_html else ""}</div></div></div>',
        unsafe_allow_html=True,
    )


def show_loading_screen(
    message='Loading workspace...',
    subtext='Syncing modules & session state',
    duration=1.35,
    steps=('Initializing interface...', 'Loading workspace modules...', 'Almost ready...'),
):
    """Render a full-screen loading overlay with multi-step progress before continuing."""
    placeholder = st.empty()
    step_list = list(steps) if steps else [message]
    per_step = max(duration / len(step_list), 0.15)

    for idx, label in enumerate(step_list, start=1):
        pct = int((idx / len(step_list)) * 100)
        placeholder.markdown(
            f"""
            <div style="
                position:fixed;inset:0;z-index:99999;
                display:flex;flex-direction:column;align-items:center;justify-content:center;
                background:rgba(2,6,23,0.94);backdrop-filter:blur(8px);
                color:#f8fafc;font-family:'Inter',system-ui,sans-serif;gap:14px;
            ">
                <div style="
                    width:48px;height:48px;border-radius:50%;
                    border:4px solid rgba(148,163,184,0.25);
                    border-top-color:var(--accent, #3b82f6);
                    animation:hubSpin 0.85s linear infinite;
                "></div>
                <div style="font-size:1.15rem;font-weight:700;letter-spacing:0.02em;">{html.escape(label)}</div>
                <div style="font-size:0.9rem;color:#94a3b8;">{html.escape(subtext)}</div>
                <div style="width:260px;height:7px;border-radius:999px;background:#1e293b;overflow:hidden;margin-top:4px;">
                    <div style="width:{pct}%;height:100%;background:linear-gradient(90deg,var(--accent,#3b82f6),var(--accent2,#06b6d4));transition:width 0.25s ease;"></div>
                </div>
            </div>
            <style>@keyframes hubSpin {{ to {{ transform: rotate(360deg); }} }}</style>
            """,
            unsafe_allow_html=True,
        )
        time.sleep(per_step)

    return placeholder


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
