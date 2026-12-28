
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "sudoku",
    "Sudoku Corner",
    "Train your concentration, reasoning, and problem-solving skills.",
    "🔢",
)


def render_sudoku_overview():
    solution = [
        [(row * 3 + row // 3 + column) % 9 + 1 for column in range(9)]
        for row in range(9)
    ]
    cells = []
    for row in range(9):
        for column in range(9):
            is_focus = row == 4 and column == 4
            show_value = (row * 7 + column * 5) % 4 != 0 and not is_focus
            value = str(solution[row][column]) if show_value else ""
            classes = "sudoku-mini-cell"
            if is_focus:
                classes += " focus"
            cells.append(f'<span class="{classes}">{value}</span>')

    st.html(f"""
    <style>
        .sudoku-overview {{
            display:grid; grid-template-columns:minmax(0,1.15fr) minmax(180px,.85fr);
            align-items:center; gap:clamp(20px,5vw,64px); position:relative; overflow:hidden;
            padding:clamp(22px,4vw,38px); margin:0 0 18px;
            border:1px solid rgba(241,207,105,.25); border-radius:20px;
            background:radial-gradient(ellipse at 82% 50%,rgba(241,207,105,.1),transparent 43%),
                linear-gradient(135deg,#111c33,#101a30 62%,#20202f);
            box-shadow:0 16px 36px rgba(2,6,23,.24);
        }}
        .sudoku-overview-copy {{ position:relative; z-index:1; }}
        .sudoku-overview-kicker {{ color:#f1cf69; font-size:.68rem; font-weight:800;
            letter-spacing:.15em; text-transform:uppercase; }}
        .sudoku-overview h2 {{ margin:9px 0; color:#f8fafc; font-size:clamp(1.5rem,3.5vw,2.25rem);
            font-weight:850; line-height:1.1; letter-spacing:-.035em; }}
        .sudoku-overview h2 span {{ color:#f1cf69; }}
        .sudoku-overview-copy p {{ max-width:510px; margin:0; color:#b9c6dc;
            font-size:.9rem; line-height:1.65; }}
        .sudoku-overview-stats {{ display:flex; flex-wrap:wrap; gap:8px; margin-top:18px; }}
        .sudoku-overview-stat {{ padding:7px 10px; border:1px solid #33415f; border-radius:9px;
            color:#dbeafe; background:rgba(8,15,30,.55); font-size:.75rem; white-space:nowrap; }}
        .sudoku-overview-stat strong {{ color:#f1cf69; }}
        .sudoku-mini-frame {{ justify-self:center; width:min(100%,190px); padding:8px;
            border:1px solid rgba(255,255,255,.24); border-radius:13px;
            background:linear-gradient(145deg,#a16b34,#422511);
            box-shadow:0 16px 32px rgba(0,0,0,.32),0 0 35px rgba(241,207,105,.1);
            transform:rotate(2deg); }}
        .sudoku-mini-board {{ display:grid; grid-template-columns:repeat(9,minmax(0,1fr));
            overflow:hidden; aspect-ratio:1; border:2px solid #5a3c25; border-radius:4px;
            background:#d5c29b; }}
        .sudoku-mini-cell {{ display:flex; align-items:center; justify-content:center;
            min-width:0; aspect-ratio:1; border-right:1px solid #d5c29b;
            border-bottom:1px solid #d5c29b; background:#fff8e7; color:#392716;
            font-family:Georgia,"Times New Roman",serif; font-size:clamp(7px,1.25vw,12px);
            font-weight:700; }}
        .sudoku-mini-cell:nth-child(3n) {{ border-right:2px solid #5a3c25; }}
        .sudoku-mini-cell:nth-child(9n) {{ border-right:0; }}
        .sudoku-mini-cell:nth-child(n+19):nth-child(-n+27),
        .sudoku-mini-cell:nth-child(n+46):nth-child(-n+54) {{ border-bottom:2px solid #5a3c25; }}
        .sudoku-mini-cell.focus {{ background:#f1cf69; color:#382b17; box-shadow:inset 0 0 0 2px #94752e; }}
        @media(max-width:650px) {{
            .sudoku-overview {{ grid-template-columns:1fr; }}
            .sudoku-mini-frame {{ width:min(62vw,155px); }}
        }}
        @media(prefers-reduced-motion:reduce) {{ .sudoku-mini-frame {{ transform:none; }} }}
    </style>
    <section class="sudoku-overview">
        <div class="sudoku-overview-copy">
            <div class="sudoku-overview-kicker">Logic desk · Find the pattern</div>
            <h2>One grid. <span>Nine numbers.</span></h2>
            <p>Settle in, scan the rows and boxes, and solve one clear step at a time.</p>
            <div class="sudoku-overview-stats">
                <span class="sudoku-overview-stat"><strong>9 × 9</strong> grid</span>
                <span class="sudoku-overview-stat"><strong>3</strong> difficulty levels</span>
                <span class="sudoku-overview-stat"><strong>6</strong> color schemes</span>
            </div>
        </div>
        <div class="sudoku-mini-frame" role="img" aria-label="Decorative Sudoku grid preview">
            <div class="sudoku-mini-board">{''.join(cells)}</div>
        </div>
    </section>
    """)


render_sudoku_overview()


# =========================================================
# SUDOKU WIDGET
# =========================================================

SUDOKU_HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    font-family: Arial, Helvetica, sans-serif;
}

:root {
    --page: #f1e4c6;
    --card-border: #9a7040;
    --panel: #fbf2dc;
    --cell: #fff8e7;
    --given: #f4e6bf;
    --given-text: #392716;
    --line: #d5c29b;
    --box-line: #5a3c25;
    --text: #392716;
    --muted: #755f44;
    --accent: #e9bd49;
    --related: #f8edcf;
    --same-number: #cbf58c;
    --selected-outline: #fff2ad;
    --notes: #8a714e;
    --overlay: rgba(241, 228, 198, .96);
    --countdown: #57391e;
    --countdown-glow: rgba(142, 100, 44, .45);
    --mistake-dot: #c8b691;
    --number-button: #f7edd7;
    --number-button-border: #d8c59e;
    --number-count: #80694a;
    --action-button: #eee0c1;
    --action-border: #d2bd91;
    --action-hover: #e6d2aa;
    --active-border: #b88d43;
    --primary-button: #bd8b3e;
    --primary-border: #a77731;
    --primary-hover: #aa7832;
    --count-label: #705a3d;
    --instruction-border: #d2bd91;
    --instruction-title: #51391f;
    --instruction-text: #705a3d;
    --keyboard-hint: #806b4e;
    --control-bg: #fff8e8;
    --control-border: #cdb98f;
    --error: #c7494b;
    --success: #398a53;
    --error-text: #962f37;
    --success-text: #286a3e;
    --info-text: #4c5b72;
    --frame-dark: #422511;
    --frame-mid: #6b401e;
    --frame-light: #a16b34;
}

:root[data-theme="midnight"] {
    --page: #141a32; --card-border: #343b5c; --panel: #202a49; --cell: #1a2442;
    --given: #303c60; --given-text: #f5f6ff; --line: #414d70; --box-line: #7180a9;
    --text: #f4f5ff; --muted: #c1cbe0; --accent: #535d8b; --related: #263253;
    --same-number: #39456c; --selected-outline: #aab6ed; --notes: #bfcaf0;
    --overlay: rgba(12, 17, 39, .96); --countdown: #a5b4fc; --countdown-glow: rgba(129, 140, 248, .7);
    --mistake-dot: #4b5879; --number-button: #18223f; --number-button-border: #293657;
    --number-count: #9eabc9; --action-button: #2a3556; --action-border: #303c60;
    --action-hover: #3a4770; --active-border: #8795c7; --primary-button: #535d8b;
    --primary-border: #7886b6; --primary-hover: #6470a2; --count-label: #c4cde4;
    --instruction-border: #343d5c; --instruction-title: #dce4fa; --instruction-text: #bac6e1;
    --keyboard-hint: #8795b5; --control-bg: #18223f; --control-border: #414d70;
    --error: #f06c78; --success: #63c9a5; --error-text: #ffabb2;
    --success-text: #8ee0bd; --info-text: #d1dcff;
    --frame-dark: #272b38; --frame-mid: #444b5f; --frame-light: #67718a;
}

:root[data-theme="ocean"] {
    --page: #0b202a; --card-border: #29515c; --panel: #12313d; --cell: #102a35;
    --given: #1d4652; --given-text: #effcff; --line: #28515c; --box-line: #70b9bc;
    --text: #effcff; --muted: #b6d2d6; --accent: #147e8a; --related: #183c47;
    --same-number: #245460; --selected-outline: #b7f2f0; --notes: #bde5e8;
    --overlay: rgba(6, 24, 32, .96); --countdown: #8de6e0; --countdown-glow: rgba(45, 212, 191, .65);
    --mistake-dot: #426a72; --number-button: #153541; --number-button-border: #28515c;
    --number-count: #a8cbd0; --action-button: #1a414d; --action-border: #2e5c66;
    --action-hover: #255662; --active-border: #85c8cc; --primary-button: #147e8a;
    --primary-border: #56b3b7; --primary-hover: #1996a0; --count-label: #c3e1e3;
    --instruction-border: #2b525d; --instruction-title: #e4f7f7; --instruction-text: #bdd6d8;
    --keyboard-hint: #91b7bc; --control-bg: #153541; --control-border: #35606a;
    --frame-dark: #123640; --frame-mid: #1d5863; --frame-light: #33808a;
}

:root[data-theme="forest"] {
    --page: #14251c; --card-border: #3a5b46; --panel: #20392b; --cell: #1a3023;
    --given: #34543b; --given-text: #f3f8ed; --line: #395b43; --box-line: #9fbe79;
    --text: #f3f8ed; --muted: #c4d1b8; --accent: #607f4e; --related: #294333;
    --same-number: #3b5b3e; --selected-outline: #d1e7a6; --notes: #cfe0b4;
    --overlay: rgba(15, 31, 21, .96); --countdown: #c9e89d; --countdown-glow: rgba(163, 210, 115, .6);
    --mistake-dot: #58705a; --number-button: #1c3325; --number-button-border: #3a5941;
    --number-count: #bdcdb0; --action-button: #2d4834; --action-border: #45664b;
    --action-hover: #3b5942; --active-border: #9fbe79; --primary-button: #607f4e;
    --primary-border: #8caf70; --primary-hover: #71945c; --count-label: #d0dec4;
    --instruction-border: #3e5c45; --instruction-title: #eef5e8; --instruction-text: #cbd8c1;
    --keyboard-hint: #9db196; --control-bg: #1c3325; --control-border: #49664e;
    --frame-dark: #203828; --frame-mid: #3b6041; --frame-light: #64834e;
}

:root[data-theme="sunset"] {
    --page: #2a1b22; --card-border: #69434a; --panel: #402832; --cell: #321f28;
    --given: #5a3740; --given-text: #fff4ee; --line: #69434a; --box-line: #d79570;
    --text: #fff4ee; --muted: #e0c2b4; --accent: #a34e58; --related: #4a2d37;
    --same-number: #68404a; --selected-outline: #f6c3a0; --notes: #f0c7ae;
    --overlay: rgba(38, 20, 28, .96); --countdown: #ffc49a; --countdown-glow: rgba(251, 146, 104, .6);
    --mistake-dot: #75545a; --number-button: #37232d; --number-button-border: #67424a;
    --number-count: #d8b9ac; --action-button: #4a3039; --action-border: #704b52;
    --action-hover: #5b3943; --active-border: #d79570; --primary-button: #a34e58;
    --primary-border: #d18173; --primary-hover: #b96066; --count-label: #ead0c4;
    --instruction-border: #68464d; --instruction-title: #fff0e7; --instruction-text: #dfc5b8;
    --keyboard-hint: #bd9c91; --control-bg: #37232d; --control-border: #704b52;
    --frame-dark: #3a2026; --frame-mid: #70404a; --frame-light: #a75d55;
}

:root[data-theme="paper"] {
    --page: #f0f3ec; --card-border: #c2cdbd; --panel: #ffffff; --cell: #fafbf7;
    --given: #e0e8d9; --given-text: #26362a; --line: #c5d0c1; --box-line: #627c67;
    --text: #26362a; --muted: #526653; --accent: #6b8d72; --related: #eaf0e5;
    --same-number: #d4e2d0; --selected-outline: #456a50; --notes: #4e6853;
    --overlay: rgba(240, 243, 236, .96); --countdown: #426c4d; --countdown-glow: rgba(89, 139, 98, .3);
    --mistake-dot: #c2cec0; --number-button: #f2f5ef; --number-button-border: #c8d3c5;
    --number-count: #667766; --action-button: #e8eee5; --action-border: #c6d2c3;
    --action-hover: #dce7d9; --active-border: #73927a; --primary-button: #68896f;
    --primary-border: #52765a; --primary-hover: #587960; --count-label: #536653;
    --instruction-border: #d0d9cc; --instruction-title: #304734; --instruction-text: #506351;
    --keyboard-hint: #657565; --control-bg: #f8faf6; --control-border: #c3d0c0;
    --error: #bd454e; --success: #287a4f; --error-text: #8f2834;
    --success-text: #21613d; --info-text: #37556d;
    --frame-dark: #6a7161; --frame-mid: #9ba28e; --frame-light: #c0c4b5;
}

:root,
:root[data-theme="timber"],
:root[data-theme="midnight"],
:root[data-theme="ocean"],
:root[data-theme="forest"],
:root[data-theme="sunset"],
:root[data-theme="paper"] {
    --accent: #f1cf69;
    --related: color-mix(in srgb, var(--cell) 95%, var(--text));
    --given: color-mix(in srgb, var(--cell) 90%, var(--text));
    --same-number: #d8edbf;
    --selected-outline: #94752e;
    --selected-text: #382b17;
    --match-text: #2c3d22;
}

.game-card {
    position: relative;
    overflow: hidden;
    width: 100%;
    max-width: 1180px;
    margin: 0 auto;
    padding: clamp(16px, 3vw, 30px);
    background:
        radial-gradient(ellipse at 95% 0%, color-mix(in srgb, var(--accent) 10%, transparent), transparent 36%),
        var(--page);
    border: 1px solid var(--card-border);
    border-radius: 24px;
    color: var(--text);
    box-shadow: 0 18px 45px rgba(0,0,0,.2);
}

/* COUNTDOWN OVERLAY */

.countdown-overlay {
    position: absolute;
    inset: 0;
    z-index: 1000;
    display: none;
    align-items: center;
    justify-content: center;
    background: var(--overlay);
    border-radius: 20px;
}

.countdown-overlay.active {
    display: flex;
}

.countdown-content {
    text-align: center;
}

.countdown-label {
    color: var(--muted);
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 5px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.countdown-number {
    font-size: clamp(90px, 18vw, 150px);
    font-weight: 900;
    color: var(--countdown);
    text-shadow: 0 0 35px var(--countdown-glow);
    animation: countdownPop 0.65s ease;
}

@keyframes countdownPop {
    0% {
        transform: scale(0.35);
        opacity: 0;
    }
    60% {
        transform: scale(1.15);
        opacity: 1;
    }
    100% {
        transform: scale(1);
        opacity: 1;
    }
}

.game-title {
    font-size: clamp(30px, 4vw, 40px);
    line-height: 1.15;
    font-weight: 850;
    letter-spacing: -1.3px;
    margin: 0;
    color: var(--text);
}

.game-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    padding: 0 0 20px;
    margin-bottom: 22px;
    border-bottom: 1px solid var(--instruction-border);
}

.game-heading-copy {
    min-width: 0;
}

.game-heading-copy h1 {
    color: var(--text);
}

.game-kicker {
    color: var(--muted);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

.game-subtitle {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.5;
    margin: 6px 0 0;
}

.board-caption {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    max-width: 510px;
    margin: 0 auto 9px;
    color: var(--muted);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.board-caption span:last-child {
    color: var(--keyboard-hint);
    font-size: 9px;
    font-weight: 600;
    letter-spacing: .2px;
    text-transform: none;
}

.theme-control {
    display: flex;
    align-items: center;
    gap: 9px;
    color: var(--muted);
    font-size: 13px;
    font-weight: 700;
    white-space: nowrap;
    padding: 9px 11px;
    border: 1px solid var(--instruction-border);
    border-radius: 12px;
    background: color-mix(in srgb, var(--panel) 75%, transparent);
}

.game-select {
    min-height: 42px;
    padding: 9px 12px;
    border: 1px solid var(--control-border);
    border-radius: 9px;
    background: var(--control-bg);
    color: var(--text);
    font: inherit;
    cursor: pointer;
}

.game-layout {
    display: grid;
    grid-template-columns: minmax(0, 1.08fr) minmax(300px, 1fr);
    align-items: center;
    gap: 26px;
}

.board-wrap {
    position: relative;
    width: 100%;
    max-width: 510px;
    margin: 0 auto;
    padding: 9px;
    border: 4px solid var(--frame-dark);
    border-radius: 13px;
    background: repeating-linear-gradient(
        0deg,
        var(--frame-dark) 0 3px,
        var(--frame-mid) 3px 13px,
        var(--frame-light) 13px 17px,
        var(--frame-mid) 17px 25px
    );
    box-shadow: 0 12px 26px rgba(0,0,0,.24), inset 0 0 0 1px var(--frame-light);
}

.board-region {
    width: 100%;
    max-width: 510px;
    margin: 0 auto;
}

.board-key {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 6px 14px;
    margin-top: 9px;
    color: var(--muted);
    font-size: 10px;
}

.board-key span {
    display: inline-flex;
    align-items: center;
    gap: 5px;
}

.key-swatch {
    width: 10px;
    height: 10px;
    border: 1px solid #0002;
    border-radius: 3px;
}

.key-swatch.selected-key {
    background: var(--accent);
}

.key-swatch.match-key {
    background: var(--same-number);
}

.key-swatch.related-key {
    background: var(--related);
}

.board {
    display: grid;
    grid-template-columns: repeat(9, minmax(0, 1fr));
    width: 100%;
    aspect-ratio: 1 / 1;
    border: 3px solid var(--box-line);
    background: var(--line);
    gap: 0;
    user-select: none;
}

.cell {
    position: relative;
    min-width: 0;
    min-height: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background: var(--cell);
    border-right: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    color: var(--text);
    font-family: Georgia, "Times New Roman", serif;
    font-size: clamp(15px, 2.5vw, 25px);
    font-weight: 600;
    cursor: pointer;
    padding: 0;
    transition: background .12s ease;
}

.cell:nth-child(3n) {
    border-right: 3px solid var(--box-line);
}

.cell:nth-child(9n) {
    border-right: none;
}

.cell:nth-child(n+19):nth-child(-n+27),
.cell:nth-child(n+46):nth-child(-n+54) {
    border-bottom: 3px solid var(--box-line);
}

.cell:nth-child(n+73) {
    border-bottom: none;
}

.cell.given {
    background: var(--given);
    color: var(--given-text);
    font-weight: 700;
}

.cell.selected {
    background: var(--accent) !important;
    color: var(--selected-text) !important;
    outline: 2px solid var(--selected-outline);
    outline-offset: -2px;
    z-index: 2;
}

.cell.related {
    background: var(--related);
}

.cell.same-number {
    background: var(--same-number);
    color: var(--match-text);
    font-weight: 750;
}

.cell.error {
    color: #ff9ba5 !important;
    background: #552f48 !important;
}

.cell .notes-grid {
    position: absolute;
    inset: 2px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    align-items: center;
    justify-items: center;
    font-size: clamp(7px, 1vw, 10px);
    color: var(--notes);
    line-height: 1;
}

.cell .notes-grid span {
    display: flex;
    align-items: center;
    justify-content: center;
}

.side-panel {
    width: 100%;
    background: var(--panel);
    border: 1px solid var(--control-border);
    border-radius: 18px;
    padding: clamp(15px, 2vw, 22px);
    box-shadow: 0 10px 24px rgba(0,0,0,.1);
}

.control-kicker {
    color: var(--muted);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 13px;
}

.status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.difficulty-label {
    font-size: 17px;
    font-weight: 750;
    color: var(--text);
    letter-spacing: .3px;
}

.timer {
    font-size: 25px;
    font-weight: 750;
    color: var(--text);
    font-variant-numeric: tabular-nums;
}

.mistakes {
    margin: 15px 0 20px;
    color: var(--muted);
    font-size: 18px;
}

.mistakes strong {
    color: var(--text);
}

.mistake-dots {
    display: inline-flex;
    gap: 6px;
    margin-left: 8px;
    vertical-align: middle;
}

.mistake-dot {
    height: 8px;
    width: 8px;
    border-radius: 50%;
    background: var(--mistake-dot);
}

.mistake-dot.used {
    background: var(--error);
}

.number-pad {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
}

.number-button {
    border: 1px solid var(--number-button-border);
    background: var(--number-button);
    color: var(--text);
    min-height: 55px;
    border-radius: 11px;
    font-size: 23px;
    font-weight: 750;
    cursor: pointer;
    transition: background .12s ease, transform .12s ease;
}

.number-button:hover {
    background: var(--accent);
    transform: translateY(-1px);
}

.number-button:disabled {
    opacity: .35;
    cursor: not-allowed;
    transform: none;
}

.number-button .count {
    display: block;
    font-size: 10px;
    font-weight: 500;
    color: var(--number-count);
    margin-top: 2px;
}

.action-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 20px;
}

.action-button {
    min-height: 50px;
    border: 1px solid var(--action-border);
    border-radius: 11px;
    background: var(--action-button);
    color: var(--text);
    font-size: 16px;
    font-weight: 700;
    cursor: pointer;
    padding: 10px;
}

.action-button:hover {
    background: var(--action-hover);
}

.action-button.active {
    background: var(--accent);
    border-color: var(--active-border);
}

.action-button.primary {
    background: var(--primary-button);
    border-color: var(--primary-border);
}

.action-button.primary:hover {
    background: var(--primary-hover);
}

.action-button:disabled {
    opacity: .4;
    cursor: not-allowed;
}

.selected-info {
    color: var(--muted);
    font-size: 13px;
    margin-top: 16px;
    min-height: 18px;
}

.number-counts {
    display: flex;
    justify-content: space-between;
    gap: 4px;
    margin-top: 18px;
}

.number-count {
    flex: 1;
    text-align: center;
    color: var(--count-label);
    font-size: 11px;
}

.number-count strong {
    display: block;
    color: var(--text);
    font-size: 14px;
    margin-bottom: 3px;
}

.number-count.complete strong {
    color: var(--success);
}

.game-message {
    display: none;
    margin-top: 17px;
    padding: 12px 14px;
    border-radius: 10px;
    font-size: 14px;
    line-height: 1.5;
}

.game-message.show {
    display: block;
}

.game-message.success {
    background: rgba(58, 153, 117, .17);
    color: var(--success-text);
    border: 1px solid rgba(99, 201, 165, .35);
}

.game-message.error {
    background: rgba(240, 108, 120, .14);
    color: var(--error-text);
    border: 1px solid rgba(240, 108, 120, .3);
}

.game-message.info {
    background: rgba(113, 128, 169, .16);
    color: var(--info-text);
    border: 1px solid rgba(113, 128, 169, .3);
}

.instructions {
    margin-top: 22px;
    border-top: 1px solid var(--instruction-border);
    padding-top: 17px;
}

.instructions summary {
    color: var(--instruction-title);
    font-weight: 700;
    cursor: pointer;
    font-size: 14px;
}

.instructions-content {
    color: var(--instruction-text);
    font-size: 13px;
    line-height: 1.7;
    padding-top: 10px;
}

.instructions-content ul {
    padding-left: 20px;
}

.keyboard-hint {
    color: var(--keyboard-hint);
    font-size: 11px;
    margin-top: 13px;
    text-align: center;
}

@media (max-width: 760px) {
    .game-card {
        padding: 16px;
        border-radius: 16px;
    }

    .game-heading {
        align-items: flex-start;
        flex-direction: column;
        margin-bottom: 18px;
    }

    .game-title {
        font-size: 32px;
    }

    .theme-control {
        align-self: stretch;
        justify-content: space-between;
    }

    .game-layout {
        grid-template-columns: 1fr;
        gap: 18px;
    }

    .board-wrap {
        max-width: 100%;
    }

    .side-panel {
        padding: 16px;
    }

    .cell {
        font-size: clamp(13px, 4vw, 22px);
    }

    .number-button {
        min-height: 48px;
    }
}
</style>
</head>

<body>

<div class="game-card">

    <div class="countdown-overlay" id="countdownOverlay">
        <div class="countdown-content">
            <div class="countdown-label">Get ready</div>
            <div class="countdown-number" id="countdownNumber">3</div>
        </div>
    </div>

    <div class="game-heading">
        <div class="game-heading-copy">
            <div class="game-kicker">Puzzle desk · Number logic</div>
            <h1 class="game-title">Your next move</h1>
            <p class="game-subtitle">Scan the grid, choose a number, and solve one step at a time.</p>
        </div>
        <div class="theme-control">
            <label for="themeSelect">Color scheme</label>
            <select class="game-select" id="themeSelect">
                <option value="timber">Timber Classic</option>
                <option value="midnight">Midnight</option>
                <option value="ocean">Ocean</option>
                <option value="forest">Forest</option>
                <option value="sunset">Sunset</option>
                <option value="paper">Paper</option>
            </select>
        </div>
    </div>

    <div class="game-layout">

        <div class="board-region">
            <div class="board-caption"><span>The grid</span><span>Rows · columns · 3×3 boxes</span></div>
            <div class="board-wrap">
                <div class="board" id="board"></div>
            </div>
            <div class="board-key" aria-label="Board color guide">
                <span><i class="key-swatch selected-key"></i>Selected cell</span>
                <span><i class="key-swatch match-key"></i>Matching number</span>
                <span><i class="key-swatch related-key"></i>Related row, column, or box</span>
            </div>
        </div>

        <div class="side-panel">

            <div class="control-kicker">Game controls</div>

            <div class="status-row">
                <div class="difficulty-label" id="difficultyLabel">
                    MEDIUM
                </div>
                <div class="timer" id="timer">00:00</div>
            </div>

            <div class="mistakes">
                Mistakes <strong id="mistakeCount">0 / 3</strong>
                <span class="mistake-dots" id="mistakeDots">
                    <span class="mistake-dot"></span>
                    <span class="mistake-dot"></span>
                    <span class="mistake-dot"></span>
                </span>
            </div>

            <div class="number-pad" id="numberPad"></div>

            <div class="number-counts" id="numberCounts"></div>

            <div class="action-row">
                <button class="action-button" id="notesButton">
                    Notes
                </button>

                <button class="action-button primary" id="newGameButton">
                    New game
                </button>
            </div>

            <div class="action-row" style="margin-top:10px;">
                <button class="action-button" id="eraseButton">
                    Clear cell
                </button>

                <button class="action-button" id="difficultyButton">
                    Difficulty
                </button>
            </div>

            <div id="difficultyMenu" style="display:none; margin-top:10px;">
                <select id="difficultySelect" class="game-select" style="width:100%;">
                    <option value="Easy">Easy</option>
                    <option value="Medium" selected>Medium</option>
                    <option value="Hard">Hard</option>
                </select>
            </div>

            <div class="selected-info" id="selectedInfo">
                Select a cell to begin.
            </div>

            <div class="game-message" id="gameMessage"></div>

            <div class="keyboard-hint">
                Keyboard: 1–9 enter · Backspace clear · N notes · Arrow keys move
            </div>

        </div>
    </div>

    <details class="instructions">
        <summary>How to play</summary>
        <div class="instructions-content">
            <ul>
                <li>Fill every empty cell with a number from 1 to 9.</li>
                <li>Each row must contain every number exactly once.</li>
                <li>Each column must contain every number exactly once.</li>
                <li>Each 3×3 box must contain every number exactly once.</li>
                <li>Select a cell and enter a number using the keypad or keyboard.</li>
                <li>Use Notes to record possible numbers in a cell.</li>
                <li>You can make up to three mistakes.</li>
            </ul>
        </div>
    </details>

</div>


<script>
(function () {
    "use strict";

    const SIZE = 9;

    let puzzle = [];
    let solution = [];
    let values = [];
    let notes = [];
    let selected = null;
    let mistakes = 0;
    let noteMode = false;
    let gameOver = false;
    let startedAt = null;
    let difficulty = "Medium";
    let timerInterval = null;
    let countdownInterval = null;
    let countdownTimeout = null;
    let countdownActive = false;

    const boardElement = document.getElementById("board");
    const numberPad = document.getElementById("numberPad");
    const numberCounts = document.getElementById("numberCounts");

    const timerElement = document.getElementById("timer");
    const mistakeElement = document.getElementById("mistakeCount");
    const mistakeDots = document.getElementById("mistakeDots");
    const difficultyLabel = document.getElementById("difficultyLabel");
    const selectedInfo = document.getElementById("selectedInfo");
    const gameMessage = document.getElementById("gameMessage");

    const notesButton = document.getElementById("notesButton");
    const newGameButton = document.getElementById("newGameButton");
    const eraseButton = document.getElementById("eraseButton");
    const difficultyButton = document.getElementById("difficultyButton");
    const difficultyMenu = document.getElementById("difficultyMenu");
    const difficultySelect = document.getElementById("difficultySelect");
    const themeSelect = document.getElementById("themeSelect");

    const countdownOverlay = document.getElementById("countdownOverlay");
    const countdownNumber = document.getElementById("countdownNumber");


    // -----------------------------------------------------
    // SUDOKU GENERATION
    // -----------------------------------------------------

    function shuffle(array) {
        const result = array.slice();

        for (let i = result.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [result[i], result[j]] = [result[j], result[i]];
        }

        return result;
    }

    function pattern(row, col) {
        return (3 * (row % 3) + Math.floor(row / 3) + col) % 9;
    }

    function makeSolution() {
        const groups = [0, 1, 2];

        const rows = shuffle(groups).flatMap(group =>
            shuffle([0, 1, 2]).map(n => group * 3 + n)
        );

        const cols = shuffle(groups).flatMap(group =>
            shuffle([0, 1, 2]).map(n => group * 3 + n)
        );

        const numbers = shuffle([1, 2, 3, 4, 5, 6, 7, 8, 9]);

        return rows.map(r =>
            cols.map(c => numbers[pattern(r, c)])
        );
    }

    function candidates(grid, row, col) {
        const used = new Set();

        for (let i = 0; i < 9; i++) {
            used.add(grid[row][i]);
            used.add(grid[i][col]);
        }

        const boxRow = Math.floor(row / 3) * 3;
        const boxCol = Math.floor(col / 3) * 3;

        for (let r = boxRow; r < boxRow + 3; r++) {
            for (let c = boxCol; c < boxCol + 3; c++) {
                used.add(grid[r][c]);
            }
        }

        const result = [];

        for (let n = 1; n <= 9; n++) {
            if (!used.has(n)) result.push(n);
        }

        return result;
    }

    function findBestEmpty(grid) {
        let best = null;
        let bestOptions = null;

        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                if (grid[r][c] !== 0) continue;

                const options = candidates(grid, r, c);

                if (options.length === 0) {
                    return { row: r, col: c, options: [] };
                }

                if (bestOptions === null || options.length < bestOptions.length) {
                    best = { row: r, col: c };
                    bestOptions = options;

                    if (options.length === 1) {
                        return { ...best, options };
                    }
                }
            }
        }

        if (best === null) return null;

        return { ...best, options: bestOptions };
    }

    function solveGrid(grid) {
        const empty = findBestEmpty(grid);

        if (!empty) return true;
        if (!empty.options.length) return false;

        for (const n of empty.options) {
            grid[empty.row][empty.col] = n;

            if (solveGrid(grid)) return true;

            grid[empty.row][empty.col] = 0;
        }

        return false;
    }

    function countSolutions(grid, limit = 2) {
        const empty = findBestEmpty(grid);

        if (!empty) return 1;
        if (!empty.options.length) return 0;

        let total = 0;

        for (const n of empty.options) {
            grid[empty.row][empty.col] = n;
            total += countSolutions(grid, limit - total);
            grid[empty.row][empty.col] = 0;

            if (total >= limit) return total;
        }

        return total;
    }

    function makePuzzle(level) {
        const solved = makeSolution();
        const grid = solved.map(row => row.slice());

        const targetHoles = {
            Easy: 38,
            Medium: 46,
            Hard: 52
        }[level];

        const positions = shuffle(
            Array.from({ length: 81 }, (_, i) => i)
        );

        let removed = 0;

        for (const index of positions) {
            if (removed >= targetHoles) break;

            const r = Math.floor(index / 9);
            const c = index % 9;
            const original = grid[r][c];

            grid[r][c] = 0;

            const test = grid.map(row => row.slice());

            if (countSolutions(test) === 1) {
                removed++;
            } else {
                grid[r][c] = original;
            }
        }

        return {
            puzzle: grid,
            solution: solved
        };
    }


    // -----------------------------------------------------
    // COUNTDOWN
    // -----------------------------------------------------

    function startCountdown() {
        if (countdownInterval) {
            clearInterval(countdownInterval);
            countdownInterval = null;
        }

        if (countdownTimeout) {
            clearTimeout(countdownTimeout);
            countdownTimeout = null;
        }

        countdownActive = true;

        let count = 3;

        countdownOverlay.classList.add("active");
        countdownNumber.textContent = count;
        countdownNumber.style.animation = "none";
        void countdownNumber.offsetWidth;
        countdownNumber.style.animation = "countdownPop 0.65s ease";

        countdownInterval = setInterval(() => {
            count--;

            if (count > 0) {
                countdownNumber.textContent = count;

                countdownNumber.style.animation = "none";
                void countdownNumber.offsetWidth;
                countdownNumber.style.animation = "countdownPop 0.65s ease";
            } else {
                clearInterval(countdownInterval);
                countdownInterval = null;

                countdownNumber.textContent = "GO!";

                countdownNumber.style.animation = "none";
                void countdownNumber.offsetWidth;
                countdownNumber.style.animation = "countdownPop 0.65s ease";

                countdownTimeout = setTimeout(() => {
                    countdownOverlay.classList.remove("active");

                    startedAt = Date.now();

                    if (timerInterval) {
                        clearInterval(timerInterval);
                    }

                    timerInterval = setInterval(updateTimer, 1000);

                    countdownActive = false;
                    countdownTimeout = null;
                }, 600);
            }
        }, 1000);
    }


    // -----------------------------------------------------
    // GAME INITIALIZATION
    // -----------------------------------------------------

    function startNewGame(level) {
        difficulty = level || difficulty;

        const generated = makePuzzle(difficulty);

        puzzle = generated.puzzle;
        solution = generated.solution;

        values = puzzle.map(row => row.slice());

        notes = Array.from(
            { length: 9 },
            () => Array.from({ length: 9 }, () => new Set())
        );

        selected = null;
        mistakes = 0;
        noteMode = false;
        gameOver = false;
        startedAt = null;

        if (timerInterval) {
            clearInterval(timerInterval);
            timerInterval = null;
        }

        difficultySelect.value = difficulty;
        difficultyLabel.textContent = difficulty.toUpperCase();

        notesButton.classList.remove("active");

        timerElement.textContent = "00:00";

        hideMessage();
        renderAll();

        startCountdown();
    }


    // -----------------------------------------------------
    // BOARD RENDERING
    // -----------------------------------------------------

    function renderBoard() {
        boardElement.innerHTML = "";

        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                const cell = document.createElement("button");

                cell.type = "button";
                cell.className = "cell";
                cell.setAttribute(
                    "aria-label",
                    `Row ${r + 1}, column ${c + 1}`
                );

                const value = values[r][c];
                const isGiven = puzzle[r][c] !== 0;

                const isSelected = selected &&
                    selected.row === r &&
                    selected.col === c;

                const selectedValue = selected
                    ? values[selected.row][selected.col]
                    : 0;

                const related = selected && (
                    selected.row === r ||
                    selected.col === c ||
                    (
                        Math.floor(selected.row / 3) === Math.floor(r / 3) &&
                        Math.floor(selected.col / 3) === Math.floor(c / 3)
                    )
                );

                if (isGiven) cell.classList.add("given");
                if (related) cell.classList.add("related");
                if (isSelected) cell.classList.add("selected");

                if (
                    value !== 0 &&
                    selectedValue !== 0 &&
                    value === selectedValue &&
                    !isSelected
                ) {
                    cell.classList.add("same-number");
                }

                if (value !== 0) {
                    cell.textContent = value;
                } else if (notes[r][c].size > 0) {
                    const notesGrid = document.createElement("div");
                    notesGrid.className = "notes-grid";

                    for (let n = 1; n <= 9; n++) {
                        const span = document.createElement("span");
                        span.textContent = notes[r][c].has(n) ? n : "";
                        notesGrid.appendChild(span);
                    }

                    cell.appendChild(notesGrid);
                } else {
                    cell.innerHTML = "&nbsp;";
                }

                cell.addEventListener("click", () => {
                    if (gameOver || countdownActive) return;

                    selected = { row: r, col: c };
                    renderAll();
                });

                boardElement.appendChild(cell);
            }
        }

        updateSelectedInfo();
    }


    // -----------------------------------------------------
    // NUMBER PAD AND COUNTS
    // -----------------------------------------------------

    function renderNumberPad() {
        numberPad.innerHTML = "";

        for (let n = 1; n <= 9; n++) {
            const button = document.createElement("button");

            button.type = "button";
            button.className = "number-button";

            const remaining = 9 - values.flat().filter(v => v === n).length;

            button.innerHTML = `
                ${n}
                <span class="count">${remaining} remaining</span>
            `;

            button.disabled = gameOver || countdownActive || remaining === 0;

            button.addEventListener("click", () => enterNumber(n));

            numberPad.appendChild(button);
        }

        renderNumberCounts();
    }

    function renderNumberCounts() {
        numberCounts.innerHTML = "";

        for (let n = 1; n <= 9; n++) {
            const count = values.flat().filter(v => v === n).length;
            const item = document.createElement("div");

            item.className = "number-count";

            if (count >= 9) item.classList.add("complete");

            item.innerHTML = `
                <strong>${n}</strong>
                ${count}/9
            `;

            numberCounts.appendChild(item);
        }
    }


    // -----------------------------------------------------
    // CELL INTERACTION
    // -----------------------------------------------------

    function enterNumber(number) {
        if (gameOver || countdownActive || !selected) {
            if (!selected && !countdownActive) {
                showMessage("Select a cell first.", "info");
            }
            return;
        }

        const r = selected.row;
        const c = selected.col;

        if (puzzle[r][c] !== 0) {
            showMessage("Original puzzle numbers cannot be changed.", "info");
            return;
        }

        hideMessage();

        if (noteMode) {
            if (notes[r][c].has(number)) {
                notes[r][c].delete(number);
            } else {
                notes[r][c].add(number);
            }

            renderAll();
            return;
        }

        notes[r][c].clear();

        if (number === solution[r][c]) {
            values[r][c] = number;

            if (isPuzzleComplete()) {
                gameOver = true;

                if (timerInterval) {
                    clearInterval(timerInterval);
                    timerInterval = null;
                }

                showMessage(
                    `Congratulations! You solved the puzzle in ${timerElement.textContent}.`,
                    "success"
                );
            }
        } else {
            mistakes++;

            if (mistakes >= 3) {
                gameOver = true;

                if (timerInterval) {
                    clearInterval(timerInterval);
                    timerInterval = null;
                }

                showMessage(
                    "Game over! You reached the maximum of three mistakes. Start a new game to try again.",
                    "error"
                );
            } else {
                showMessage(
                    `That number is incorrect. You have ${3 - mistakes} mistake(s) remaining.`,
                    "error"
                );
            }
        }

        renderAll();
    }

    function clearSelected() {
        if (gameOver || countdownActive || !selected) return;

        const r = selected.row;
        const c = selected.col;

        if (puzzle[r][c] !== 0) return;

        values[r][c] = 0;
        notes[r][c].clear();

        hideMessage();
        renderAll();
    }

    function toggleNotes() {
        if (gameOver || countdownActive) return;

        noteMode = !noteMode;

        notesButton.classList.toggle("active", noteMode);

        if (noteMode) {
            showMessage(
                "Notes mode is active. Select a number to add or remove a note.",
                "info"
            );
        } else {
            hideMessage();
        }
    }


    // -----------------------------------------------------
    // KEYBOARD CONTROLS
    // -----------------------------------------------------

    document.addEventListener("keydown", function (event) {
        if (gameOver || countdownActive) return;

        if (event.key >= "1" && event.key <= "9") {
            enterNumber(Number(event.key));
            return;
        }

        if (
            event.key === "Backspace" ||
            event.key === "Delete" ||
            event.key === "0"
        ) {
            clearSelected();
            return;
        }

        if (event.key.toLowerCase() === "n") {
            toggleNotes();
            return;
        }

        if (!selected) return;

        let { row, col } = selected;

        if (event.key === "ArrowUp") row = Math.max(0, row - 1);
        else if (event.key === "ArrowDown") row = Math.min(8, row + 1);
        else if (event.key === "ArrowLeft") col = Math.max(0, col - 1);
        else if (event.key === "ArrowRight") col = Math.min(8, col + 1);
        else return;

        event.preventDefault();

        selected = { row, col };
        renderAll();
    });


    // -----------------------------------------------------
    // GAME STATUS
    // -----------------------------------------------------

    function isPuzzleComplete() {
        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                if (values[r][c] !== solution[r][c]) {
                    return false;
                }
            }
        }

        return true;
    }

    function updateMistakes() {
        mistakeElement.textContent = `${mistakes} / 3`;

        const dots = mistakeDots.querySelectorAll(".mistake-dot");

        dots.forEach((dot, index) => {
            dot.classList.toggle("used", index < mistakes);
        });
    }

    function updateSelectedInfo() {
        if (!selected) {
            selectedInfo.textContent = "Select a cell to begin.";
            return;
        }

        selectedInfo.textContent =
            `Selected cell: Row ${selected.row + 1}, Column ${selected.col + 1}`;
    }

    function updateTimer() {
        if (gameOver || startedAt === null) return;

        const elapsed = Math.floor((Date.now() - startedAt) / 1000);

        const minutes = Math.floor(elapsed / 60);
        const seconds = elapsed % 60;

        timerElement.textContent =
            String(minutes).padStart(2, "0") +
            ":" +
            String(seconds).padStart(2, "0");
    }

    function showMessage(message, type) {
        gameMessage.textContent = message;
        gameMessage.className = `game-message show ${type}`;
    }

    function hideMessage() {
        gameMessage.textContent = "";
        gameMessage.className = "game-message";
    }

    function renderAll() {
        renderBoard();
        renderNumberPad();
        updateMistakes();

        if (gameOver) {
            numberPad.querySelectorAll("button").forEach(button => {
                button.disabled = true;
            });
        }
    }


    // -----------------------------------------------------
    // CONTROL EVENTS
    // -----------------------------------------------------

    notesButton.addEventListener("click", toggleNotes);

    eraseButton.addEventListener("click", clearSelected);

    themeSelect.addEventListener("change", () => {
        document.documentElement.dataset.theme = themeSelect.value;
    });

    newGameButton.addEventListener("click", () => {
        startNewGame(difficulty);
    });

    difficultyButton.addEventListener("click", () => {
        difficultyMenu.style.display =
            difficultyMenu.style.display === "none"
                ? "block"
                : "none";
    });

    difficultySelect.addEventListener("change", () => {
        startNewGame(difficultySelect.value);
        difficultyMenu.style.display = "none";
    });


    // -----------------------------------------------------
    // START
    // -----------------------------------------------------

    startNewGame("Medium");

})();
</script>

</body>
</html>
"""


# =========================================================
# RENDER INTERACTIVE GAME
# =========================================================

components.html(
    SUDOKU_HTML,
    height=940,
    scrolling=True,
)
