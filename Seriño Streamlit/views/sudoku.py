"""Indigo Hour — Streamlit Sudoku view matching the dark indigo poster layout."""

from __future__ import annotations

import random
import time
import streamlit as st

from core.ui import setup_page


setup_page(
    "sudoku",
    "Indigo Hour",
    "Dark indigo Sudoku board with 3x3 block borders, notes mode, mistakes counter, and timer.",
    "🧩",
)


# ============================================================
# PUZZLE GENERATION (BACKTRACKING SOLVER + UNIQUE-ISH SEEDED BOARDS)
# ============================================================

DIFFICULTY_CLUES = {
    "EASY": 42,
    "MEDIUM": 34,
    "HARD": 28,
}


def _find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def _is_valid(board: list[list[int]], row: int, col: int, val: int) -> bool:
    if any(board[row][c] == val for c in range(9)):
        return False
    if any(board[r][col] == val for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == val:
                return False
    return True


def _solve_board(
    board: list[list[int]],
    shuffle: bool = False,
    rng: random.Random | None = None,
) -> bool:
    empty = _find_empty(board)
    if empty is None:
        return True
    r, c = empty
    candidates = list(range(1, 10))
    if shuffle:
        (rng or random).shuffle(candidates)
    for val in candidates:
        if _is_valid(board, r, c, val):
            board[r][c] = val
            if _solve_board(board, shuffle=shuffle, rng=rng):
                return True
            board[r][c] = 0
    return False


def _generate_puzzle(
    difficulty: str = "HARD",
    seed: int | None = None,
) -> tuple[list[list[int]], list[list[int]]]:
    rng = random.Random(seed)
    solution = [[0] * 9 for _ in range(9)]
    _solve_board(solution, shuffle=True, rng=rng)

    puzzle = [row[:] for row in solution]
    target_clues = DIFFICULTY_CLUES.get(difficulty.upper(), 28)
    cells = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(cells)

    removals = 81 - target_clues
    for r, c in cells:
        if removals <= 0:
            break
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        test = [row[:] for row in puzzle]
        if _solve_board(test):
            removals -= 1
        else:
            puzzle[r][c] = backup

    return puzzle, solution


# ============================================================
# SESSION STATE
# ============================================================

def _init_game(difficulty: str = "HARD"):
    seed = random.SystemRandom().randrange(1, 10**9)
    puzzle, solution = _generate_puzzle(difficulty=difficulty, seed=seed)
    st.session_state.sdk_difficulty = difficulty.upper()
    st.session_state.sdk_givens = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_board = [row[:] for row in puzzle]
    st.session_state.sdk_notes = {
        f"{r}_{c}": set()
        for r in range(9)
        for c in range(9)
    }
    st.session_state.sdk_history = []
    st.session_state.sdk_selected = (0, 0)
    st.session_state.sdk_active_num = 5
    st.session_state.sdk_notes_mode = False
    st.session_state.sdk_mistakes = 0
    st.session_state.sdk_max_mistakes = 3
    st.session_state.sdk_elapsed = 0
    st.session_state.sdk_last_tick = time.monotonic()
    st.session_state.sdk_status = "playing"


if (
    "sdk_board" not in st.session_state
    or "sdk_history" not in st.session_state
    or "sdk_notes" not in st.session_state
    or "sdk_solution" not in st.session_state
    or "sdk_givens" not in st.session_state
):
    _init_game("HARD")


def _sync_timer():
    if st.session_state.get("sdk_status", "playing") == "playing":
        now = time.monotonic()
        last = st.session_state.get("sdk_last_tick", now)
        st.session_state.sdk_elapsed = st.session_state.get("sdk_elapsed", 0) + max(0, int(now - last))
        st.session_state.sdk_last_tick = now


def _format_timer(seconds: int) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins:02d}:{secs:02d}"


def _snapshot_state() -> dict:
    return {
        "board": [row[:] for row in st.session_state.sdk_board],
        "notes": {k: set(v) for k, v in st.session_state.setdefault("sdk_notes", {}).items()},
        "mistakes": st.session_state.get("sdk_mistakes", 0),
        "status": st.session_state.get("sdk_status", "playing"),
    }


def _push_history():
    history = st.session_state.setdefault("sdk_history", [])
    history.append(_snapshot_state())
    if len(history) > 60:
        del history[0]


def _undo_move():
    _sync_timer()
    history = st.session_state.setdefault("sdk_history", [])
    if not history:
        return
    snap = history.pop()
    st.session_state.sdk_board = snap["board"]
    st.session_state.sdk_notes = snap["notes"]
    st.session_state.sdk_mistakes = snap["mistakes"]
    st.session_state.sdk_status = snap["status"]


def _erase_cell():
    _sync_timer()
    if st.session_state.get("sdk_status", "playing") != "playing":
        return
    r, c = st.session_state.get("sdk_selected", (0, 0))
    if st.session_state.sdk_givens[r][c] != 0:
        return
    key = f"{r}_{c}"
    notes = st.session_state.setdefault("sdk_notes", {})
    if st.session_state.sdk_board[r][c] == 0 and not notes.get(key):
        return
    _push_history()
    st.session_state.sdk_board[r][c] = 0
    notes[key] = set()


def _clear_related_notes(row: int, col: int, num: int):
    notes = st.session_state.setdefault("sdk_notes", {})
    for i in range(9):
        notes.setdefault(f"{row}_{i}", set()).discard(num)
        notes.setdefault(f"{i}_{col}", set()).discard(num)
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            notes.setdefault(f"{r}_{c}", set()).discard(num)


def _apply_number(num: int):
    _sync_timer()
    st.session_state.sdk_active_num = num
    if st.session_state.get("sdk_status", "playing") != "playing":
        return

    r, c = st.session_state.get("sdk_selected", (0, 0))
    givens = st.session_state.sdk_givens
    solution = st.session_state.sdk_solution
    board = st.session_state.sdk_board
    notes = st.session_state.setdefault("sdk_notes", {})
    notes_key = f"{r}_{c}"

    if givens[r][c] != 0:
        return

    if st.session_state.get("sdk_notes_mode", False):
        if board[r][c] != 0:
            return
        _push_history()
        cell_notes = notes.setdefault(notes_key, set())
        if num in cell_notes:
            cell_notes.remove(num)
        else:
            cell_notes.add(num)
        return

    if board[r][c] == solution[r][c] and board[r][c] != 0:
        return

    _push_history()
    if solution[r][c] == num:
        board[r][c] = num
        notes[notes_key] = set()
        _clear_related_notes(r, c, num)
        if all(board[rr][cc] == solution[rr][cc] for rr in range(9) for cc in range(9)):
            st.session_state.sdk_status = "won"
    else:
        st.session_state.sdk_mistakes = st.session_state.get("sdk_mistakes", 0) + 1
        if st.session_state.sdk_mistakes >= st.session_state.get("sdk_max_mistakes", 3):
            st.session_state.sdk_status = "lost"


def _remaining_counts() -> dict[int, int]:
    board = st.session_state.sdk_board
    solution = st.session_state.sdk_solution
    counts = {n: 9 for n in range(1, 10)}
    for r in range(9):
        for c in range(9):
            val = board[r][c]
            if val != 0 and val == solution[r][c]:
                counts[val] = max(0, counts[val] - 1)
    return counts


# ============================================================
# STYLING (INDIGO HOUR POSTER CARD)
# ============================================================

@st.cache_data(show_spinner=False)
def _base_indigo_css() -> str:
    return """
    <style>
    .stApp {
        background: radial-gradient(circle at 50% 0%, #171F3A 0%, #0C101E 68%);
    }
    .block-container {
        max-width: 1000px !important;
        padding-top: 1.6rem !important;
        padding-bottom: 2rem !important;
    }
    .sdk-shell {
        background: linear-gradient(180deg, #161C33 0%, #111629 100%);
        border: 1px solid #263056;
        border-radius: 26px;
        padding: 30px 32px 34px 32px;
        box-shadow:
            0 28px 70px rgba(0, 0, 0, 0.55),
            inset 0 1px 0 rgba(255, 255, 255, 0.05);
    }
    .sdk-header-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 16px;
        margin-bottom: 20px;
    }
    .sdk-title {
        font-size: 36px;
        font-weight: 800;
        color: #F5F7FF;
        letter-spacing: -0.025em;
        margin: 0;
        line-height: 1.05;
    }
    .sdk-progress-pill {
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #C7D2FE;
        background: rgba(93, 101, 145, 0.22);
        border: 1px solid rgba(148, 163, 184, 0.24);
        border-radius: 999px;
        padding: 6px 12px;
        white-space: nowrap;
    }
    .sdk-panel {
        background: linear-gradient(180deg, #1E2644 0%, #181F38 100%);
        border: 1px solid #2C3761;
        border-radius: 20px;
        padding: 20px 20px 22px 20px;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.04);
    }
    .sdk-meta-row {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        margin-bottom: 4px;
    }
    .sdk-diff {
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 0.1em;
        color: #A5B4FC;
        text-transform: uppercase;
    }
    .sdk-timer {
        font-size: 24px;
        font-weight: 800;
        color: #F8FAFC;
        font-variant-numeric: tabular-nums;
    }
    .sdk-mistakes-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 16px;
    }
    .sdk-mistakes {
        font-size: 16px;
        font-weight: 500;
        color: #C3CEE8;
    }
    .sdk-pips {
        display: inline-flex;
        gap: 6px;
        align-items: center;
    }
    .sdk-pip {
        width: 9px;
        height: 9px;
        border-radius: 999px;
        background: #333F6B;
        border: 1px solid #4E5D94;
    }
    .sdk-pip--used {
        background: #F43F5E;
        border-color: #FDA4AF;
        box-shadow: 0 0 8px rgba(244, 63, 94, 0.55);
    }
    .sdk-grid-frame {
        position: relative;
        border-radius: 10px;
        overflow: hidden;
        border: 3px solid #C7D2FE;
        box-shadow: 0 14px 34px rgba(0, 0, 0, 0.45);
    }
    /* Continuous 3x3 major grid lines across all 9 rows */
    .sdk-grid-frame::before {
        content: "";
        position: absolute;
        inset: 0;
        pointer-events: none;
        z-index: 6;
        background:
            linear-gradient(
                to right,
                transparent calc(33.3333% - 1.5px),
                #D8E0FF calc(33.3333% - 1.5px),
                #D8E0FF calc(33.3333% + 1.5px),
                transparent calc(33.3333% + 1.5px),
                transparent calc(66.6666% - 1.5px),
                #D8E0FF calc(66.6666% - 1.5px),
                #D8E0FF calc(66.6666% + 1.5px),
                transparent calc(66.6666% + 1.5px)
            ),
            linear-gradient(
                to bottom,
                transparent calc(33.3333% - 1.5px),
                #D8E0FF calc(33.3333% - 1.5px),
                #D8E0FF calc(33.3333% + 1.5px),
                transparent calc(33.3333% + 1.5px),
                transparent calc(66.6666% - 1.5px),
                #D8E0FF calc(66.6666% - 1.5px),
                #D8E0FF calc(66.6666% + 1.5px),
                transparent calc(66.6666% + 1.5px)
            );
    }
    .sdk-grid-wrap [data-testid='stHorizontalBlock'] {
        gap: 0 !important;
        margin-bottom: 0 !important;
    }
    .sdk-grid-wrap [data-testid='stColumn'] {
        padding: 0 !important;
    }
    .sdk-pad-wrap [data-testid='stHorizontalBlock'] {
        gap: 10px !important;
        margin-bottom: 10px !important;
    }
    .sdk-pad-wrap [data-testid='stColumn'] {
        padding: 0 !important;
    }
    .sdk-actions-wrap [data-testid='stHorizontalBlock'] {
        gap: 10px !important;
        margin-top: 4px !important;
        margin-bottom: 8px !important;
    }
    .sdk-actions-wrap [data-testid='stColumn'] {
        padding: 0 !important;
    }
    .sdk-diff-wrap [data-testid='stHorizontalBlock'] {
        gap: 8px !important;
        margin-top: 10px !important;
    }
    .sdk-diff-wrap [data-testid='stColumn'] {
        padding: 0 !important;
    }
    .sdk-banner {
        margin-top: 12px;
        padding: 11px 14px;
        border-radius: 12px;
        font-size: 13.5px;
        font-weight: 600;
        text-align: center;
    }
    .sdk-banner--won {
        background: rgba(16, 185, 129, 0.16);
        border: 1px solid rgba(52, 211, 153, 0.45);
        color: #A7F3D0;
    }
    .sdk-banner--lost {
        background: rgba(244, 63, 94, 0.16);
        border: 1px solid rgba(251, 113, 133, 0.45);
        color: #FECDD3;
    }
    </style>
    """


def _inject_indigo_css(selected: tuple[int, int], active_num: int, notes_mode: bool):
    st.markdown(_base_indigo_css(), unsafe_allow_html=True)

    sel_r, sel_c = selected
    givens = st.session_state.sdk_givens
    board = st.session_state.sdk_board
    solution = st.session_state.sdk_solution
    notes_map = st.session_state.setdefault("sdk_notes", {})

    cell_rules: list[str] = []
    for r in range(9):
        for c in range(9):
            key = f"sdk_c_{r}_{c}"
            val = board[r][c]
            has_notes = (val == 0 and bool(notes_map.get(f"{r}_{c}")))
            is_given = givens[r][c] != 0
            is_selected = (r == sel_r and c == sel_c)
            same_box = (r // 3 == sel_r // 3) and (c // 3 == sel_c // 3)
            same_line = (r == sel_r) or (c == sel_c)
            matches_active = (val != 0 and val == active_num)

            if is_selected:
                bg = "#646EA3"
                fg = "#FFFFFF"
                fw = "800"
            elif matches_active:
                bg = "#475284"
                fg = "#FFFFFF"
                fw = "700"
            elif same_box or same_line:
                bg = "#2B345B"
                fg = "#F1F5FF" if is_given else "#D2DCFA"
                fw = "700" if is_given else "500"
            elif is_given:
                bg = "#343F6B"
                fg = "#EDF2FF"
                fw = "700"
            else:
                bg = "#1C2341"
                fg = "#C6D1EE"
                fw = "500"

            if val != 0 and val != solution[r][c]:
                bg = "#6E263A"
                fg = "#FFE4E6"

            # Uniform 1px inner cell grid; major 3x3 lines come from .sdk-grid-frame::before
            border_top = "1px solid #4A5785" if r > 0 else "none"
            border_left = "1px solid #4A5785" if c > 0 else "none"

            font_size = "10.5px" if has_notes else "21px"
            line_height = "1.08" if has_notes else "1.0"

            cell_rules.append(
                f".st-key-{key} [data-testid='stButton'] button{{"
                f"background:{bg} !important;color:{fg} !important;font-weight:{fw} !important;"
                f"border-top:{border_top} !important;border-left:{border_left} !important;"
                f"border-right:none !important;border-bottom:none !important;"
                f"border-radius:0 !important;height:54px !important;min-height:54px !important;"
                f"padding:0 !important;margin:0 !important;box-shadow:none !important;"
                f"transition:background 0.12s ease !important;}}"
                f".st-key-{key} [data-testid='stButton'] button:hover{{"
                f"filter:brightness(1.12);z-index:2;}}"
                f".st-key-{key} [data-testid='stButton'] button p{{"
                f"font-size:{font_size} !important;line-height:{line_height} !important;"
                f"margin:0 !important;white-space:pre-line !important;"
                f"font-variant-numeric:tabular-nums !important;}}"
            )

    remaining = _remaining_counts()
    pad_rules: list[str] = []
    for n in range(1, 10):
        k = f"sdk_n_{n}"
        done = remaining[n] == 0
        if n == active_num:
            bg, fg, border = "#5D6591", "#FFFFFF", "1px solid #8A95C9"
        elif done:
            bg, fg, border = "#141930", "#5B658E", "1px solid #222B4D"
        else:
            bg, fg, border = "#151B33", "#E6ECFA", "1px solid #283259"
        pad_rules.append(
            f".st-key-{k} [data-testid='stButton'] button{{"
            f"background:{bg} !important;color:{fg} !important;border:{border} !important;"
            f"border-radius:12px !important;height:56px !important;min-height:56px !important;"
            f"padding:4px 2px !important;transition:transform 0.1s ease,background 0.12s ease !important;}}"
            f".st-key-{k} [data-testid='stButton'] button:hover{{"
            f"transform:translateY(-1px);}}"
            f".st-key-{k} [data-testid='stButton'] button p{{"
            f"font-size:19px !important;font-weight:700 !important;line-height:1.05 !important;"
            f"white-space:pre-line !important;margin:0 !important;}}"
        )

    notes_bg = "#5D6591" if notes_mode else "#293152"
    notes_border = "#8A95C9" if notes_mode else "#3C4673"

    diff_rules: list[str] = []
    current_diff = st.session_state.get("sdk_difficulty", "HARD")
    for d in DIFFICULTY_CLUES:
        k = f"sdk_diff_{d.lower()}"
        if d == current_diff:
            bg, fg, border = "#3A446E", "#FFFFFF", "1px solid #6E7BB0"
        else:
            bg, fg, border = "#151B33", "#9AA7CC", "1px solid #252F52"
        diff_rules.append(
            f".st-key-{k} [data-testid='stButton'] button{{"
            f"background:{bg} !important;color:{fg} !important;border:{border} !important;"
            f"border-radius:10px !important;height:34px !important;min-height:34px !important;"
            f"font-size:11px !important;font-weight:700 !important;letter-spacing:0.06em !important;}}"
        )

    st.markdown(
        f"<style>"
        f".st-key-sdk_notes_btn [data-testid='stButton'] button{{"
        f"background:{notes_bg} !important;color:#F8FAFC !important;border:1px solid {notes_border} !important;"
        f"border-radius:13px !important;height:48px !important;min-height:48px !important;"
        f"font-size:15px !important;font-weight:700 !important;}}"
        f".st-key-sdk_new_btn [data-testid='stButton'] button{{"
        f"background:#2C3559 !important;color:#F8FAFC !important;border:1px solid #3F4B7A !important;"
        f"border-radius:13px !important;height:48px !important;min-height:48px !important;"
        f"font-size:15px !important;font-weight:700 !important;}}"
        f".st-key-sdk_undo_btn [data-testid='stButton'] button,"
        f".st-key-sdk_erase_btn [data-testid='stButton'] button{{"
        f"background:#171E38 !important;color:#CFD8F2 !important;border:1px solid #2A345C !important;"
        f"border-radius:11px !important;height:38px !important;min-height:38px !important;"
        f"font-size:13px !important;font-weight:600 !important;}}"
        f"{''.join(cell_rules)}"
        f"{''.join(pad_rules)}"
        f"{''.join(diff_rules)}"
        f"</style>",
        unsafe_allow_html=True,
    )


# ============================================================
# RENDER
# ============================================================

def _cell_label(r: int, c: int) -> str:
    val = st.session_state.sdk_board[r][c]
    if val != 0:
        return str(val)
    marks = sorted(st.session_state.setdefault("sdk_notes", {}).get(f"{r}_{c}", set()))
    if not marks:
        return " "
    rows = []
    for i in range(0, 9, 3):
        chunk = [str(n) if n in marks else "·" for n in range(i + 1, i + 4)]
        rows.append(" ".join(chunk))
    return "\n".join(rows)


def _pad_label(num: int, remaining: int) -> str:
    if remaining == 0:
        return f"{num}\n·"
    return f"{num}"


def render_sudoku():
    _sync_timer()

    selected = st.session_state.get("sdk_selected", (0, 0))
    active_num = st.session_state.get("sdk_active_num", 5)
    notes_mode = st.session_state.get("sdk_notes_mode", False)
    difficulty = st.session_state.get("sdk_difficulty", "HARD")
    mistakes = st.session_state.get("sdk_mistakes", 0)
    max_mistakes = st.session_state.get("sdk_max_mistakes", 3)
    elapsed = st.session_state.get("sdk_elapsed", 0)
    history = st.session_state.setdefault("sdk_history", [])
    remaining = _remaining_counts()
    solved_cells = sum(
        1
        for r in range(9)
        for c in range(9)
        if st.session_state.sdk_board[r][c] == st.session_state.sdk_solution[r][c]
    )

    _inject_indigo_css(selected, active_num, notes_mode)

    st.markdown('<div class="sdk-shell">', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="sdk-header-bar">
            <h1 class="sdk-title">Indigo Hour</h1>
            <span class="sdk-progress-pill">{solved_cells} / 81</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    board_col, side_col = st.columns([1.18, 1.0], gap="large", vertical_alignment="top")

    with board_col:
        st.markdown('<div class="sdk-grid-frame"><div class="sdk-grid-wrap">', unsafe_allow_html=True)
        for r in range(9):
            cols = st.columns(9, gap="small")
            for c in range(9):
                with cols[c]:
                    with st.container(key=f"sdk_c_{r}_{c}"):
                        if st.button(
                            _cell_label(r, c),
                            key=f"btn_sdk_{r}_{c}",
                            use_container_width=True,
                        ):
                            st.session_state.sdk_selected = (r, c)
                            val = st.session_state.sdk_board[r][c]
                            if val != 0:
                                st.session_state.sdk_active_num = val
                            st.rerun()
        st.markdown("</div></div>", unsafe_allow_html=True)

    with side_col:
        st.markdown('<div class="sdk-panel">', unsafe_allow_html=True)
        pips = "".join(
            f'<span class="sdk-pip {"sdk-pip--used" if i < mistakes else ""}"></span>'
            for i in range(max_mistakes)
        )
        st.markdown(
            f"""
            <div class="sdk-meta-row">
                <span class="sdk-diff">{difficulty}</span>
                <span class="sdk-timer">{_format_timer(elapsed)}</span>
            </div>
            <div class="sdk-mistakes-row">
                <span class="sdk-mistakes">Mistakes {mistakes} / {max_mistakes}</span>
                <span class="sdk-pips">{pips}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sdk-pad-wrap">', unsafe_allow_html=True)
        for row_idx in range(3):
            pad_cols = st.columns(3, gap="small")
            for col_idx in range(3):
                num = row_idx * 3 + col_idx + 1
                with pad_cols[col_idx]:
                    with st.container(key=f"sdk_n_{num}"):
                        if st.button(
                            _pad_label(num, remaining[num]),
                            key=f"pad_sdk_{num}",
                            use_container_width=True,
                        ):
                            _apply_number(num)
                            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="sdk-actions-wrap">', unsafe_allow_html=True)
        act_left, act_right = st.columns(2, gap="small")
        with act_left:
            with st.container(key="sdk_notes_btn"):
                notes_label = "Notes · ON" if notes_mode else "Notes"
                if st.button(notes_label, key="btn_sdk_notes", use_container_width=True):
                    st.session_state.sdk_notes_mode = not notes_mode
                    st.rerun()
        with act_right:
            with st.container(key="sdk_new_btn"):
                if st.button("New game", key="btn_sdk_new", use_container_width=True):
                    _init_game(difficulty)
                    st.rerun()

        util_left, util_right = st.columns(2, gap="small")
        with util_left:
            with st.container(key="sdk_undo_btn"):
                if st.button(
                    "Undo",
                    key="btn_sdk_undo",
                    use_container_width=True,
                    disabled=not history,
                ):
                    _undo_move()
                    st.rerun()
        with util_right:
            with st.container(key="sdk_erase_btn"):
                if st.button("Erase", key="btn_sdk_erase", use_container_width=True):
                    _erase_cell()
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="sdk-diff-wrap">', unsafe_allow_html=True)
        diff_cols = st.columns(3, gap="small")
        for idx, level in enumerate(DIFFICULTY_CLUES):
            with diff_cols[idx]:
                with st.container(key=f"sdk_diff_{level.lower()}"):
                    if st.button(level, key=f"btn_sdk_diff_{level}", use_container_width=True):
                        _init_game(level)
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        status = st.session_state.get("sdk_status", "playing")
        if status == "won":
            st.markdown(
                f'<div class="sdk-banner sdk-banner--won">Solved in {_format_timer(elapsed)}</div>',
                unsafe_allow_html=True,
            )
        elif status == "lost":
            st.markdown(
                '<div class="sdk-banner sdk-banner--lost">Out of mistakes — start a new game</div>',
                unsafe_allow_html=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


render_sudoku()
