import random
import time
from typing import Dict, List, Optional, Set, Tuple

import streamlit as st

Board = List[List[int]]

# Starter puzzle matching the Indigo Hour reference layout (0 = empty)
INDIGO_PUZZLE: Board = [
    [1, 0, 0, 4, 0, 0, 7, 0, 9],
    [4, 5, 6, 0, 0, 0, 0, 0, 0],
    [7, 0, 0, 0, 0, 3, 4, 0, 0],
    [2, 0, 4, 0, 6, 0, 0, 0, 0],
    [5, 0, 0, 0, 9, 0, 0, 3, 4],
    [8, 9, 1, 2, 3, 4, 5, 6, 7],
    [3, 0, 0, 6, 7, 0, 0, 1, 0],
    [6, 0, 8, 0, 0, 0, 0, 4, 0],
    [9, 1, 0, 0, 0, 5, 6, 0, 0],
]

DIFFICULTY_CLUES = {
    "Easy": 42,
    "Medium": 34,
    "Hard": 27,
}

MAX_MISTAKES = 3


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
    removals = 81 - DIFFICULTY_CLUES.get(difficulty, 27)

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
    lvl = difficulty or st.session_state.get("difficulty", "Hard")
    if use_reference:
        board = [row[:] for row in INDIGO_PUZZLE]
        solution = [row[:] for row in board]
        if not solve_board(solution):
            board, solution = generate_puzzle(lvl)
    else:
        board, solution = generate_puzzle(lvl)

    st.session_state.difficulty = lvl
    st.session_state.board = board
    st.session_state.solution = solution
    st.session_state.given = [[val != 0 for val in row] for row in board]
    st.session_state.notes = {}
    st.session_state.errors = []
    st.session_state.selected = (4, 4)  # Center cell 9 highlighted like reference
    st.session_state.active_digit = 5
    st.session_state.notes_mode = False
    st.session_state.mistakes = 0
    st.session_state.start_time = time.time()
    st.session_state.elapsed_frozen = None
    st.session_state.solved = False
    st.session_state.failed = False


def enter_number(num: int) -> None:
    st.session_state.active_digit = num
    if st.session_state.solved or st.session_state.failed:
        return
    r, c = st.session_state.selected
    if st.session_state.given[r][c]:
        return

    key = f"{r},{c}"
    if st.session_state.notes_mode:
        st.session_state.board[r][c] = 0
        if key in st.session_state.errors:
            st.session_state.errors.remove(key)
        cell_notes: Set[int] = set(st.session_state.notes.get(key, []))
        if num in cell_notes:
            cell_notes.remove(num)
        else:
            cell_notes.add(num)
        if cell_notes:
            st.session_state.notes[key] = sorted(cell_notes)
        else:
            st.session_state.notes.pop(key, None)
        return

    st.session_state.notes.pop(key, None)
    st.session_state.board[r][c] = num

    if st.session_state.solution[r][c] == num:
        if key in st.session_state.errors:
            st.session_state.errors.remove(key)
    else:
        if key not in st.session_state.errors:
            st.session_state.errors.append(key)
        st.session_state.mistakes += 1
        if st.session_state.mistakes >= MAX_MISTAKES:
            st.session_state.failed = True
            st.session_state.elapsed_frozen = int(time.time() - st.session_state.start_time)
            return

    if not st.session_state.errors and all(
        st.session_state.board[rr][cc] == st.session_state.solution[rr][cc]
        for rr in range(9)
        for cc in range(9)
    ):
        st.session_state.solved = True
        st.session_state.elapsed_frozen = int(time.time() - st.session_state.start_time)


def clear_cell() -> None:
    if st.session_state.solved or st.session_state.failed:
        return
    r, c = st.session_state.selected
    if st.session_state.given[r][c]:
        return
    key = f"{r},{c}"
    st.session_state.board[r][c] = 0
    if key in st.session_state.errors:
        st.session_state.errors.remove(key)
    st.session_state.notes.pop(key, None)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp, [data-testid="stAppViewContainer"] {
            background-color: #ECEBE7 !important;
            color: #F8FAFC !important;
        }
        [data-testid="stHeader"], [data-testid="stToolbar"] {
            background: transparent !important;
        }
        .block-container {
            max-width: 980px !important;
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
        }

        /* Main Indigo Hour card shell */
        .indigo-shell {
            background-color: #0D1221;
            border-radius: 22px;
            padding: 28px 32px 32px 32px;
            box-shadow: 0 20px 45px rgba(13, 18, 33, 0.24);
        }
        .indigo-title {
            font-size: 2.35rem;
            font-weight: 700;
            color: #F8FAFC;
            letter-spacing: -0.02em;
            margin: 0 0 22px 0;
            line-height: 1.1;
        }

        /* Grid column spacing */
        .indigo-grid-wrap [data-testid="stHorizontalBlock"] {
            gap: 0 !important;
            margin: 0 !important;
        }
        .indigo-grid-wrap [data-testid="stColumn"] {
            padding: 0 !important;
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }
        .indigo-grid-wrap .stButton {
            margin: 0 !important;
        }
        .indigo-grid-wrap .stButton > button {
            width: 100% !important;
            height: 50px !important;
            min-height: 50px !important;
            border-radius: 0 !important;
            border: 1px solid #5B688A !important;
            font-size: 1.25rem !important;
            font-weight: 500 !important;
            padding: 0 !important;
            margin: 0 !important;
            box-shadow: none !important;
            transition: none !important;
        }

        /* Right control panel */
        .indigo-panel {
            background-color: #1A2136;
            border: 1px solid #2F3956;
            border-radius: 18px;
            padding: 20px 22px 22px 22px;
        }
        .panel-top {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            margin-bottom: 6px;
        }
        .panel-diff {
            font-size: 0.92rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            color: #F8FAFC;
            text-transform: uppercase;
        }
        .panel-timer {
            font-size: 1.35rem;
            font-weight: 700;
            color: #F8FAFC;
            font-variant-numeric: tabular-nums;
        }
        .panel-mistakes {
            font-size: 1.05rem;
            color: #A8B3CF;
            margin-bottom: 18px;
        }

        /* Keypad & action buttons */
        .indigo-panel .stButton > button {
            border-radius: 10px !important;
            border: 1px solid #26304B !important;
            background-color: #111626 !important;
            color: #F8FAFC !important;
            font-weight: 700 !important;
            box-shadow: none !important;
        }
        .indigo-panel .stButton > button:hover {
            border-color: #5A658F !important;
            background-color: #1D253D !important;
        }
        .keypad-row .stButton > button {
            height: 54px !important;
            font-size: 1.25rem !important;
        }
        .keypad-active .stButton > button {
            background-color: #626A99 !important;
            border-color: #7D85B5 !important;
            color: #FFFFFF !important;
        }
        .action-row .stButton > button {
            height: 48px !important;
            background-color: #27304A !important;
            border-color: #364263 !important;
            font-size: 1.02rem !important;
        }
        .action-active .stButton > button {
            background-color: #626A99 !important;
            border-color: #7D85B5 !important;
            color: #FFFFFF !important;
        }
        .diff-pills .stButton > button {
            height: 32px !important;
            font-size: 0.78rem !important;
            background-color: #111626 !important;
            color: #A8B3CF !important;
            border-radius: 8px !important;
        }
        .diff-pills .stButton > button[kind="primary"] {
            background-color: #3A4468 !important;
            color: #FFFFFF !important;
            border-color: #626A99 !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(page_title="Indigo Hour — Sudoku", layout="centered")
    inject_css()

    if "board" not in st.session_state:
        init_state(use_reference=True, difficulty="Hard")

    st.markdown('<div class="indigo-shell">', unsafe_allow_html=True)
    st.markdown('<div class="indigo-title">Indigo Hour</div>', unsafe_allow_html=True)

    grid_col, panel_col = st.columns([1.22, 1.0], gap="large")

    # ---------------- LEFT: 9x9 INDIGO GRID ----------------
    with grid_col:
        sel_r, sel_c = st.session_state.selected
        sel_val = st.session_state.board[sel_r][sel_c]
        errors: Set[str] = set(st.session_state.errors)

        st.markdown('<div class="indigo-grid-wrap">', unsafe_allow_html=True)
        for r in range(9):
            row_cols = st.columns(9)
            for c in range(9):
                val = st.session_state.board[r][c]
                key = f"{r},{c}"
                is_selected = (r, c) == (sel_r, sel_c)
                is_given = st.session_state.given[r][c]
                is_error = key in errors
                is_same = sel_val != 0 and val == sel_val
                is_peer = (
                    r == sel_r
                    or c == sel_c
                    or (r // 3 == sel_r // 3 and c // 3 == sel_c // 3)
                )

                if is_selected:
                    bg, fg, weight = "#626A99", "#FFFFFF", "700"
                elif is_same:
                    bg, fg, weight = "#47527A", "#FFFFFF", "600"
                elif is_given:
                    bg, fg, weight = "#333F5E", "#E6ECF8", "500"
                elif is_peer:
                    bg, fg, weight = "#27314B", "#D6E0F5", "500"
                else:
                    bg, fg, weight = "#1D253B", "#C9D4EC", "500"

                if is_error:
                    fg, weight = "#FCA5A5", "700"

                notes = st.session_state.notes.get(key, [])
                label = str(val) if val != 0 else ("·" if notes else " ")

                border_l = "border-left: 2.5px solid #8A99BF !important;" if c % 3 == 0 else ""
                border_r = "border-right: 2.5px solid #8A99BF !important;" if c == 8 else ""
                border_t = "border-top: 2.5px solid #8A99BF !important;" if r % 3 == 0 else ""
                border_b = "border-bottom: 2.5px solid #8A99BF !important;" if r == 8 else ""

                cell_key = f"indigo-cell-{r}-{c}"
                st.markdown(
                    f"""
                    <style>
                    .st-key-{cell_key} button {{
                        background-color: {bg} !important;
                        color: {fg} !important;
                        font-weight: {weight} !important;
                        {border_l}
                        {border_r}
                        {border_t}
                        {border_b}
                    }}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                with row_cols[c]:
                    if st.button(label, key=cell_key, use_container_width=True):
                        st.session_state.selected = (r, c)
                        if val != 0:
                            st.session_state.active_digit = val
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        sel_notes = st.session_state.notes.get(f"{sel_r},{sel_c}")
        if sel_notes:
            st.caption(f"Notes: {', '.join(map(str, sel_notes))}")
        if st.session_state.solved:
            st.success("Solved! Hit New game for another round.")
        elif st.session_state.failed:
            st.error("3 mistakes reached — hit New game to retry.")

    # ---------------- RIGHT: INDIGO CONTROL CARD ----------------
    with panel_col:
        st.markdown('<div class="indigo-panel">', unsafe_allow_html=True)

        if st.session_state.elapsed_frozen is not None:
            elapsed = st.session_state.elapsed_frozen
        else:
            elapsed = int(time.time() - st.session_state.start_time)
        mins, secs = divmod(max(0, elapsed), 60)

        st.markdown(
            f"""
            <div class="panel-top">
                <span class="panel-diff">{st.session_state.difficulty}</span>
                <span class="panel-timer">{mins:02d}:{secs:02d}</span>
            </div>
            <div class="panel-mistakes">Mistakes {st.session_state.mistakes} / {MAX_MISTAKES}</div>
            """,
            unsafe_allow_html=True,
        )

        # Compact difficulty selector row
        st.markdown('<div class="diff-pills">', unsafe_allow_html=True)
        d_cols = st.columns(3)
        for idx, level in enumerate(("Easy", "Medium", "Hard")):
            with d_cols[idx]:
                if st.button(
                    level,
                    key=f"indigo-diff-{level}",
                    type="primary" if st.session_state.difficulty == level else "secondary",
                    use_container_width=True,
                ):
                    init_state(use_reference=False, difficulty=level)
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # 3x3 number pad
        for row_idx in range(3):
            n_cols = st.columns(3)
            for col_idx in range(3):
                n = row_idx * 3 + col_idx + 1
                is_active_num = st.session_state.active_digit == n
                wrapper_cls = "keypad-row keypad-active" if is_active_num else "keypad-row"
                with n_cols[col_idx]:
                    st.markdown(f'<div class="{wrapper_cls}">', unsafe_allow_html=True)
                    if st.button(str(n), key=f"indigo-num-{n}", use_container_width=True):
                        enter_number(n)
                        st.rerun()
                    st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Notes & New game row
        a_cols = st.columns(2)
        with a_cols[0]:
            notes_cls = "action-row action-active" if st.session_state.notes_mode else "action-row"
            st.markdown(f'<div class="{notes_cls}">', unsafe_allow_html=True)
            if st.button("Notes", key="indigo-notes", use_container_width=True):
                st.session_state.notes_mode = not st.session_state.notes_mode
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)
        with a_cols[1]:
            st.markdown('<div class="action-row">', unsafe_allow_html=True)
            if st.button("New game", key="indigo-new", use_container_width=True):
                init_state(use_reference=False, difficulty=st.session_state.difficulty)
                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        # Secondary clear button
        st.markdown('<div class="diff-pills" style="margin-top:8px;">', unsafe_allow_html=True)
        if st.button("Clear cell", key="indigo-clear", use_container_width=True):
            clear_cell()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
