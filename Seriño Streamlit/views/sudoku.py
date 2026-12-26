"""Sudoku — Clean, ground-up Streamlit implementation."""

from __future__ import annotations

import random
import time
import streamlit as st

from core.ui import setup_page

setup_page("sudoku", "Sudoku", "Fill every row, column, and 3x3 box with numbers 1-9.", "🧩")

CLUES_BY_DIFFICULTY = {"Easy": 42, "Medium": 34, "Hard": 28}
CELL_PX = 48
BOARD_PX = CELL_PX * 9  # 432px


# =====================================================================
# Puzzle Engine
# =====================================================================

def _find_empty(grid: list[list[int]]) -> tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None


def _valid_move(grid: list[list[int]], row: int, col: int, val: int) -> bool:
    if any(grid[row][i] == val or grid[i][col] == val for i in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    return all(grid[r][c] != val for r in range(br, br + 3) for c in range(bc, bc + 3))


def _solve(grid: list[list[int]], rng: random.Random | None = None) -> bool:
    spot = _find_empty(grid)
    if spot is None:
        return True
    r, c = spot
    nums = list(range(1, 10))
    if rng is not None:
        rng.shuffle(nums)
    for val in nums:
        if _valid_move(grid, r, c, val):
            grid[r][c] = val
            if _solve(grid, rng):
                return True
            grid[r][c] = 0
    return False


def _generate_puzzle(difficulty: str) -> tuple[list[list[int]], list[list[int]]]:
    rng = random.Random(random.SystemRandom().randrange(1, 10**9))
    solution = [[0] * 9 for _ in range(9)]
    _solve(solution, rng)

    puzzle = [row[:] for row in solution]
    coords = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(coords)

    to_remove = 81 - CLUES_BY_DIFFICULTY.get(difficulty, 42)
    for r, c in coords:
        if to_remove <= 0:
            break
        saved = puzzle[r][c]
        puzzle[r][c] = 0
        probe = [row[:] for row in puzzle]
        if _solve(probe):
            to_remove -= 1
        else:
            puzzle[r][c] = saved
    return puzzle, solution


# =====================================================================
# State & Game Actions
# =====================================================================

def _new_game(difficulty: str = "Easy", countdown_seconds: float = 3.0) -> None:
    puzzle, solution = _generate_puzzle(difficulty)
    now = time.monotonic()
    st.session_state.sdk = {
        "difficulty": difficulty,
        "givens": puzzle,
        "solution": solution,
        "board": [row[:] for row in puzzle],
        "notes": {(r, c): set() for r in range(9) for c in range(9)},
        "selected": (0, 0),
        "highlight_num": 0,
        "notes_mode": False,
        "mistakes": 0,
        "max_mistakes": 3,
        "elapsed": 0.0,
        "last_sync": now,
        "countdown_until": now + countdown_seconds if countdown_seconds > 0 else 0.0,
        "status": "playing",
    }


def _state() -> dict:
    if "sdk" not in st.session_state:
        _new_game("Easy", countdown_seconds=0.0)
    return st.session_state.sdk


def _countdown_left(s: dict) -> int:
    until = s["countdown_until"]
    if until <= 0.0:
        return 0
    remaining = until - time.monotonic()
    if remaining <= 0.0:
        s["countdown_until"] = 0.0
        s["last_sync"] = time.monotonic()
        return 0
    return max(1, int(remaining + 0.999))


def _tick_elapsed(s: dict) -> None:
    now = time.monotonic()
    if _countdown_left(s) == 0 and s["status"] == "playing":
        s["elapsed"] += max(0.0, now - s["last_sync"])
    s["last_sync"] = now


def _format_time(seconds: float) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins}:{secs:02d}"


def _remaining_digits(s: dict) -> dict[int, int]:
    rem = {n: 9 for n in range(1, 10)}
    for r in range(9):
        for c in range(9):
            val = s["board"][r][c]
            if val != 0 and val == s["solution"][r][c]:
                rem[val] -= 1
    return rem


def _clear_peer_notes(s: dict, row: int, col: int, val: int) -> None:
    for i in range(9):
        s["notes"][(row, i)].discard(val)
        s["notes"][(i, col)].discard(val)
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            s["notes"][(r, c)].discard(val)


def _enter_digit(s: dict, digit: int) -> None:
    _tick_elapsed(s)
    s["highlight_num"] = digit
    if _countdown_left(s) > 0 or s["status"] != "playing":
        return

    r, c = s["selected"]
    if s["givens"][r][c] != 0:
        return

    if s["notes_mode"]:
        if s["board"][r][c] == 0:
            marks = s["notes"][(r, c)]
            marks.discard(digit) if digit in marks else marks.add(digit)
        return

    if s["board"][r][c] == s["solution"][r][c] and s["board"][r][c] != 0:
        return

    if digit == s["solution"][r][c]:
        s["board"][r][c] = digit
        s["notes"][(r, c)].clear()
        _clear_peer_notes(s, r, c, digit)
        if all(s["board"][rr][cc] == s["solution"][rr][cc] for rr in range(9) for cc in range(9)):
            s["status"] = "won"
    else:
        s["mistakes"] += 1
        if s["mistakes"] >= s["max_mistakes"]:
            s["status"] = "lost"


def _clear_selected(s: dict) -> None:
    _tick_elapsed(s)
    if _countdown_left(s) > 0 or s["status"] != "playing":
        return
    r, c = s["selected"]
    if s["givens"][r][c] == 0:
        s["board"][r][c] = 0
        s["notes"][(r, c)].clear()


# =====================================================================
# Styling (CSS Grid Board + 3x3 Block Borders)
# =====================================================================

def _inject_styles(s: dict, counting: bool) -> None:
    sel_r, sel_c = s["selected"]
    hi = s["highlight_num"]
    board = s["board"]
    givens = s["givens"]
    solution = s["solution"]
    rem = _remaining_digits(s)

    cell_css: list[str] = []
    for r in range(9):
        for c in range(9):
            key = f"sdk_cell_{r}_{c}"
            val = board[r][c]
            is_given = givens[r][c] != 0
            in_peer = (r == sel_r) or (c == sel_c) or (r // 3 == sel_r // 3 and c // 3 == sel_c // 3)

            if counting:
                bg, fg, fw = "#13182C", "transparent", "500"
            elif (r, c) == (sel_r, sel_c):
                bg, fg, fw = "#4F5D92", "#FFFFFF", "800"
            elif val != 0 and val == hi:
                bg, fg, fw = "#3A4673", "#FFFFFF", "700"
            elif val != 0 and val != solution[r][c]:
                bg, fg, fw = "#7F1D1D", "#FECACA", "700"
            elif in_peer:
                bg, fg, fw = "#252F4D", "#F8FAFC" if is_given else "#CBD5E1", "700" if is_given else "500"
            elif is_given:
                bg, fg, fw = "#2B3554", "#F8FAFC", "700"
            else:
                bg, fg, fw = "#1B233B", "#CBD5E1", "500"

            # Only 3x3 box dividers; no inner cell gaps
            shadows: list[str] = []
            if r in (3, 6):
                shadows.append("inset 0 2px 0 #94A3B8")
            if c in (3, 6):
                shadows.append("inset 2px 0 0 #94A3B8")
            shadow_css = ", ".join(shadows) if shadows else "none"

            has_notes = val == 0 and bool(s["notes"][(r, c)])
            font_size = "8.5px" if has_notes else "20px"
            pointer = "pointer-events:none !important;" if counting else ""

            cell_css.append(
                f".st-key-{key} button{{"
                f"width:{CELL_PX}px !important;height:{CELL_PX}px !important;"
                f"min-height:{CELL_PX}px !important;max-height:{CELL_PX}px !important;"
                f"padding:0 !important;margin:0 !important;border:none !important;border-radius:0 !important;"
                f"background:{bg} !important;color:{fg} !important;font-weight:{fw} !important;"
                f"box-shadow:{shadow_css} !important;{pointer}}}"
                f".st-key-{key} button p{{color:{fg} !important;font-size:{font_size} !important;"
                f"line-height:1.0 !important;margin:0 !important;white-space:pre-line !important;}}"
            )

    pad_css: list[str] = []
    for n in range(1, 10):
        active = n == hi
        bg = "#2563EB" if active else "#182038"
        fg = "#FFFFFF" if active else ("#64748B" if rem[n] == 0 else "#F8FAFC")
        bd = "#3B82F6" if active else "#2D395E"
        pad_css.append(
            f".st-key-sdk_pad_{n} button{{background:{bg} !important;color:{fg} !important;"
            f"border:1px solid {bd} !important;border-radius:12px !important;height:54px !important;}}"
        )

    diff_css: list[str] = []
    for name in CLUES_BY_DIFFICULTY:
        active = name == s["difficulty"]
        bg = "#2563EB" if active else "#182038"
        fg = "#FFFFFF" if active else "#E2E8F0"
        bd = "#2563EB" if active else "#334155"
        diff_css.append(
            f".st-key-sdk_diff_{name.lower()} button{{background:{bg} !important;color:{fg} !important;"
            f"border:1px solid {bd} !important;border-radius:10px !important;height:38px !important;font-weight:700 !important;}}"
        )

    notes_bg = "#2563EB" if s["notes_mode"] else "#182038"
    notes_bd = "#3B82F6" if s["notes_mode"] else "#334155"

    st.markdown(
        f"""
        <style>
        .stApp {{ background: #0D1120; }}
        .block-container {{ max-width: 820px !important; padding-top: 1rem !important; }}
        .sdk-title {{ text-align: center; font-size: 32px; font-weight: 800; color: #F8FAFC; margin: 0 0 16px 0; }}
        .sdk-footer {{ text-align: center; font-size: 13px; color: #94A3B8; margin-top: 16px; }}

        .sdk-board-stage {{
            position: relative;
            width: {BOARD_PX + 4}px;
            height: {BOARD_PX + 4}px;
            margin: 0 auto;
            border: 2px solid #64748B;
            border-radius: 14px;
            overflow: hidden;
            background: #13182C;
            box-shadow: 0 12px 28px rgba(0,0,0,0.35);
        }}
        .st-key-sdk_grid {{
            display: grid !important;
            grid-template-columns: repeat(9, {CELL_PX}px) !important;
            grid-template-rows: repeat(9, {CELL_PX}px) !important;
            gap: 0 !important;
            width: {BOARD_PX}px !important;
            height: {BOARD_PX}px !important;
        }}
        .st-key-sdk_grid > div {{
            display: contents !important;
        }}
        .sdk-overlay {{
            position: absolute;
            inset: 0;
            z-index: 20;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            background: #13182C;
            pointer-events: none;
        }}
        .sdk-overlay-num {{ font-size: 76px; font-weight: 800; color: #FFFFFF; line-height: 1; }}
        .sdk-overlay-sub {{ font-size: 18px; font-weight: 600; color: #E2E8F0; margin-top: 8px; }}

        .sdk-stat {{
            background: #182038;
            border: 1px solid #2D395E;
            border-radius: 14px;
            padding: 11px 14px;
            margin-bottom: 10px;
        }}
        .sdk-stat-k {{ font-size: 12px; color: #94A3B8; font-weight: 600; }}
        .sdk-stat-v {{ font-size: 22px; color: #F8FAFC; font-weight: 800; font-variant-numeric: tabular-nums; }}
        .sdk-hint {{
            background: #141B30;
            border: 1px solid #283457;
            border-radius: 14px;
            padding: 11px 14px;
            font-size: 12px;
            color: #94A3B8;
            margin-top: 8px;
        }}
        .st-key-sdk_notes button {{ background: {notes_bg} !important; border: 1px solid {notes_bd} !important; border-radius: 12px !important; height: 44px !important; font-weight: 700 !important; }}
        .st-key-sdk_clear button {{ background: #182038 !important; border: 1px solid #334155 !important; border-radius: 12px !important; height: 44px !important; font-weight: 700 !important; }}
        .st-key-sdk_new button {{ background: #1E293B !important; border: 1px solid #475569 !important; border-radius: 12px !important; height: 46px !important; font-weight: 800 !important; }}
        {"".join(cell_css)}
        {"".join(pad_css)}
        {"".join(diff_css)}
        </style>
        """,
        unsafe_allow_html=True,
    )


# =====================================================================
# Rendering
# =====================================================================

def _cell_text(s: dict, r: int, c: int) -> str:
    val = s["board"][r][c]
    if val != 0:
        return str(val)
    marks = sorted(s["notes"][(r, c)])
    if not marks:
        return " "
    return "\n".join(
        " ".join(str(n) if n in marks else "·" for n in range(row_start, row_start + 3))
        for row_start in (1, 4, 7)
    )


@st.fragment(run_every=1)
def _countdown_overlay(slot) -> None:
    s = _state()
    left = _countdown_left(s)
    if left > 0:
        slot.markdown(
            f'<div class="sdk-overlay"><div class="sdk-overlay-num">{left}</div>'
            f'<div class="sdk-overlay-sub">Starting in</div></div>',
            unsafe_allow_html=True,
        )
    else:
        slot.empty()
        st.rerun(scope="fragment")


@st.fragment
def render_sudoku() -> None:
    s = _state()
    _tick_elapsed(s)
    counting = _countdown_left(s) > 0
    rem = _remaining_digits(s)

    _inject_styles(s, counting)
    st.markdown('<h1 class="sdk-title">Sudoku</h1>', unsafe_allow_html=True)

    board_col, side_col = st.columns([1.35, 1.0], gap="large", vertical_alignment="top")

    with board_col:
        st.markdown('<div class="sdk-board-stage">', unsafe_allow_html=True)
        overlay_slot = st.empty()
        if counting:
            _countdown_overlay(overlay_slot)
        with st.container(key="sdk_grid"):
            for r in range(9):
                for c in range(9):
                    with st.container(key=f"sdk_cell_{r}_{c}"):
                        if st.button(_cell_text(s, r, c), key=f"btn_{r}_{c}"):
                            _tick_elapsed(s)
                            s["selected"] = (r, c)
                            val = s["board"][r][c]
                            if val != 0:
                                s["highlight_num"] = val
                            st.rerun(scope="fragment")
        st.markdown("</div>", unsafe_allow_html=True)

    with side_col:
        d_cols = st.columns(3, gap="small")
        for i, level in enumerate(CLUES_BY_DIFFICULTY):
            with d_cols[i], st.container(key=f"sdk_diff_{level.lower()}"):
                if st.button(level, key=f"diff_{level}", use_container_width=True):
                    _new_game(level, countdown_seconds=3.0)
                    st.rerun(scope="fragment")

        t_col, m_col = st.columns(2, gap="small")
        with t_col:
            st.markdown(
                f'<div class="sdk-stat"><div class="sdk-stat-k">Time</div><div class="sdk-stat-v">{_format_time(s["elapsed"])}</div></div>',
                unsafe_allow_html=True,
            )
        with m_col:
            st.markdown(
                f'<div class="sdk-stat"><div class="sdk-stat-k">Mistakes</div><div class="sdk-stat-v">{s["mistakes"]}</div></div>',
                unsafe_allow_html=True,
            )

        for row_start in (1, 4, 7):
            p_cols = st.columns(3, gap="small")
            for idx, digit in enumerate(range(row_start, row_start + 3)):
                with p_cols[idx], st.container(key=f"sdk_pad_{digit}"):
                    if st.button(f"{digit}\n{rem[digit]}", key=f"pad_{digit}", use_container_width=True):
                        _enter_digit(s, digit)
                        st.rerun(scope="fragment")

        a_cols = st.columns(2, gap="small")
        with a_cols[0], st.container(key="sdk_notes"):
            label = "Notes ✓" if s["notes_mode"] else "Notes"
            if st.button(label, key="btn_notes", use_container_width=True):
                _tick_elapsed(s)
                s["notes_mode"] = not s["notes_mode"]
                st.rerun(scope="fragment")
        with a_cols[1], st.container(key="sdk_clear"):
            if st.button("Clear cell", key="btn_clear", use_container_width=True):
                _clear_selected(s)
                st.rerun(scope="fragment")

        with st.container(key="sdk_new"):
            if st.button("New game", key="btn_new", use_container_width=True):
                _new_game(s["difficulty"], countdown_seconds=3.0)
                st.rerun(scope="fragment")

        st.markdown(
            '<div class="sdk-hint">Click a cell, then pick a digit or toggle Notes.</div>',
            unsafe_allow_html=True,
        )

        if s["status"] == "won":
            st.success(f"Solved in {_format_time(s['elapsed'])}!")
        elif s["status"] == "lost":
            st.error("Out of mistakes — start a new game to try again.")

    st.markdown('<div class="sdk-footer">Fill every row, column, and 3x3 box with numbers 1-9.</div>', unsafe_allow_html=True)


render_sudoku()
