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
        /* Page & global typography */
        .stApp, [data-testid="stAppViewContainer"] {
            background-color: #FFFFFF !important;
            color: #0F172A !important;
        }
        [data-testid="stHeader"] {
            background: transparent !important;
        }
        .block-container {
            max-width: 960px !important;
            padding-top: 1.4rem !important;
            padding-bottom: 1.5rem !important;
        }
        .sudoku-title {
            text-align: center;
            font-size: 2rem;
            font-weight: 700;
            color: #0F172A;
            margin: 0 0 1.2rem 0;
            letter-spacing: -0.02em;
        }
        .sudoku-footer {
            text-align: center;
            color: #64748B;
            font-size: 0.9rem;
            margin-top: 1.2rem;
        }

        /* Board shell */
        .board-shell {
            width: 522px;
            max-width: 100%;
            margin: 0 auto;
            border-radius: 14px;
            overflow: hidden;
            box-shadow: 0 10px 26px rgba(15, 23, 42, 0.08);
            border: 2px solid #94A3B8;
            background: #FFFFFF;
        }

        /* Countdown overlay matching screenshot 1 */
        .countdown-box {
            width: 522px;
            max-width: 100%;
            height: 522px;
            margin: 0 auto;
            border-radius: 14px;
            background: linear-gradient(180deg, #525B66 0%, #464F5A 100%);
            color: #FFFFFF;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
            box-shadow: 0 10px 26px rgba(15, 23, 42, 0.14);
        }
        .countdown-grid {
            position: absolute;
            inset: 0;
            display: grid;
            grid-template-columns: repeat(9, 1fr);
            grid-template-rows: repeat(9, 1fr);
            pointer-events: none;
        }
        .countdown-cell {
            border-right: 1px solid rgba(255, 255, 255, 0.14);
            border-bottom: 1px solid rgba(255, 255, 255, 0.14);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.45rem;
            font-weight: 600;
            color: rgba(15, 23, 42, 0.55);
        }
        .countdown-cell.box-r { border-right: 2.5px solid rgba(255, 255, 255, 0.35); }
        .countdown-cell.box-b { border-bottom: 2.5px solid rgba(255, 255, 255, 0.35); }
        .countdown-center {
            position: relative;
            z-index: 2;
            text-align: center;
        }
        .countdown-num {
            font-size: 4rem;
            font-weight: 700;
            line-height: 1;
            color: #FFFFFF;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.25);
        }
        .countdown-sub {
            font-size: 1.05rem;
            color: #F1F5F9;
            margin-top: 0.35rem;
        }

        /* 9x9 Streamlit button grid */
        .board-shell [data-testid="stHorizontalBlock"] {
            gap: 0 !important;
            margin: 0 !important;
        }
        .board-shell [data-testid="stColumn"] {
            padding: 0 !important;
            min-width: 0 !important;
            flex: 1 1 0 !important;
        }
        .board-shell .stButton {
            margin: 0 !important;
        }
        .board-shell .stButton > button {
            width: 100% !important;
            height: 58px !important;
            min-height: 58px !important;
            border-radius: 0 !important;
            border: 1px solid #CBD5E1 !important;
            font-size: 1.55rem !important;
            font-weight: 600 !important;
            padding: 0 !important;
            margin: 0 !important;
            box-shadow: none !important;
            transition: none !important;
        }

        /* Right panel cards */
        .stat-card {
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 10px;
            padding: 10px 14px;
            margin-bottom: 8px;
        }
        .stat-label {
            font-size: 0.8rem;
            font-weight: 500;
            color: #64748B;
            margin-bottom: 2px;
        }
        .stat-value {
            font-size: 1.35rem;
            font-weight: 700;
            color: #0F172A;
            line-height: 1.15;
        }
        .hint-card {
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 10px;
            padding: 11px 13px;
            color: #64748B;
            font-size: 0.84rem;
            line-height: 1.4;
            margin-top: 6px;
        }

        /* Right panel buttons (difficulty, keypad, actions) */
        .panel-wrap .stButton > button {
            border-radius: 9px !important;
            border: 1px solid #CBD5E1 !important;
            background-color: #FFFFFF !important;
            color: #1E293B !important;
            font-weight: 600 !important;
            box-shadow: none !important;
        }
        .panel-wrap .stButton > button:hover {
            border-color: #94A3B8 !important;
            background-color: #F8FAFC !important;
        }
        .panel-wrap .stButton > button[kind="primary"] {
            background-color: #2563EB !important;
            border-color: #2563EB !important;
            color: #FFFFFF !important;
        }
        .panel-wrap .stButton > button[kind="primary"]:hover {
            background-color: #1D4ED8 !important;
            border-color: #1D4ED8 !important;
        }
        .keypad-wrap .stButton > button {
            height: 54px !important;
            white-space: pre-line !important;
            line-height: 1.15 !important;
            font-size: 0.95rem !important;
            padding: 4px 2px !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_countdown_board() -> None:
    val = st.session_state.countdown
    cells_html: List[str] = []
    for r in range(9):
        for c in range(9):
            v = st.session_state.board[r][c]
            txt = str(v) if v != 0 else ""
            cls = "countdown-cell"
            if c in (2, 5):
                cls += " box-r"
            if r in (2, 5):
                cls += " box-b"
            cells_html.append(f'<div class="{cls}">{txt}</div>')

    st.markdown(
        f"""
        <div class="countdown-box">
            <div class="countdown-grid">{"".join(cells_html)}</div>
            <div class="countdown-center">
                <div class="countdown-num">{val}</div>
                <div class="countdown-sub">Starting in</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Start now", key="skip-countdown", use_container_width=True):
        st.session_state.countdown = 0
        st.session_state.start_time = time.time()
        st.rerun()


def main() -> None:
    st.set_page_config(page_title="Sudoku", layout="centered")
    inject_css()

    if "board" not in st.session_state:
        init_state(use_initial=True, difficulty="Easy")

    st.markdown('<div class="sudoku-title">Sudoku</div>', unsafe_allow_html=True)

    board_col, panel_col = st.columns([1.55, 1.0], gap="large")

    # ---------------- LEFT: 9x9 BOARD ----------------
    with board_col:
        if st.session_state.countdown > 0:
            render_countdown_board()
        else:
            sel_r, sel_c = st.session_state.selected
            sel_val = st.session_state.board[sel_r][sel_c]
            errors: Set[str] = set(st.session_state.errors)

            st.markdown('<div class="board-shell">', unsafe_allow_html=True)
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

                    # Clean light palette matching screenshot 2
                    if is_selected:
                        bg, fg = "#DBEAFE", "#0F172A"
                    elif is_same:
                        bg, fg = "#E0E7FF", "#0F172A"
                    elif is_peer:
                        bg, fg = "#F8FAFC", "#0F172A"
                    elif is_given:
                        bg, fg = "#F1F5F9", "#0F172A"
                    else:
                        bg, fg = "#FFFFFF", "#2563EB"

                    if is_error:
                        fg = "#DC2626"

                    notes = st.session_state.notes.get(key, [])
                    label = str(val) if val != 0 else ("•" if notes else " ")

                    cell_key = f"cell-{r}-{c}"
                    border_r = "border-right: 3px solid #475569 !important;" if c in (2, 5) else ""
                    border_b = "border-bottom: 3px solid #475569 !important;" if r in (2, 5) else ""
                    outline_sel = "outline: 2px solid #2563EB !important; outline-offset: -2px !important;" if is_selected else ""

                    st.markdown(
                        f"""
                        <style>
                        .st-key-{cell_key} button {{
                            background-color: {bg} !important;
                            color: {fg} !important;
                            {border_r}
                            {border_b}
                            {outline_sel}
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

            sel_notes = st.session_state.notes.get(f"{sel_r},{sel_c}")
            if sel_notes:
                st.caption(f"Notes at ({sel_r + 1}, {sel_c + 1}): {', '.join(map(str, sel_notes))}")

            if st.session_state.solved:
                st.success("Puzzle solved!")

    # ---------------- RIGHT: CONTROLS ----------------
    with panel_col:
        st.markdown('<div class="panel-wrap">', unsafe_allow_html=True)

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

        st.write("")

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

        counts: Dict[int, int] = {n: 0 for n in range(1, 10)}
        err_set = set(st.session_state.errors)
        for r in range(9):
            for c in range(9):
                v = st.session_state.board[r][c]
                if v != 0 and f"{r},{c}" not in err_set:
                    counts[v] += 1

        st.markdown('<div class="keypad-wrap">', unsafe_allow_html=True)
        for row_idx in range(3):
            n_cols = st.columns(3)
            for col_idx in range(3):
                n = row_idx * 3 + col_idx + 1
                rem = max(0, 9 - counts[n])
                with n_cols[col_idx]:
                    if st.button(f"{n}\n{rem}", key=f"num-{n}", use_container_width=True):
                        enter_number(n)
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

        st.write("")
        a_cols = st.columns(2)
        with a_cols[0]:
            if st.button(
                "Notes",
                key="btn-notes",
                type="primary" if st.session_state.notes_mode else "secondary",
                use_container_width=True,
            ):
                st.session_state.notes_mode = not st.session_state.notes_mode
                st.rerun()
        with a_cols[1]:
            if st.button("Clear cell", key="btn-clear", use_container_width=True):
                clear_cell()
                st.rerun()

        if st.button("New game", key="btn-new-game", use_container_width=True):
            init_state(use_initial=False, difficulty=st.session_state.difficulty)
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

    if st.session_state.countdown > 0:
        time.sleep(1)
        st.session_state.countdown -= 1
        if st.session_state.countdown == 0:
            st.session_state.start_time = time.time()
        st.rerun()


if __name__ == "__main__":
    main()
