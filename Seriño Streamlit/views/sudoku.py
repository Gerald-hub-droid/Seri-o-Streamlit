import random
import time
from typing import Dict, List, Optional, Set, Tuple

import streamlit as st

Board = List[List[int]]

# Starter puzzle matching the uploaded Sudoku layout (0 = empty)
LIGHT_PUZZLE: Board = [
    [0, 7, 0, 0, 9, 0, 0, 8, 0],
    [0, 2, 4, 8, 3, 0, 5, 7, 6],
    [0, 0, 1, 7, 5, 6, 0, 2, 0],
    [4, 0, 7, 0, 1, 2, 0, 5, 0],
    [6, 0, 0, 0, 0, 7, 0, 0, 2],
    [1, 0, 0, 5, 6, 8, 4, 0, 0],
    [0, 0, 9, 6, 0, 3, 7, 0, 5],
    [7, 0, 5, 1, 0, 9, 0, 0, 3],
    [0, 6, 3, 4, 0, 5, 2, 0, 9],
]

LIGHT_USER_ENTRIES: Dict[Tuple[int, int], int] = {
    (0, 2): 6,
    (3, 6): 6,
    (6, 1): 1,
    (7, 6): 8,
    (7, 7): 6,
}

DIFFICULTY_CLUES = {
    "Easy": 44,
    "Medium": 35,
    "Hard": 28,
}


def find_empty(board: Board) -> Optional[Tuple[int, int]]:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def is_valid(board: Board, row: int, col: int, num: int) -> bool:
    if any(board[row][c] == num for c in range(9)):
        return False
    if any(board[r][col] == num for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == num:
                return False
    return True


def solve_board(board: Board) -> bool:
    empty = find_empty(board)
    if not empty:
        return True
    r, c = empty
    for num in range(1, 10):
        if is_valid(board, r, c, num):
            board[r][c] = num
            if solve_board(board):
                return True
            board[r][c] = 0
    return False


def generate_puzzle(difficulty: str) -> Tuple[Board, Board]:
    solution: Board = [[0] * 9 for _ in range(9)]

    def fill(board: Board) -> bool:
        empty = find_empty(board)
        if not empty:
            return True
        r, c = empty
        nums = list(range(1, 10))
        random.shuffle(nums)
        for num in nums:
            if is_valid(board, r, c, num):
                board[r][c] = num
                if fill(board):
                    return True
                board[r][c] = 0
        return False

    fill(solution)
    puzzle = [row[:] for row in solution]

    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    removals = 81 - DIFFICULTY_CLUES.get(difficulty, 44)

    for r, c in cells:
        if removals <= 0:
            break
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        test_board = [row[:] for row in puzzle]
        if solve_board(test_board):
            removals -= 1
        else:
            puzzle[r][c] = backup

    return puzzle, solution


def init_state(use_reference: bool = False, difficulty: Optional[str] = None) -> None:
    lvl = difficulty or st.session_state.get("difficulty", "Easy")
    if use_reference:
        given_board = [row[:] for row in LIGHT_PUZZLE]
        board = [row[:] for row in LIGHT_PUZZLE]
        for (r, c), v in LIGHT_USER_ENTRIES.items():
            board[r][c] = v
        solution = [row[:] for row in board]
        if not solve_board(solution):
            board, solution = generate_puzzle(lvl)
            given_board = [row[:] for row in board]
        user_cells = [list(rc) for rc in LIGHT_USER_ENTRIES.keys()]
    else:
        board, solution = generate_puzzle(lvl)
        given_board = [row[:] for row in board]
        user_cells = []

    st.session_state.difficulty = lvl
    st.session_state.board = board
    st.session_state.solution = solution
    st.session_state.given = [[val != 0 for val in row] for row in given_board]
    st.session_state.user_cells = user_cells
    st.session_state.notes = {}
    st.session_state.errors = []
    st.session_state.selected = (6, 4)
    st.session_state.notes_mode = False
    st.session_state.mistakes = 0
    st.session_state.start_time = time.time() - (95 if use_reference else 0)
    st.session_state.elapsed_frozen = None
    st.session_state.solved = False


def _ensure_state() -> None:
    if "board" not in st.session_state:
        init_state(use_reference=True, difficulty="Easy")
        return

    board = st.session_state.board
    defaults = {
        "difficulty": "Easy",
        "solution": [row[:] for row in board],
        "given": [[val != 0 for val in row] for row in board],
        "user_cells": [],
        "notes": {},
        "errors": [],
        "selected": (6, 4),
        "notes_mode": False,
        "mistakes": 0,
        "start_time": time.time(),
        "elapsed_frozen": None,
        "solved": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    sel = st.session_state.get("selected", (6, 4))
    if not (isinstance(sel, (list, tuple)) and len(sel) == 2):
        st.session_state.selected = (6, 4)
    else:
        st.session_state.selected = (int(sel[0]), int(sel[1]))


def _get_user_cells() -> Set[Tuple[int, int]]:
    raw = st.session_state.get("user_cells", [])
    result: Set[Tuple[int, int]] = set()
    for rc in raw:
        if isinstance(rc, (list, tuple)) and len(rc) == 2:
            result.add((int(rc[0]), int(rc[1])))
    return result


def _set_user_cells(cells: Set[Tuple[int, int]]) -> None:
    st.session_state.user_cells = [list(rc) for rc in sorted(cells)]


def enter_number(num: int) -> None:
    if st.session_state.get("solved", False):
        return
    r, c = st.session_state.selected
    given = st.session_state.get("given", [])
    if r < len(given) and c < len(given[r]) and given[r][c]:
        return

    key = f"{r},{c}"
    user_cells = _get_user_cells()
    errors = list(st.session_state.get("errors", []))
    notes = dict(st.session_state.get("notes", {}))

    if st.session_state.get("notes_mode", False):
        st.session_state.board[r][c] = 0
        user_cells.discard((r, c))
        _set_user_cells(user_cells)
        if key in errors:
            errors.remove(key)
        st.session_state.errors = errors

        cell_notes: Set[int] = set(notes.get(key, []))
        if num in cell_notes:
            cell_notes.remove(num)
        else:
            cell_notes.add(num)
        if cell_notes:
            notes[key] = sorted(cell_notes)
        else:
            notes.pop(key, None)
        st.session_state.notes = notes
        return

    notes.pop(key, None)
    st.session_state.notes = notes
    st.session_state.board[r][c] = num
    user_cells.add((r, c))
    _set_user_cells(user_cells)

    solution = st.session_state.get("solution", st.session_state.board)
    if solution[r][c] == num:
        if key in errors:
            errors.remove(key)
    else:
        if key not in errors:
            errors.append(key)
        st.session_state.mistakes = int(st.session_state.get("mistakes", 0)) + 1
    st.session_state.errors = errors

    if not errors and all(
        st.session_state.board[rr][cc] == solution[rr][cc]
        for rr in range(9)
        for cc in range(9)
    ):
        st.session_state.solved = True
        start_time = float(st.session_state.get("start_time", time.time()))
        st.session_state.elapsed_frozen = int(time.time() - start_time)


def clear_cell() -> None:
    if st.session_state.get("solved", False):
        return
    r, c = st.session_state.selected
    given = st.session_state.get("given", [])
    if r < len(given) and c < len(given[r]) and given[r][c]:
        return

    key = f"{r},{c}"
    st.session_state.board[r][c] = 0

    user_cells = _get_user_cells()
    user_cells.discard((r, c))
    _set_user_cells(user_cells)

    errors = list(st.session_state.get("errors", []))
    if key in errors:
        errors.remove(key)
    st.session_state.errors = errors

    notes = dict(st.session_state.get("notes", {}))
    notes.pop(key, None)
    st.session_state.notes = notes


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp, [data-testid="stAppViewContainer"] {
            background-color: #F8FAFC !important;
            color: #0F172A !important;
        }
        [data-testid="stHeader"], [data-testid="stToolbar"] {
            background: transparent !important;
        }
        .block-container {
            max-width: 980px !important;
            padding-top: 1.5rem !important;
            padding-bottom: 1.5rem !important;
        }
        .sudoku-title {
            text-align: center;
            font-size: 2.05rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0 0 1.25rem 0;
            letter-spacing: -0.02em;
        }
        .sudoku-footer {
            text-align: center;
            color: #64748B;
            font-size: 0.92rem;
            margin-top: 1.35rem;
        }

        /* Board shell with visible gridlines */
        .board-wrap {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 6px;
            box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06);
        }
        .board-wrap [data-testid="stHorizontalBlock"] {
            gap: 0 !important;
            margin: 0 !important;
        }
        .board-wrap [data-testid="stColumn"] {
            padding: 0 !important;
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }
        .board-wrap .stButton {
            margin: 0 !important;
        }
        .board-wrap .stButton > button {
            width: 100% !important;
            height: 58px !important;
            min-height: 58px !important;
            border-radius: 0 !important;
            border: 1px solid #CBD5E1 !important;
            font-size: 1.8rem !important;
            font-weight: 600 !important;
            padding: 0 !important;
            margin: 0 !important;
            box-shadow: none !important;
            transition: none !important;
        }

        /* Right panel cards */
        .stat-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 12px 16px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .stat-label {
            font-size: 0.85rem;
            color: #64748B;
            margin-bottom: 2px;
        }
        .stat-value {
            font-size: 1.55rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.15;
            font-variant-numeric: tabular-nums;
        }

        /* Keypad cards */
        .pad-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            text-align: center;
            padding: 8px 4px;
            margin-bottom: 8px;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .pad-card.done {
            background: #F1F5F9;
            color: #94A3B8;
        }
        .pad-num {
            font-size: 1.1rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.2;
        }
        .pad-rem {
            font-size: 0.78rem;
            color: #64748B;
            line-height: 1.2;
        }
        .pad-wrap .stButton {
            margin-top: -58px !important;
            margin-bottom: 8px !important;
        }
        .pad-wrap .stButton > button {
            height: 56px !important;
            opacity: 0 !important;
            cursor: pointer !important;
        }

        /* Controls */
        .panel-controls .stButton > button {
            border-radius: 12px !important;
            border: 1px solid #E2E8F0 !important;
            background-color: #FFFFFF !important;
            color: #0F172A !important;
            font-weight: 700 !important;
            height: 46px !important;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03) !important;
        }
        .panel-controls .stButton > button:hover {
            background-color: #F8FAFC !important;
            border-color: #CBD5E1 !important;
        }
        .panel-controls .stButton > button[kind="primary"] {
            background-color: #2563EB !important;
            border-color: #2563EB !important;
            color: #FFFFFF !important;
        }
        .panel-controls .stButton > button[kind="primary"]:hover {
            background-color: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
        }
        .panel-controls .stButton > button:disabled {
            background-color: #F8FAFC !important;
            color: #CBD5E1 !important;
            border-color: #E2E8F0 !important;
        }
        .hint-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 12px 14px;
            color: #64748B;
            font-size: 0.85rem;
            line-height: 1.45;
            margin-top: 8px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    inject_css()
    _ensure_state()

    st.markdown('<div class="sudoku-title">Sudoku</div>', unsafe_allow_html=True)

    board_col, panel_col = st.columns([1.58, 1.0], gap="large")

    sel_r, sel_c = st.session_state.selected
    given = st.session_state.get("given", [[False] * 9 for _ in range(9)])
    notes_map = st.session_state.get("notes", {})
    errors: Set[str] = set(st.session_state.get("errors", []))
    user_cells: Set[Tuple[int, int]] = _get_user_cells()

    # ---------------- LEFT: 9x9 LIGHT BOARD ----------------
    with board_col:
        sel_val = st.session_state.board[sel_r][sel_c]

        st.markdown('<div class="board-wrap">', unsafe_allow_html=True)
        for r in range(9):
            row_cols = st.columns(9)
            for c in range(9):
                val = st.session_state.board[r][c]
                key = f"{r},{c}"
                is_selected = (r, c) == (sel_r, sel_c)
                is_given = r < len(given) and c < len(given[r]) and given[r][c]
                is_user = (r, c) in user_cells
                is_error = key in errors
                is_same = sel_val != 0 and val == sel_val
                is_peer = (
                    r == sel_r
                    or c == sel_c
                    or (r // 3 == sel_r // 3 and c // 3 == sel_c // 3)
                )

                if is_selected:
                    bg = "#FFFFFF"
                elif is_same:
                    bg = "#E0E7FF"
                elif is_peer:
                    bg = "#F8FAFC"
                elif is_given:
                    bg = "#F1F5F9"
                else:
                    bg = "#FFFFFF"

                if is_error:
                    fg = "#DC2626"
                elif is_user:
                    fg = "#2563EB"
                else:
                    fg = "#0F172A"

                notes = notes_map.get(key, [])
                label = str(val) if val != 0 else ("•" if notes else " ")

                border_r = "border-right: 2.5px solid #475569 !important;" if c in (2, 5) else ""
                border_b = "border-bottom: 2.5px solid #475569 !important;" if r in (2, 5) else ""
                sel_border = (
                    "border: 2.5px solid #2563EB !important; z-index: 2;"
                    if is_selected
                    else ""
                )

                cell_key = f"light-cell-{r}-{c}"
                st.markdown(
                    f"""
                    <style>
                    .st-key-{cell_key} button {{
                        background-color: {bg} !important;
                        color: {fg} !important;
                        {border_r}
                        {border_b}
                        {sel_border}
                    }}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                with row_cols[c]:
                    if st.button(label, key=cell_key, use_container_width=True):
                        st.session_state.selected = (r, c)
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        sel_notes = notes_map.get(f"{sel_r},{sel_c}")
        if sel_notes:
            st.caption(f"Notes at ({sel_r + 1}, {sel_c + 1}): {', '.join(map(str, sel_notes))}")
        if st.session_state.get("solved", False):
            st.success("Puzzle solved!")

    # ---------------- RIGHT: CONTROLS ----------------
    with panel_col:
        st.markdown('<div class="panel-controls">', unsafe_allow_html=True)

        current_diff = st.session_state.get("difficulty", "Easy")
        d_cols = st.columns(3)
        for idx, level in enumerate(("Easy", "Medium", "Hard")):
            is_active = current_diff == level
            with d_cols[idx]:
                if st.button(
                    level,
                    key=f"light-diff-{level}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    init_state(use_reference=False, difficulty=level)
                    st.rerun()

        st.write("")

        elapsed_frozen = st.session_state.get("elapsed_frozen")
        if elapsed_frozen is not None:
            elapsed = int(elapsed_frozen)
        else:
            start_time = float(st.session_state.get("start_time", time.time()))
            elapsed = int(time.time() - start_time)
        mins, secs = divmod(max(0, elapsed), 60)
        mistakes = int(st.session_state.get("mistakes", 0))

        s_cols = st.columns(2)
        with s_cols[0]:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">Time</div>'
                f'<div class="stat-value">{mins}:{secs:02d}</div></div>',
                unsafe_allow_html=True,
            )
        with s_cols[1]:
            st.markdown(
                f'<div class="stat-card"><div class="stat-label">Mistakes</div>'
                f'<div class="stat-value">{mistakes}</div></div>',
                unsafe_allow_html=True,
            )

        st.write("")

        counts: Dict[int, int] = {n: 0 for n in range(1, 10)}
        for r in range(9):
            for c in range(9):
                v = st.session_state.board[r][c]
                if v != 0 and f"{r},{c}" not in errors:
                    counts[v] += 1

        st.markdown('<div class="pad-wrap">', unsafe_allow_html=True)
        for row_idx in range(3):
            n_cols = st.columns(3)
            for col_idx in range(3):
                n = row_idx * 3 + col_idx + 1
                rem = max(0, 9 - counts[n])
                done_cls = "pad-card done" if rem == 0 else "pad-card"
                with n_cols[col_idx]:
                    st.markdown(
                        f'<div class="{done_cls}"><div class="pad-num">{n}</div>'
                        f'<div class="pad-rem">{rem}</div></div>',
                        unsafe_allow_html=True,
                    )
                    if st.button(f"Fill {n}", key=f"light-num-{n}", use_container_width=True):
                        enter_number(n)
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        notes_mode = bool(st.session_state.get("notes_mode", False))
        a_cols = st.columns(2)
        with a_cols[0]:
            if st.button(
                "Notes",
                key="light-notes",
                type="primary" if notes_mode else "secondary",
                use_container_width=True,
            ):
                st.session_state.notes_mode = not notes_mode
                st.rerun()
        with a_cols[1]:
            sel_is_given = (
                sel_r < len(given) and sel_c < len(given[sel_r]) and given[sel_r][sel_c]
            )
            can_clear = not sel_is_given and (
                st.session_state.board[sel_r][sel_c] != 0
                or f"{sel_r},{sel_c}" in notes_map
            )
            if st.button(
                "Clear cell",
                key="light-clear",
                disabled=not can_clear,
                use_container_width=True,
            ):
                clear_cell()
                st.rerun()

        st.write("")
        if st.button("New game", key="light-new", use_container_width=True):
            init_state(use_reference=False, difficulty=current_diff)
            st.rerun()

        st.markdown(
            '<div class="hint-card">Keyboard: arrows move, 1-9 fill, N notes, Backspace clears.</div>',
            unsafe_allow_html=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="sudoku-footer">Fill every row, column, and 3x3 box with numbers 1-9.</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    st.set_page_config(page_title="Sudoku", layout="centered")
    main()
