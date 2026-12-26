import random
import time
from typing import Dict, List, Optional, Set, Tuple

import streamlit as st

Board = List[List[int]]

# Starter puzzle matching the screenshot layout (0 = empty)
INITIAL_PUZZLE: Board = [
    [0, 4, 0, 3, 0, 8, 9, 0, 0],
    [7, 8, 3, 2, 1, 0, 4, 0, 0],
    [0, 9, 2, 0, 5, 4, 0, 0, 0],
    [0, 5, 0, 8, 0, 0, 1, 9, 0],
    [0, 1, 0, 0, 3, 5, 0, 0, 2],
    [0, 7, 8, 9, 6, 0, 5, 4, 0],
    [8, 0, 5, 0, 9, 0, 0, 1, 0],
    [9, 0, 7, 0, 0, 6, 0, 5, 8],
    [4, 6, 1, 5, 0, 0, 2, 7, 9],
]

DIFFICULTY_CLUES = {
    "Easy": 42,
    "Medium": 34,
    "Hard": 27,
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
    removals = 81 - DIFFICULTY_CLUES.get(difficulty, 42)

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


def init_state(use_initial: bool = False, difficulty: Optional[str] = None) -> None:
    lvl = difficulty or st.session_state.get("difficulty", "Easy")
    if use_initial:
        board = [row[:] for row in INITIAL_PUZZLE]
        solution = [row[:] for row in board]
        solve_board(solution)
    else:
        board, solution = generate_puzzle(lvl)

    st.session_state.difficulty = lvl
    st.session_state.board = board
    st.session_state.solution = solution
    st.session_state.given = [[val != 0 for val in row] for row in board]
    st.session_state.notes = {}
    st.session_state.errors = []
    st.session_state.selected = (0, 0)
    st.session_state.notes_mode = False
    st.session_state.mistakes = 0
    st.session_state.countdown = 3
    st.session_state.start_time = None
    st.session_state.solved = False


def enter_number(num: int) -> None:
    if st.session_state.solved or st.session_state.countdown > 0:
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

    if (
        not st.session_state.errors
        and all(
            st.session_state.board[rr][cc] == st.session_state.solution[rr][cc]
            for rr in range(9)
            for cc in range(9)
        )
    ):
        st.session_state.solved = True


def clear_cell() -> None:
    if st.session_state.solved or st.session_state.countdown > 0:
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
        .stApp {
            background-color: #F8FAFC;
        }
        .sudoku-title {
            text-align: center;
            font-size: 2.1rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0.25rem 0 1.25rem 0;
        }
        .sudoku-footer {
            text-align: center;
            color: #64748B;
            font-size: 0.92rem;
            margin-top: 1.25rem;
        }
        .board-grid-wrap {
            background: #FFFFFF;
            border: 3px solid #334155;
            border-radius: 14px;
            padding: 0;
            overflow: hidden;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        }
        /* Tighten Streamlit horizontal blocks inside the 9x9 board */
        [data-testid="stVerticalBlockBorderWrapper"] {
            border: none !important;
        }
        .board-grid-wrap [data-testid="stHorizontalBlock"] {
            gap: 0 !important;
            margin: 0 !important;
        }
        .board-grid-wrap [data-testid="stColumn"] {
            padding: 0 !important;
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }
        .board-grid-wrap .stButton > button {
            width: 100%;
            height: 58px;
            border-radius: 0 !important;
            border: 1px solid #CBD5E1 !important;
            font-size: 1.45rem !important;
            font-weight: 700 !important;
            padding: 0 !important;
            margin: 0 !important;
            box-shadow: none !important;
        }
        .box-border-right .stButton > button {
            border-right: 3px solid #334155 !important;
        }
        .box-border-bottom .stButton > button {
            border-bottom: 3px solid #334155 !important;
        }
        .countdown-overlay {
            background: rgba(51, 65, 85, 0.92);
            color: #FFFFFF;
            border-radius: 14px;
            height: 522px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.14);
        }
        .countdown-num {
            font-size: 4.2rem;
            font-weight: 700;
            line-height: 1.05;
        }
        .countdown-label {
            font-size: 1.15rem;
            opacity: 0.95;
            margin-top: 0.35rem;
        }
        .stat-card {
            background: #FFFFFF;
            border: 1px solid #DCE2EA;
            border-radius: 12px;
            padding: 12px 16px;
        }
        .stat-label {
            font-size: 0.85rem;
            color: #64748B;
        }
        .stat-value {
            font-size: 1.5rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.2;
        }
        .hint-card {
            background: #FFFFFF;
            border: 1px solid #DCE2EA;
            border-radius: 12px;
            padding: 12px 14px;
            color: #64748B;
            font-size: 0.88rem;
            line-height: 1.45;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(page_title="Sudoku", layout="centered")
    inject_css()

    if "board" not in st.session_state:
        init_state(use_initial=True, difficulty="Easy")

    st.markdown('<div class="sudoku-title">Sudoku</div>', unsafe_allow_html=True)

    board_col, panel_col = st.columns([1.45, 1.0], gap="large")

    # ---------------- LEFT: 9x9 GRID OR COUNTDOWN ----------------
    with board_col:
        if st.session_state.countdown > 0:
            st.markdown(
                f"""
                <div class="countdown-overlay">
                    <div class="countdown-num">{st.session_state.countdown}</div>
                    <div class="countdown-label">Starting in</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button("Start now", use_container_width=True):
                st.session_state.countdown = 0
                st.session_state.start_time = time.time()
                st.rerun()
        else:
            sel_r, sel_c = st.session_state.selected
            sel_val = st.session_state.board[sel_r][sel_c]
            errors: Set[str] = set(st.session_state.errors)

            st.markdown('<div class="board-grid-wrap">', unsafe_allow_html=True)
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
                        bg, fg = "#BFDBFE", "#0F172A"
                    elif is_same:
                        bg, fg = "#DBEAFE", "#0F172A"
                    elif is_peer:
                        bg, fg = "#EEF4FF", "#0F172A"
                    elif is_given:
                        bg, fg = "#F1F5F9", "#0F172A"
                    else:
                        bg, fg = "#FFFFFF", "#2563EB"

                    if is_error:
                        fg = "#DC2626"

                    notes = st.session_state.notes.get(key, [])
                    label = str(val) if val != 0 else ("·" if notes else " ")

                    extra_classes = []
                    if c in (2, 5):
                        extra_classes.append("box-border-right")
                    if r in (2, 5):
                        extra_classes.append("box-border-bottom")

                    cell_css_id = f"cell-{r}-{c}"
                    st.markdown(
                        f"""
                        <style>
                        .st-key-{cell_css_id} button {{
                            background-color: {bg} !important;
                            color: {fg} !important;
                            {"border-right: 3px solid #334155 !important;" if c in (2, 5) else ""}
                            {"border-bottom: 3px solid #334155 !important;" if r in (2, 5) else ""}
                        }}
                        </style>
                        """,
                        unsafe_allow_html=True,
                    )

                    with row_cols[c]:
                        if st.button(label, key=cell_css_id, use_container_width=True):
                            st.session_state.selected = (r, c)
                            st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

            # Show notes for selected cell if present
            sel_notes = st.session_state.notes.get(f"{sel_r},{sel_c}")
            if sel_notes:
                st.caption(f"Notes at ({sel_r + 1}, {sel_c + 1}): {', '.join(map(str, sel_notes))}")

            if st.session_state.solved:
                st.success("Puzzle solved!")

    # ---------------- RIGHT: CONTROLS ----------------
    with panel_col:
        # Difficulty buttons
        d_cols = st.columns(3)
        for idx, level in enumerate(("Easy", "Medium", "Hard")):
            is_active = st.session_state.difficulty == level
            with d_cols[idx]:
                if st.button(
                    level,
                    key=f"diff-{level}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    init_state(use_initial=False, difficulty=level)
                    st.rerun()

        # Time & Mistakes
        if st.session_state.countdown == 0 and st.session_state.start_time is None:
            st.session_state.start_time = time.time()

        if st.session_state.start_time is None or st.session_state.countdown > 0:
            elapsed = 0
        else:
            elapsed = int(time.time() - st.session_state.start_time)
        mins, secs = divmod(elapsed, 60)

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
                f'<div class="stat-value">{st.session_state.mistakes}</div></div>',
                unsafe_allow_html=True,
            )

        st.write("")

        # Remaining counts per digit
        counts: Dict[int, int] = {n: 0 for n in range(1, 10)}
        err_set = set(st.session_state.errors)
        for r in range(9):
            for c in range(9):
                v = st.session_state.board[r][c]
                if v != 0 and f"{r},{c}" not in err_set:
                    counts[v] += 1

        # 1-9 number pad
        for row_idx in range(3):
            n_cols = st.columns(3)
            for col_idx in range(3):
                n = row_idx * 3 + col_idx + 1
                rem = max(0, 9 - counts[n])
                with n_cols[col_idx]:
                    if st.button(f"{n}\n{rem}", key=f"num-{n}", use_container_width=True):
                        enter_number(n)
                        st.rerun()

        # Notes & Clear cell
        a_cols = st.columns(2)
        with a_cols[0]:
            if st.button(
                "Notes",
                type="primary" if st.session_state.notes_mode else "secondary",
                use_container_width=True,
            ):
                st.session_state.notes_mode = not st.session_state.notes_mode
                st.rerun()
        with a_cols[1]:
            if st.button("Clear cell", use_container_width=True):
                clear_cell()
                st.rerun()

        # New game
        if st.button("New game", use_container_width=True):
            init_state(use_initial=False, difficulty=st.session_state.difficulty)
            st.rerun()

        # Controls hint card
        st.markdown(
            '<div class="hint-card">Click a cell to select, then use the 1-9 pad '
            "to fill. Toggle Notes for pencil marks, or Clear cell to erase.</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="sudoku-footer">Fill every row, column, and 3x3 box with numbers 1-9.</div>',
        unsafe_allow_html=True,
    )

    # Auto-tick 1s countdown when active
    if st.session_state.countdown > 0:
        time.sleep(1)
        st.session_state.countdown -= 1
        if st.session_state.countdown == 0:
            st.session_state.start_time = time.time()
        st.rerun()


if __name__ == "__main__":
    main()
