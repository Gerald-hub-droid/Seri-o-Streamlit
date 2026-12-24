
"""Sudoku Corner: an offline Sudoku game with generated puzzles."""

import random
import time

import streamlit as st

from core.ui import setup_page


setup_page("sudoku", "Sudoku Corner", "Play, solve, and sharpen your logic.", "🔢")


# ---------------------------------------------------------
# SUDOKU ENGINE
# ---------------------------------------------------------

def candidates(board, row, col):
    used = set(board[row])

    used.update(board[r][col] for r in range(9))

    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            used.add(board[r][c])

    return set(range(1, 10)) - used


def find_best_empty(board):
    best_cell = None
    best_options = None

    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                options = candidates(board, r, c)

                if best_options is None or len(options) < len(best_options):
                    best_cell = (r, c)
                    best_options = options

                    if len(options) <= 1:
                        return best_cell, best_options

    return best_cell, best_options


def fill_board(board):
    cell, options = find_best_empty(board)

    if cell is None:
        return True

    if not options:
        return False

    row, col = cell
    options = list(options)
    random.shuffle(options)

    for number in options:
        board[row][col] = number

        if fill_board(board):
            return True

    board[row][col] = 0
    return False


def count_solutions(board, limit=2):
    """Count solutions, stopping once the requested limit is reached."""
    cell, options = find_best_empty(board)

    if cell is None:
        return 1

    if not options:
        return 0

    row, col = cell
    total = 0

    for number in options:
        board[row][col] = number
        total += count_solutions(board, limit - total)
        board[row][col] = 0

        if total >= limit:
            return total

    return total


def generate_puzzle(difficulty):
    solution = [[0] * 9 for _ in range(9)]
    fill_board(solution)

    puzzle = [row[:] for row in solution]

    removal_targets = {
        "Easy": 35,
        "Medium": 45,
        "Hard": 52,
    }

    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    removed = 0
    target = removal_targets[difficulty]

    for row, col in cells:
        if removed >= target:
            break

        previous = puzzle[row][col]
        puzzle[row][col] = 0

        test_board = [line[:] for line in puzzle]

        if count_solutions(test_board) == 1:
            removed += 1
        else:
            puzzle[row][col] = previous

    return puzzle, solution


# ---------------------------------------------------------
# GAME STATE
# ---------------------------------------------------------

def start_new_game(difficulty):
    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_difficulty = difficulty
    st.session_state.sdk_started = time.monotonic()
    st.session_state.sdk_revealed = False

    for row in range(9):
        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            st.session_state[key] = puzzle[row][col]


def get_player_board():
    board = []

    for row in range(9):
        current_row = []

        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            current_row.append(int(st.session_state.get(key, 0)))

        board.append(current_row)

    return board


if "sdk_puzzle" not in st.session_state:
    start_new_game("Easy")


# ---------------------------------------------------------
# PAGE HEADER
# ---------------------------------------------------------

st.markdown(
    """
    <div style="
        padding: 25px;
        border-radius: 18px;
        background: linear-gradient(120deg, #142d3d, #205568);
        color: white;
        margin-bottom: 20px;
    ">
        <div style="font-size: 13px; letter-spacing: 3px; opacity: .8;">
            THE ENGINEER'S HUB • INTERESTS
        </div>
        <h1 style="color: white; margin: 8px 0;">Sudoku Corner</h1>
        <p style="color: #d6e8ed; margin: 0;">
            Fill every row, column, and 3 × 3 box with the numbers 1 to 9.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# GAME CONTROLS
# ---------------------------------------------------------

control_col, info_col = st.columns([2, 3])

with control_col:
    difficulty = st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"],
        index=["Easy", "Medium", "Hard"].index(
            st.session_state.sdk_difficulty
        ),
        key="sdk_difficulty_picker",
    )

with info_col:
    st.markdown("<div style='height: 28px'></div>", unsafe_allow_html=True)

    if st.button("＋ New Game", use_container_width=True, type="primary"):
        start_new_game(difficulty)
        st.rerun()


# ---------------------------------------------------------
# SUDOKU BOARD
# ---------------------------------------------------------

st.markdown("### Puzzle")

player_board = get_player_board()
puzzle = st.session_state.sdk_puzzle
solution = st.session_state.sdk_solution

elapsed = int(time.monotonic() - st.session_state.sdk_started)
minutes, seconds = divmod(elapsed, 60)

filled = sum(value != 0 for row in player_board for value in row)
mistakes = sum(
    player_board[r][c] != 0
    and player_board[r][c] != solution[r][c]
    for r in range(9)
    for c in range(9)
)

metric1, metric2, metric3 = st.columns(3)

metric1.metric("Difficulty", st.session_state.sdk_difficulty)
metric2.metric("Filled cells", f"{filled}/81")
metric3.metric("Mistakes", mistakes)

st.caption(f"Elapsed time: {minutes:02d}:{seconds:02d}")

# Board styling
st.markdown(
    """
    <style>
    .sdk-board [data-testid="stNumberInput"] input {
        text-align: center !important;
        font-size: 17px !important;
        font-weight: 700 !important;
        min-height: 42px !important;
    }

    .sdk-board [data-testid="stNumberInput"] button {
        display: none !important;
    }

    .sdk-board [data-testid="stNumberInput"] {
        margin-bottom: 0 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):
    for row in range(9):
        columns = st.columns(9, gap="small")

        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            is_fixed = puzzle[row][col] != 0

            with columns[col]:
                st.number_input(
                    f"Row {row + 1}, Column {col + 1}",
                    min_value=0,
                    max_value=9,
                    step=1,
                    key=key,
                    label_visibility="collapsed",
                    disabled=is_fixed or st.session_state.sdk_revealed,
                )

        if row in (2, 5):
            st.divider()


# ---------------------------------------------------------
# GAME ACTIONS
# ---------------------------------------------------------

st.markdown("### Game Actions")

action1, action2, action3 = st.columns(3)

with action1:
    if st.button("Check Answers", use_container_width=True):
        current = get_player_board()

        wrong = [
            (r, c)
            for r in range(9)
            for c in range(9)
            if current[r][c] != 0
            and current[r][c] != solution[r][c]
        ]

        empty = sum(
            current[r][c] == 0
            for r in range(9)
            for c in range(9)
        )

        if wrong:
            st.error(f"You have {len(wrong)} incorrect cell(s). Keep trying!")
        elif empty:
            st.info(f"All filled cells are correct. {empty} cell(s) remaining.")
        else:
            st.success("Congratulations! You solved the Sudoku puzzle!")

with action2:
    if st.button("Get a Hint", use_container_width=True):
        current = get_player_board()

        empty_cells = [
            (r, c)
            for r in range(9)
            for c in range(9)
            if current[r][c] == 0
        ]

        if empty_cells:
            row, col = random.choice(empty_cells)
            st.session_state[f"sdk_cell_{row}_{col}"] = solution[row][col]
            st.rerun()
        else:
            st.info("There are no empty cells left.")

with action3:
    if st.button("Reveal Solution", use_container_width=True):
        for row in range(9):
            for col in range(9):
                st.session_state[f"sdk_cell_{row}_{col}"] = solution[row][col]

        st.session_state.sdk_revealed = True
        st.rerun()


if st.session_state.sdk_revealed:
    st.warning("The solution has been revealed. Start a new game to play again.")


# ---------------------------------------------------------
# RULES
# ---------------------------------------------------------

with st.expander("How to play Sudoku"):
    st.markdown(
        """
        1. Fill each row with numbers **1 through 9**.
        2. Fill each column with numbers **1 through 9**.
        3. Fill each 3 × 3 box with numbers **1 through 9**.
        4. A number must not appear more than once in the same row,
           column, or 3 × 3 box.
        5. Use **Get a Hint** if you need help.

        **Difficulty levels**

        - Easy: fewer empty cells.
        - Medium: more empty cells.
        - Hard: the most empty cells.
        
        Every generated puzzle has a unique solution.
        """
    )
