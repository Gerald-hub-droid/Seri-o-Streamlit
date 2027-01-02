"""Shared look and feel for Omnimax."""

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
    'settings': ('#38bdf8', '#a78bfa'),
}

PAGE_STORIES = {
    'home': (
        'TOOLS · KNOWLEDGE · PLAY',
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
    'settings': (
        'MAKE OMNIMAX YOURS',
        'Fine-tune the little details so every visit feels right for you.',
    ),
}

HEADER_ART = {
    'home': (
        '<div class="home-emblem"><span>✦</span>'
        '<i>TOOLS<br>KNOWLEDGE · PLAY</i></div>'
    ),
    'unit': (
        '<div class="measure-ruler"><span class="measure-mark">0</span>'
        '<span class="measure-mark">5</span><span class="measure-mark">10</span>'
        '<span class="measure-mark">15</span><span class="measure-mark">20</span>'
        '<b>cm</b></div>'
    ),
    'currency': (
        '<div class="coin-stack"><span class="coin coin-dollar">$</span>'
        '<span class="coin coin-euro">€</span><span class="coin coin-yen">¥</span></div>'
    ),
    'bmi': (
        '<div class="health-monitor"><div class="monitor-top"><span>WELLNESS</span>'
        '<b>IN RANGE</b></div><div class="monitor-wave">'
        '<svg viewBox="0 0 220 70" role="presentation">'
        '<polyline points="0,38 42,38 56,37 68,15 80,60 94,28 104,38 136,38 150,36 164,18 176,56 190,36 220,36"/>'
        '</svg></div><div class="monitor-bottom"><span>MOVE</span><span>REST</span>'
        '<span>RECHARGE</span></div></div>'
    ),
    'periodic_table': (
        '<div class="element-card"><span class="element-number">26</span>'
        '<b>Fe</b><span class="element-name">IRON</span>'
        '<span class="element-weight">55.845</span></div>'
    ),
    'flags': (
        '<div class="world-globe"><div class="globe-lines"></div>'
        '<span class="flag-chip flag-one">🇯🇵</span>'
        '<span class="flag-chip flag-two">🇧🇷</span>'
        '<span class="flag-chip flag-three">🇫🇷</span></div>'
    ),
    'chess': (
        '<div class="chess-board"><span>♜</span><span></span><span>♞</span><span></span>'
        '<span></span><span>♟</span><span></span><span>♟</span>'
        '<span>♙</span><span></span><span>♙</span><span></span>'
        '<span></span><span>♘</span><span></span><span>♖</span></div>'
    ),
    'pokemon': (
        '<div class="pokedex-device"><div class="dex-top"><span class="dex-lens"></span>'
        '<span class="dex-light"></span><span class="dex-light"></span>'
        '<span class="dex-label">FIELD SCANNER</span></div>'
        '<div class="dex-screen"><span class="scan-orb"></span><span class="scan-lines"></span>'
        '<span class="dex-readout"><b>SPECIES</b><strong>INDEX</strong>'
        '<small>DISCOVERY MODE</small></span></div>'
        '<div class="dex-controls"><span></span><i></i><i></i><i></i></div></div>'
    ),
    'profile': (
        '<div class="profile-card"><div class="profile-avatar"><span></span></div>'
        '<div class="profile-lines"><b>THE MAKER</b><i></i><i></i><i></i>'
        '<small>IDEAS INTO ACTION</small></div></div>'
    ),
    'settings': (
        '<div class="settings-dial"><span>⚙</span>'
        '<i class="settings-satellite"></i></div>'
    ),
    'sudoku': (
        '<div class="sudoku-board"><span>8</span><span></span><span>2</span><span></span>'
        '<span></span><span>5</span><span></span><span>4</span>'
        '<span>9</span><span></span><span>1</span><span></span>'
        '<span>6</span><span></span><span>3</span><span>7</span></div>'
    ),
}

REVERSED_HEADERS = {'currency', 'periodic_table', 'chess', 'profile'}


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

.measure-ruler {
    width: 190px;
    height: 94px;
    padding: 12px 10px 8px;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    position: relative;
    border: 1px solid rgba(207, 250, 254, 0.62);
    border-radius: 12px;
    background:
        repeating-linear-gradient(90deg, rgba(224, 242, 254, 0.82) 0 2px, transparent 2px 10px) 10px 11px / calc(100% - 20px) 16px no-repeat,
        linear-gradient(180deg, rgba(8, 47, 73, 0.82), rgba(8, 47, 73, 0.32));
    box-shadow: 0 12px 28px rgba(2, 6, 23, 0.24);
    transform: rotate(-7deg);
    animation: ruler-settle 4.8s ease-in-out infinite;
}

.measure-ruler::after {
    content: "";
    position: absolute;
    top: 9px;
    left: 10px;
    width: 2px;
    height: 18px;
    border-radius: 2px;
    background: #67e8f9;
    box-shadow: 0 0 9px #67e8f9;
    animation: ruler-scan 3.2s steps(8, end) infinite;
}

.measure-mark {
    padding-top: 23px;
    color: #cffafe;
    font-size: 0.65rem;
}

.measure-ruler b {
    position: absolute;
    right: 10px;
    bottom: 6px;
    color: #67e8f9;
    font-size: 0.72rem;
}

.coin-stack {
    position: relative;
    width: 176px;
    height: 142px;
}

.coin {
    position: absolute;
    width: 82px;
    height: 82px;
    display: grid;
    place-items: center;
    border: 7px double rgba(220, 252, 231, 0.86);
    border-radius: 50%;
    color: #f0fdf4;
    font-size: 2rem;
    font-weight: 800;
    box-shadow: 0 12px 24px rgba(2, 6, 23, 0.25);
    animation: coin-exchange 4.8s ease-in-out infinite;
}

.coin-dollar {
    left: 8px;
    top: 18px;
    background: linear-gradient(145deg, #16a34a, #14532d);
}

.coin-euro {
    right: 4px;
    top: 2px;
    background: linear-gradient(145deg, #0891b2, #164e63);
    animation-delay: -1.2s;
}

.coin-yen {
    right: 28px;
    bottom: 0;
    background: linear-gradient(145deg, #4ade80, #166534);
    animation-delay: -3.2s;
}

.health-monitor {
    width: 204px;
    padding: 12px;
    border: 1px solid rgba(254, 215, 170, 0.58);
    border-radius: 16px;
    background: rgba(67, 20, 7, 0.42);
    box-shadow: 0 12px 30px rgba(2, 6, 23, 0.25);
    transform: rotate(2deg);
}

.monitor-top,
.monitor-bottom {
    display: flex;
    justify-content: space-between;
    color: #fed7aa;
    font-size: 0.58rem;
    font-weight: 700;
    letter-spacing: 0.12em;
}

.monitor-top b {
    color: #86efac;
}

.monitor-wave svg {
    width: 100%;
    margin: 12px 0 7px;
    overflow: visible;
}

.monitor-wave polyline {
    fill: none;
    stroke: #fdba74;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-width: 3;
    stroke-dasharray: 420;
    animation: monitor-trace 3.8s linear infinite;
}

.monitor-bottom {
    color: rgba(254, 215, 170, 0.65);
    font-size: 0.48rem;
}

@keyframes monitor-trace {
    from { stroke-dashoffset: 420; }
    to { stroke-dashoffset: 0; }
}

.element-card {
    position: relative;
    overflow: visible;
    width: 138px;
    height: 146px;
    padding: 12px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    border: 1px solid rgba(221, 214, 254, 0.8);
    border-radius: 12px;
    background: linear-gradient(145deg, rgba(139, 92, 246, 0.58), rgba(30, 27, 75, 0.9));
    box-shadow: 0 14px 30px rgba(2, 6, 23, 0.28), 0 0 26px rgba(167, 139, 250, 0.22);
    color: #f5f3ff;
    animation: element-hover 4.5s ease-in-out infinite;
}

.element-card::after {
    content: "";
    position: absolute;
    z-index: 2;
    top: 50%;
    left: 50%;
    width: 8px;
    height: 8px;
    border: 1px solid #f5f3ff;
    border-radius: 50%;
    background: #67e8f9;
    box-shadow: 0 0 10px #67e8f9;
    animation: electron-orbit 3.4s linear infinite;
}

.element-number,
.element-weight {
    font-size: 0.65rem;
    color: #ddd6fe;
}

.element-card b {
    font-size: 3.5rem;
    line-height: 0.95;
}

.element-name {
    font-size: 0.68rem;
    font-weight: 800;
    letter-spacing: 0.16em;
}

.world-globe {
    position: relative;
    width: 142px;
    height: 142px;
    border: 2px solid rgba(255, 228, 230, 0.82);
    border-radius: 50%;
    background:
        linear-gradient(90deg, transparent 47%, rgba(255, 228, 230, 0.38) 48% 49%, transparent 50% 51%, rgba(255, 228, 230, 0.38) 52% 53%, transparent 54%),
        linear-gradient(0deg, transparent 47%, rgba(255, 228, 230, 0.38) 48% 49%, transparent 50% 51%, rgba(255, 228, 230, 0.38) 52% 53%, transparent 54%),
        radial-gradient(circle at 35% 30%, rgba(251, 113, 133, 0.56), rgba(159, 18, 57, 0.6));
    box-shadow: inset -12px -8px 25px rgba(76, 5, 25, 0.38), 0 12px 30px rgba(2, 6, 23, 0.24);
}

.globe-lines {
    position: absolute;
    inset: 12px 32px;
    border: 1px solid rgba(255, 228, 230, 0.6);
    border-right-width: 2px;
    border-left-width: 2px;
    border-radius: 50%;
    animation: globe-turn 8s ease-in-out infinite alternate;
}

.flag-chip {
    position: absolute;
    width: 38px;
    height: 30px;
    display: grid;
    place-items: center;
    border: 1px solid rgba(255, 255, 255, 0.62);
    border-radius: 8px;
    background: #fff;
    font-size: 1.2rem;
    box-shadow: 0 4px 12px rgba(2, 6, 23, 0.2);
    transform-origin: 50% 100%;
    animation: flag-wave 2.7s ease-in-out infinite;
}

.flag-one { top: -6px; left: -12px; animation-delay: -0.5s; }
.flag-two { right: -20px; top: 42px; animation-delay: -1.6s; }
.flag-three { bottom: -5px; left: 20px; animation-delay: -2.7s; }

.chess-board,
.sudoku-board {
    width: 144px;
    height: 144px;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    grid-template-rows: repeat(4, 1fr);
    border: 5px solid rgba(255, 237, 213, 0.88);
    border-radius: 8px;
    overflow: hidden;
    box-shadow: 0 12px 30px rgba(2, 6, 23, 0.3);
    transform: rotate(4deg);
}

.chess-board span,
.sudoku-board span {
    display: grid;
    place-items: center;
    color: #451a03;
    background: #ffedd5;
    font-size: 1.55rem;
    line-height: 1;
}

.chess-board span:nth-child(4n+2),
.chess-board span:nth-child(4n+4),
.chess-board span:nth-child(8n+1),
.chess-board span:nth-child(8n+3) {
    color: #fff7ed;
    background: #92400e;
}

.chess-board span:nth-child(6),
.chess-board span:nth-child(10),
.chess-board span:nth-child(15) {
    animation: square-glint 3.4s ease-in-out infinite;
}

.chess-board span:nth-child(10) { animation-delay: -1.1s; }
.chess-board span:nth-child(15) { animation-delay: -2.2s; }

.chess-board span:nth-child(14) {
    position: relative;
    z-index: 1;
    animation: knight-move 4.6s steps(1, end) infinite;
}

.pokedex-device {
    width: 194px;
    padding: 11px;
    border: 1px solid rgba(254, 202, 202, 0.7);
    border-radius: 18px;
    background: linear-gradient(145deg, #ef4444, #991b1b 72%);
    box-shadow: 0 14px 32px rgba(2, 6, 23, 0.32), inset 0 1px rgba(255, 255, 255, 0.3);
    transform: rotate(3deg);
    animation: scanner-float 4.2s ease-in-out infinite;
}

.dex-top,
.dex-controls {
    display: flex;
    align-items: center;
    gap: 5px;
}

.dex-lens {
    width: 19px;
    height: 19px;
    border: 3px solid #f8fafc;
    border-radius: 50%;
    background: #38bdf8;
    box-shadow: 0 0 10px rgba(125, 211, 252, 0.76);
    animation: lens-pulse 2.4s ease-in-out infinite;
}

.dex-light,
.dex-controls i {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: #fde68a;
}

.dex-light + .dex-light { background: #86efac; }

.dex-label {
    margin-left: auto;
    color: #fee2e2;
    font-size: 0.46rem;
    font-weight: 800;
    letter-spacing: 0.14em;
}

.dex-screen {
    position: relative;
    min-height: 104px;
    margin: 10px 2px 8px;
    padding: 10px;
    display: flex;
    align-items: center;
    gap: 9px;
    border: 5px solid #7f1d1d;
    border-radius: 10px;
    background: linear-gradient(135deg, #dbeafe, #cffafe);
    overflow: hidden;
}

.dex-screen::after {
    content: "";
    position: absolute;
    z-index: 2;
    left: 0;
    right: 0;
    top: 0;
    height: 2px;
    background: #22d3ee;
    box-shadow: 0 0 9px 2px rgba(6, 182, 212, .72);
    animation: scanner-pass 2.8s linear infinite;
}

.scan-orb {
    width: 48px;
    height: 48px;
    flex: 0 0 auto;
    border: 3px solid #0e7490;
    border-radius: 50%;
    background: radial-gradient(circle, #f0fdfa 0 9px, #06b6d4 10px 13px, #a5f3fc 14px);
    box-shadow: 0 0 18px rgba(8, 145, 178, 0.3);
}

.scan-lines {
    position: absolute;
    top: 50%;
    left: 15px;
    width: 46px;
    height: 46px;
    border-radius: 50%;
    background: repeating-linear-gradient(0deg, transparent 0 5px, rgba(8, 145, 178, 0.22) 6px);
    transform: translateY(-50%);
    animation: scanner-sweep 2.8s ease-in-out infinite;
}

.dex-readout {
    display: flex;
    flex-direction: column;
    color: #164e63;
    line-height: 1.2;
}

.dex-readout b,
.dex-readout small {
    font-size: 0.45rem;
    letter-spacing: 0.14em;
}

.dex-readout strong {
    font-size: 0.8rem;
    letter-spacing: 0.1em;
}

.dex-readout small { margin-top: 5px; }
.dex-controls { padding: 0 4px 2px; }
.dex-controls span { width: 21px; height: 21px; border-radius: 50%; background: #1e293b; }
.dex-controls i { margin-left: auto; width: 11px; height: 11px; }

.profile-card {
    position: relative;
    overflow: hidden;
    width: 186px;
    min-height: 116px;
    padding: 13px;
    display: flex;
    align-items: center;
    gap: 11px;
    border: 1px solid rgba(209, 250, 229, 0.68);
    border-radius: 14px;
    background: linear-gradient(140deg, rgba(6, 78, 59, 0.86), rgba(15, 23, 42, 0.82));
    box-shadow: 0 13px 30px rgba(2, 6, 23, 0.28);
    transform: rotate(-4deg);
    animation: profile-float 4.8s ease-in-out infinite;
}

.profile-avatar {
    width: 54px;
    height: 66px;
    flex: 0 0 auto;
    position: relative;
    overflow: hidden;
    border-radius: 28px 28px 12px 12px;
    background: linear-gradient(160deg, #34d399, #047857);
}

.profile-avatar::before {
    content: "";
    position: absolute;
    top: 10px;
    left: 18px;
    width: 19px;
    height: 19px;
    border-radius: 50%;
    background: #d1fae5;
}

.profile-avatar::after {
    content: "";
    position: absolute;
    left: 8px;
    bottom: -13px;
    width: 40px;
    height: 42px;
    border-radius: 50% 50% 0 0;
    background: #d1fae5;
}

.profile-lines {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 7px;
}

.profile-lines b,
.profile-lines small {
    color: #d1fae5;
    font-size: 0.5rem;
    letter-spacing: 0.12em;
}

.profile-lines i {
    width: 100%;
    height: 4px;
    border-radius: 4px;
    background: rgba(167, 243, 208, 0.38);
    animation: profile-write 3.8s steps(12, end) infinite;
}

.profile-lines i:nth-of-type(2) { animation-delay: .45s; }
.profile-lines i:nth-of-type(3) { animation-delay: .9s; }
.profile-lines i:last-of-type { width: 65%; animation-delay: 1.35s; }
.profile-lines small { font-size: 0.4rem; color: #6ee7b7; }

.sudoku-board {
    border-color: #e0e7ff;
    transform: rotate(-3deg);
    animation: sudoku-float 4.2s ease-in-out infinite;
}

.sudoku-board span {
    color: #ede9fe;
    background: #37306b;
    font-size: 1.1rem;
    opacity: .45;
}

.sudoku-board span:nth-child(2),
.sudoku-board span:nth-child(4),
.sudoku-board span:nth-child(5),
.sudoku-board span:nth-child(7),
.sudoku-board span:nth-child(10),
.sudoku-board span:nth-child(12),
.sudoku-board span:nth-child(13),
.sudoku-board span:nth-child(15) {
    color: #c4b5fd;
    background: #242044;
    opacity: .35;
    animation: sudoku-reveal 3.6s steps(1, end) infinite;
}

.sudoku-board span:nth-child(2) { animation-delay: 0s; }
.sudoku-board span:nth-child(4) { animation-delay: .2s; }
.sudoku-board span:nth-child(5) { animation-delay: .4s; }
.sudoku-board span:nth-child(7) { animation-delay: .6s; }
.sudoku-board span:nth-child(10) { animation-delay: .8s; }
.sudoku-board span:nth-child(12) { animation-delay: 1s; }
.sudoku-board span:nth-child(13) { animation-delay: 1.2s; }
.sudoku-board span:nth-child(15) { animation-delay: 1.4s; }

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

.hero-band {
    display: flex;
    position: relative;
    isolation: isolate;
    width: 100vw;
    min-height: 258px;
    margin: -24px 0 var(--space-lg) calc(50% - 50vw);
    padding: 0;
    overflow: hidden;
    background: #252932;
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 20px), 0 100%);
    box-shadow: 0 18px 38px rgba(15, 23, 42, 0.14);
}

.hero-light {
    flex: 0 0 46%;
    min-width: 0;
    min-height: 258px;
    padding: 24px 34px;
    display: flex;
    align-items: center;
    justify-content: center;
    background:
        radial-gradient(circle at 50% 38%, rgba(var(--accent-rgb), 0.12), transparent 47%),
        #f8fafc;
}

.hero-dark {
    flex: 1;
    min-width: 0;
    min-height: 258px;
    padding: 30px clamp(28px, 5vw, 76px) 44px clamp(50px, 7vw, 104px);
    display: flex;
    align-items: center;
    background:
        radial-gradient(circle at 88% 16%, rgba(var(--accent2-rgb), 0.18), transparent 34%),
        #252932;
}

.hero-reversed .hero-light {
    order: 2;
}

.hero-reversed .hero-dark {
    order: 1;
    padding-right: clamp(50px, 7vw, 104px);
    padding-left: clamp(28px, 5vw, 76px);
}

.hero-brand {
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
    text-align: center;
}

.hero-art {
    width: 100%;
    min-height: 154px;
    display: flex;
    align-items: center;
    justify-content: center;
    grid-column: auto;
    grid-row: auto;
    transform: none;
}

.home-emblem {
    position: relative;
    width: 142px;
    height: 142px;
    display: grid;
    place-items: center;
    border: 1px solid rgba(var(--accent-rgb), 0.36);
    border-radius: 50%;
    background: radial-gradient(circle, rgba(var(--accent2-rgb), 0.2), rgba(var(--accent-rgb), 0.06) 62%, transparent 64%);
    box-shadow: 0 0 0 12px rgba(var(--accent-rgb), 0.045), 0 0 36px rgba(var(--accent-rgb), 0.16);
}

.home-emblem::before,
.home-emblem::after {
    content: "";
    position: absolute;
    border: 1px solid rgba(var(--accent-rgb), 0.2);
    border-radius: 50%;
}

.home-emblem::before {
    inset: 10px;
    animation: home-orbit 28s linear infinite;
}

.home-emblem::after {
    inset: -11px;
    border-style: dashed;
    animation: home-orbit 42s linear infinite reverse;
}

.home-emblem span {
    margin-top: -14px;
    color: var(--accent);
    font-size: 76px;
    line-height: 1;
    text-shadow: 0 0 24px rgba(var(--accent-rgb), 0.5);
    animation: star-twinkle 3.6s ease-in-out infinite;
}

.home-emblem i {
    position: absolute;
    bottom: 22px;
    color: #475569;
    font-size: 0.44rem;
    font-style: normal;
    font-weight: 800;
    letter-spacing: 0.13em;
    line-height: 1.5;
    text-align: center;
}

.hero-brand-copy {
    margin-top: 2px;
}

.hero-brand .hb-kicker {
    margin: 0;
    color: var(--accent);
    font-size: 0.86rem;
    font-weight: 850;
    letter-spacing: 0.12em;
}

.hero-brand-note {
    margin-top: 5px;
    color: #64748b;
    font-size: 0.58rem;
    font-weight: 750;
    letter-spacing: 0.2em;
}

.hero-copy {
    width: 100%;
    max-width: 660px;
}

.hero-heading {
    display: flex;
    align-items: center;
    gap: 12px;
}

.hero-page-icon {
    flex: 0 0 auto;
    width: 42px;
    height: 42px;
    display: grid;
    place-items: center;
    border: 1px solid rgba(var(--accent-rgb), 0.55);
    border-radius: 13px;
    background: rgba(var(--accent-rgb), 0.14);
    font-size: 22px;
}

.hero-heading h1 {
    margin: 0;
    color: #f8fafc;
    font-size: clamp(1.7rem, 3.2vw, 2.5rem);
    font-weight: 800;
    letter-spacing: -0.04em;
    line-height: 1.12;
}

.hero-copy .hb-subtitle {
    margin: 10px 0 0;
    color: #e2e8f0;
    font-size: 0.98rem;
    line-height: 1.5;
}

.hero-copy .hb-story {
    max-width: 610px;
    margin-top: 12px;
    padding-left: 12px;
    border-left: 2px solid var(--accent);
    color: #cbd5e1;
    font-size: 0.85rem;
    line-height: 1.55;
}

.hero-copy .pills {
    margin-top: 11px;
}

.hero-copy .pill {
    color: #f1f5f9;
    background: rgba(248, 250, 252, 0.07);
    border-color: rgba(248, 250, 252, 0.2);
}

.hero-pokemon .hero-light {
    background:
        radial-gradient(circle at 50% 36%, rgba(239, 68, 68, 0.15), transparent 50%),
        #fffafa;
}

.hero-chess .hero-light {
    background:
        linear-gradient(45deg, rgba(245, 158, 11, 0.09) 25%, transparent 25% 75%, rgba(245, 158, 11, 0.09) 75%) 0 0 / 34px 34px,
        #fffaf2;
}

.hero-periodic_table .hero-light {
    background:
        linear-gradient(rgba(139, 92, 246, 0.05) 1px, transparent 1px) 0 0 / 28px 28px,
        linear-gradient(90deg, rgba(139, 92, 246, 0.05) 1px, transparent 1px) 0 0 / 28px 28px,
        #fbfaff;
}

.hero-sudoku .hero-light {
    background:
        linear-gradient(rgba(99, 102, 241, 0.06) 1px, transparent 1px) 0 0 / 28px 28px,
        linear-gradient(90deg, rgba(99, 102, 241, 0.06) 1px, transparent 1px) 0 0 / 28px 28px,
        #fafaff;
}

/* Omnimax page headers each get their own visual language and silhouette. */

.hero-home {
    min-height: 286px;
    border-bottom: 3px solid #22d3ee;
    background: #0b1222;
    clip-path: polygon(0 0, 100% 0, 100% calc(100% - 24px), 0 100%);
}
.hero-home .hero-light {
    background:
        radial-gradient(circle at 50% 45%, rgba(34,211,238,.2), transparent 48%),
        linear-gradient(145deg, #0e2944, #11203c);
}
.hero-home .hero-dark {
    background:
        radial-gradient(ellipse at 90% 10%, rgba(167,139,250,.2), transparent 40%),
        linear-gradient(115deg, #111c33, #10172a);
}
.hero-home .hero-brand .hb-kicker { color: #67e8f9; }
.hero-home .hero-brand-note { color: #c4b5fd; }
.hero-home .home-emblem { border-radius: 34px; transform: rotate(-5deg); }
.hero-home .home-emblem::before { border-radius: 27px; }
.hero-home .home-emblem::after { border-radius: 20px; }
.hero-home .hero-page-icon { border-radius: 50%; }

.hero-unit {
    min-height: 250px;
    background: #082f49;
    clip-path: polygon(0 0, 100% 0, 100% 100%, 4% 100%);
}
.hero-unit .hero-light {
    background:
        linear-gradient(rgba(34,211,238,.1) 1px, transparent 1px) 0 0 / 22px 22px,
        linear-gradient(90deg, rgba(34,211,238,.1) 1px, transparent 1px) 0 0 / 22px 22px,
        linear-gradient(135deg, #083344, #0e3a55);
}
.hero-unit .hero-dark { background: linear-gradient(115deg, #082f49, #10243d); }
.hero-unit .hero-heading h1 { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.hero-unit .hero-page-icon { border-radius: 5px; }

.hero-currency {
    min-height: 268px;
    border-bottom: 4px solid #22c55e;
    background: #062c2b;
    clip-path: none;
}
.hero-currency .hero-light {
    background:
        radial-gradient(circle at 48% 48%, rgba(74,222,128,.2), transparent 56%),
        linear-gradient(145deg, #064e3b, #0b3b3b);
}
.hero-currency .hero-dark {
    background:
        radial-gradient(ellipse at 95% 10%, rgba(34,211,238,.16), transparent 42%),
        linear-gradient(115deg, #062c2b, #102a35);
}
.hero-currency .hero-page-icon { border-radius: 50%; border-style: double; }
.hero-currency .hero-copy .hb-story { border-left-style: dashed; }

.hero-bmi {
    min-height: 254px;
    border-radius: 0 0 30px 0;
    background: #431d15;
    clip-path: none;
}
.hero-bmi .hero-light {
    background:
        radial-gradient(ellipse at 50% 60%, rgba(251,146,60,.21), transparent 60%),
        linear-gradient(145deg, #431d15, #51251b);
}
.hero-bmi .hero-dark {
    background:
        radial-gradient(ellipse at 90% 50%, rgba(239,68,68,.17), transparent 46%),
        linear-gradient(110deg, #351c20, #1f1b2b);
}
.hero-bmi .hero-heading h1 { letter-spacing: -.02em; }
.hero-bmi .hero-page-icon { border-radius: 50% 50% 8px 50%; }

.hero-periodic_table {
    min-height: 278px;
    border-top: 3px solid #a78bfa;
    background: #161329;
    clip-path: polygon(0 0, 100% 0, 100% 100%, 0 calc(100% - 12px));
}
.hero-periodic_table .hero-light {
    background:
        linear-gradient(rgba(167,139,250,.09) 1px, transparent 1px) 0 0 / 24px 24px,
        linear-gradient(90deg, rgba(167,139,250,.09) 1px, transparent 1px) 0 0 / 24px 24px,
        radial-gradient(circle at 54% 48%, rgba(124,58,237,.24), transparent 58%),
        #17152e;
}
.hero-periodic_table .hero-dark { background: linear-gradient(120deg, #151329, #10172a); }
.hero-periodic_table .element-card { transform: rotate(4deg); }
.hero-periodic_table .hero-page-icon { border-radius: 6px; }

.hero-flags {
    min-height: 264px;
    border-bottom: 3px solid #38bdf8;
    background: #0b2532;
    clip-path: ellipse(105% 100% at 50% 0%);
}
.hero-flags .hero-light {
    background:
        radial-gradient(circle at 50% 44%, rgba(56,189,248,.2), transparent 54%),
        linear-gradient(135deg, #0b3442, #12334a);
}
.hero-flags .hero-dark {
    background:
        radial-gradient(ellipse at 86% 20%, rgba(45,212,191,.16), transparent 44%),
        linear-gradient(115deg, #0b2532, #102238);
}
.hero-flags .hero-page-icon { border-radius: 50% 50% 50% 8px; }

.hero-chess {
    min-height: 280px;
    border-top: 4px solid #d6a86a;
    background: #221a17;
    clip-path: polygon(0 0, 100% 0, 100% 100%, 0 94%);
}
.hero-chess .hero-light {
    background:
        linear-gradient(45deg, rgba(214,168,106,.14) 25%, transparent 25% 75%, rgba(214,168,106,.14) 75%) 0 0 / 40px 40px,
        linear-gradient(45deg, transparent 25%, rgba(64,42,31,.28) 25% 75%, transparent 75%) 20px 20px / 40px 40px,
        #33251d;
}
.hero-chess .hero-dark {
    background:
        radial-gradient(ellipse at 90% 50%, rgba(245,158,11,.12), transparent 46%),
        linear-gradient(115deg, #251b18, #151722);
}
.hero-chess .hero-heading h1 { font-family: Georgia, "Times New Roman", serif; }
.hero-chess .hero-page-icon { border-radius: 4px; background: rgba(214,168,106,.16); }

.hero-pokemon {
    min-height: 270px;
    border: 2px solid #991b1b;
    border-bottom-width: 8px;
    border-radius: 22px 22px 34px 22px;
    background: #b91c1c;
    clip-path: none;
}
.hero-pokemon .hero-light {
    background:
        radial-gradient(circle at 50% 40%, rgba(255,255,255,.12), transparent 55%),
        linear-gradient(145deg, #ef4444, #b91c1c);
}
.hero-pokemon .hero-dark {
    background:
        radial-gradient(ellipse at 88% 16%, rgba(248,113,113,.2), transparent 38%),
        linear-gradient(115deg, #991b1b, #3b1728);
}
.hero-pokemon .hero-brand .hb-kicker,
.hero-pokemon .hero-brand-note { color: #fff1f2; }
.hero-pokemon .hero-heading h1 { font-family: ui-rounded, "Trebuchet MS", sans-serif; }
.hero-pokemon .hero-page-icon { border: 3px solid #fecaca; border-radius: 50%; background: #dc2626; }

.hero-sudoku {
    min-height: 260px;
    border-right: 5px solid #a78bfa;
    border-radius: 0 0 26px 0;
    background: #17152e;
    clip-path: none;
}
.hero-sudoku .hero-light {
    background:
        linear-gradient(rgba(167,139,250,.1) 1px, transparent 1px) 0 0 / 30px 30px,
        linear-gradient(90deg, rgba(167,139,250,.1) 1px, transparent 1px) 0 0 / 30px 30px,
        linear-gradient(rgba(167,139,250,.1) 2px, transparent 2px) 0 0 / 90px 90px,
        linear-gradient(90deg, rgba(167,139,250,.1) 2px, transparent 2px) 0 0 / 90px 90px,
        #211d3d;
}
.hero-sudoku .hero-dark { background: linear-gradient(115deg, #17152e, #111827); }
.hero-sudoku .hero-heading h1 { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.hero-sudoku .hero-page-icon { border-radius: 5px; }

.hero-profile {
    min-height: 266px;
    border-bottom: 3px solid #34d399;
    background: #082b2b;
    clip-path: ellipse(110% 100% at 50% 0%);
}
.hero-profile .hero-light {
    background:
        radial-gradient(circle at 50% 45%, rgba(52,211,153,.17), transparent 54%),
        linear-gradient(145deg, #064e3b, #0b3439);
}
.hero-profile .hero-dark {
    background:
        radial-gradient(ellipse at 92% 12%, rgba(59,130,246,.16), transparent 43%),
        linear-gradient(115deg, #082b2b, #111d33);
}
.hero-profile .hero-page-icon { border-radius: 14px 14px 14px 4px; }

.hero-settings {
    min-height: 266px;
    border-bottom: 3px solid #38bdf8;
    border-radius: 0 0 24px 0;
    background: #101b32;
    clip-path: none;
}
.hero-settings .hero-light {
    background:
        radial-gradient(circle at 50% 45%, rgba(56,189,248,.17), transparent 54%),
        linear-gradient(145deg, #102944, #17213b);
}
.hero-settings .hero-dark {
    background:
        radial-gradient(ellipse at 92% 12%, rgba(167,139,250,.16), transparent 43%),
        linear-gradient(115deg, #101b32, #17152e);
}
.hero-settings .hero-brand .hb-kicker { color: #bae6fd; }
.hero-settings .hero-brand-note { color: #c4b5fd; }
.hero-settings .hero-page-icon {
    border: 1px solid rgba(125,211,252,.45);
    border-radius: 12px;
    background: rgba(56,189,248,.12);
}

.settings-dial {
    position: relative;
    width: 138px;
    height: 138px;
    display: grid;
    place-items: center;
    border: 1px solid rgba(125,211,252,.32);
    border-radius: 50%;
    background: radial-gradient(circle, rgba(56,189,248,.16), rgba(167,139,250,.05) 62%, transparent 64%);
    box-shadow: 0 0 0 10px rgba(56,189,248,.04), 0 0 32px rgba(56,189,248,.14);
}
.settings-dial::before,
.settings-dial::after {
    content: "";
    position: absolute;
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 50%;
}
.settings-dial::before { inset: 10px; }
.settings-dial::after { inset: -8px; border-style: dashed; }
.settings-dial span {
    color: #7dd3fc;
    font-size: 76px;
    line-height: 1;
    text-shadow: 0 0 24px rgba(56,189,248,.5);
    animation: settings-turn 24s linear infinite;
}
.settings-satellite {
    position: absolute;
    z-index: 1;
    top: 13px;
    right: 18px;
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #c4b5fd;
    box-shadow: 0 0 12px rgba(196,181,253,.8);
    animation: settings-orbit 5s ease-in-out infinite;
}

@keyframes home-orbit {
    to { transform: rotate(360deg); }
}

@keyframes settings-turn {
    to { transform: rotate(360deg); }
}

@keyframes settings-orbit {
    0%, 100% { transform: translate(0, 0); }
    50% { transform: translate(-14px, 13px); }
}

@keyframes star-twinkle {
    0%, 100% { transform: scale(.92); filter: brightness(.88); }
    45% { transform: scale(1.08); filter: brightness(1.4); }
    60% { transform: scale(1); filter: brightness(1.1); }
}

@keyframes ruler-settle {
    0%, 100% { transform: rotate(-7deg) translateY(0); }
    50% { transform: rotate(-7deg) translateY(-3px); }
}

@keyframes ruler-scan {
    0%, 8% { left: 10px; opacity: 0; }
    12%, 88% { opacity: 1; }
    92%, 100% { left: calc(100% - 12px); opacity: 0; }
}

@keyframes coin-exchange {
    0%, 14% { transform: translate(0, 0) scale(1); }
    32% { transform: translate(18px, -7px) scale(.92); }
    50% { transform: translate(44px, 20px) scale(.84); }
    68% { transform: translate(24px, 37px) scale(.9); }
    86%, 100% { transform: translate(0, 0) scale(1); }
}

@keyframes element-hover {
    0%, 100% { transform: translateY(0); box-shadow: 0 14px 30px rgba(2, 6, 23, 0.28), 0 0 26px rgba(167, 139, 250, 0.22); }
    50% { transform: translateY(-6px); box-shadow: 0 18px 34px rgba(2, 6, 23, 0.3), 0 0 34px rgba(167, 139, 250, 0.38); }
}

@keyframes globe-turn {
    from { transform: rotateY(-24deg); }
    to { transform: rotateY(24deg); }
}

@keyframes electron-orbit {
    0% { transform: translate(-50%, -50%); }
    25% { transform: translate(18px, -29px); }
    50% { transform: translate(43px, -50%); }
    75% { transform: translate(18px, 29px); }
    100% { transform: translate(-50%, -50%); }
}

@keyframes flag-wave {
    0%, 100% { transform: skewX(0); }
    25% { transform: skewX(-8deg) scaleX(.94); }
    50% { transform: skewX(5deg) scaleX(1.03); }
    75% { transform: skewX(-3deg) scaleX(.98); }
}

@keyframes square-glint {
    0%, 100% { filter: brightness(1); }
    50% { filter: brightness(1.55); }
}

@keyframes knight-move {
    0%, 22%, 76%, 100% { transform: translate(0, 0); }
    28%, 70% { transform: translate(-36px, -36px); }
}

@keyframes scanner-float {
    0%, 100% { transform: rotate(3deg) translateY(0); }
    50% { transform: rotate(1deg) translateY(-5px); }
}

@keyframes lens-pulse {
    0%, 100% { box-shadow: 0 0 8px rgba(125, 211, 252, 0.55); }
    50% { box-shadow: 0 0 19px rgba(125, 211, 252, 0.95); }
}

@keyframes scanner-sweep {
    0%, 100% { opacity: 0.25; transform: translateY(-50%) scaleY(0.72); }
    50% { opacity: 0.85; transform: translateY(-50%) scaleY(1.04); }
}

@keyframes scanner-pass {
    0%, 8% { transform: translateY(0); opacity: 0; }
    12%, 85% { opacity: .9; }
    92%, 100% { transform: translateY(84px); opacity: 0; }
}

@keyframes profile-float {
    0%, 100% { transform: rotate(-4deg) translateY(0); }
    50% { transform: rotate(-2deg) translateY(-5px); }
}

@keyframes sudoku-float {
    0%, 100% { transform: rotate(-3deg) translateY(0); }
    50% { transform: rotate(-1deg) translateY(-5px); }
}

@keyframes profile-write {
    0%, 4% { clip-path: inset(0 100% 0 0); }
    22%, 80% { clip-path: inset(0 0 0 0); }
    96%, 100% { clip-path: inset(0 100% 0 0); }
}

@keyframes sudoku-reveal {
    0%, 8% { opacity: .35; }
    9%, 86% { opacity: 1; }
    96%, 100% { opacity: .35; }
}

@media (max-width: 760px) {
    .hero-band {
        display: flex;
        flex-direction: column;
        min-height: 0;
        margin-top: -18px;
        clip-path: none;
    }

    .hero-light {
        flex: none;
        min-height: 126px;
        padding: 10px 24px;
        order: 0 !important;
    }

    .hero-dark {
        flex: none;
        min-height: 0;
        padding: 24px 24px 32px;
        order: 1 !important;
    }

    .hero-reversed .hero-dark {
        padding: 24px 24px 32px;
    }

    .hero-brand {
        flex-direction: row;
        justify-content: center;
        gap: 14px;
        text-align: left;
    }

    .hero-art {
        width: 135px;
        min-height: 100px;
        flex: 0 0 135px;
        transform: scale(0.66);
        transform-origin: center;
    }

    .hero-heading h1 {
        font-size: clamp(1.55rem, 7vw, 2rem);
    }

    .hero-copy .hb-story {
        font-size: 0.82rem;
    }
}

@media (prefers-reduced-motion: reduce) {
    .hero-band:not(.hero-motion-always) *,
    .hero-band:not(.hero-motion-always) *::before,
    .hero-band:not(.hero-motion-always) *::after {
        animation: none !important;
        transition: none !important;
    }
}

.hero-motion-off *,
.hero-motion-off *::before,
.hero-motion-off *::after {
    animation: none !important;
    transition: none !important;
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

    if not header:
        return

    pill_html = ''.join(
        f'<span class="pill">{html.escape(p)}</span>'
        for p in pills
    )
    kicker, story = PAGE_STORIES.get(
        theme,
        ('OMNIMAX', subtitle),
    )
    reverse_class = (
        ' hero-reversed'
        if theme in REVERSED_HEADERS
        else ''
    )
    motion_preference = st.session_state.get(
        'header_motion_preference',
        'System',
    )
    motion_class = {
        'Always on': ' hero-motion-always',
        'Off': ' hero-motion-off',
    }.get(motion_preference, '')
    st.markdown(
        f'<div class="hero-band hero-{html.escape(theme)}'
        f'{reverse_class}{motion_class}">'
        '<div class="hero-light"><div class="hero-brand">'
        f'<div class="hero-art" aria-hidden="true">{HEADER_ART.get(theme, "")}</div>'
        f'<div class="hero-brand-copy"><div class="hb-kicker">{html.escape(kicker)}</div>'
        '<div class="hero-brand-note">OMNIMAX</div></div>'
        '</div></div>'
        '<div class="hero-dark"><div class="hero-copy">'
        f'<div class="hero-heading"><span class="hero-page-icon">{html.escape(icon)}</span>'
        f'<h1>{html.escape(title)}</h1></div>'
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
