
"""Sudoku Corner - Offline Sudoku game for The Engineer's Hub."""

import random
import time

import streamlit as st

from core.ui import setup_page


setup_page(
    "sudoku",
    "Sudoku Corner",
    "Challenge your logic with Sudoku puzzles.",
    "🔢",
)


# =========================================================
# SUDOKU ENGINE
# =========================================================

def get_candidates(board, row, col):
    """Return all valid numbers for a cell."""

    used = set(board[row])

    for r in range(9):
        used.add(board[r][col])

    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            used.add(board[r][c])

    return set(range(1, 10)) - used


def find_empty_cell(board):
    """Find the empty cell with the fewest possible candidates."""

    best_cell = None
    best_candidates = None

    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                options = get_candidates(board, row, col)

                if best_candidates is None or len(options) < len(best_candidates):
                    best_cell = (row, col)
                    best_candidates = options

                if len(options) <= 1:
                    return best_cell, best_candidates

    return best_cell, best_candidates


def solve_board(board):
    """Solve a Sudoku board using backtracking."""

    cell, options = find_empty_cell(board)

    if cell is None:
        return True

    if not options:
        return False

    row, col = cell

    for number in options:
        board[row][col] = number

        if solve_board(board):
            return True

    board[row][col] = 0
    return False


def count_solutions(board, limit=2):
    """Count solutions, stopping at the specified limit."""

    cell, options = find_empty_cell(board)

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


def generate_solution():
    """Generate a complete valid Sudoku solution."""

    board = [[0 for _ in range(9)] for _ in range(9)]

    fill_board(board)

    return board


def fill_board(board):
    """Fill an empty board using randomized backtracking."""

    cell, options = find_empty_cell(board)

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


def generate_puzzle(difficulty):
    """Generate a puzzle with exactly one solution."""

    solution = generate_solution()
    puzzle = [row[:] for row in solution]

    removal_targets = {
        "Easy": 35,
        "Medium": 45,
        "Hard": 52,
    }

    target = removal_targets[difficulty]
    cells = [(r, c) for r in range(9) for c in range(9)]

    random.shuffle(cells)

    removed = 0

    for row, col in cells:
        if removed >= target:
            break

        original = puzzle[row][col]
        puzzle[row][col] = 0

        test_board = [r[:] for r in puzzle]

        if count_solutions(test_board, limit=2) == 1:
            removed += 1
        else:
            puzzle[row][col] = original

    return puzzle, solution


# =========================================================
# SESSION STATE
# =========================================================

CELL_KEYS = [
    f"sdk_cell_{row}_{col}"
    for row in range(9)
    for col in range(9)
]


def start_new_game():
    """Create a new puzzle and reset the game."""

    difficulty = st.session_state.get(
        "sdk_difficulty_picker", "Easy"
    )

    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_difficulty = difficulty
    st.session_state.sdk_started = time.monotonic()
    st.session_state.sdk_revealed = False
    st.session_state.sdk_completed = False

    for row in range(9):
        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            st.session_state[key] = puzzle[row][col]


def get_player_board():
    """Read the current player entries."""

    return [
        [
            int(st.session_state.get(f"sdk_cell_{row}_{col}", 0))
            for col in range(9)
        ]
        for row in range(9)
    ]


def give_hint():
    """Fill one empty cell with its correct answer."""

    if st.session_state.sdk_revealed:
        return

    board = get_player_board()
    solution = st.session_state.sdk_solution
    puzzle = st.session_state.sdk_puzzle

    empty_cells = [
        (row, col)
        for row in range(9)
        for col in range(9)
        if board[row][col] == 0 and puzzle[row][col] == 0
    ]

    if empty_cells:
        row, col = random.choice(empty_cells)
        st.session_state[f"sdk_cell_{row}_{col}"] = solution[row][col]


def reveal_solution():
    """Reveal the complete solution."""

    solution = st.session_state.sdk_solution

    for row in range(9):
        for col in range(9):
            st.session_state[f"sdk_cell_{row}_{col}"] = solution[row][col]

    st.session_state.sdk_revealed = True


def check_answers():
    """Check the current board."""

    board = get_player_board()
    solution = st.session_state.sdk_solution

    incorrect = []
    empty = []

    for row in range(9):
        for col in range(9):
            value = board[row][col]

            if value == 0:
                empty.append((row, col))
            elif value != solution[row][col]:
                incorrect.append((row, col))

    st.session_state.sdk_incorrect = len(incorrect)
    st.session_state.sdk_empty = len(empty)

    if not incorrect and not empty:
        st.session_state.sdk_completed = True


# Initialize game
if "sdk_puzzle" not in st.session_state:
    st.session_state.sdk_difficulty_picker = "Easy"
    start_new_game()

if "sdk_incorrect" not in st.session_state:
    st.session_state.sdk_incorrect = 0

if "sdk_empty" not in st.session_state:
    st.session_state.sdk_empty = 0
    
if "sdk_completed" not in st.session_state:
    st.session_state.sdk_completed = False

if "sdk_revealed" not in st.session_state:
    st.session_state.sdk_revealed = False

if "sdk_incorrect" not in st.session_state:
    st.session_state.sdk_incorrect = 0

if "sdk_empty" not in st.session_state:
    st.session_state.sdk_empty = 0

# =========================================================
# PAGE HEADER
# =========================================================

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #142d3d, #205568);
        padding: 28px;
        border-radius: 18px;
        margin-bottom: 22px;
        color: white;
    ">
        <div style="
            font-size: 12px;
            letter-spacing: 3px;
            color: #b9d8df;
        ">
            THE ENGINEER'S HUB · INTERESTS
        </div>

        st.markdown("""
        <h1 style="
            color: white;
            margin: 10px 0 5px 0;
            font-size: 34px;
        ">
            🔢 Sudoku Corner
        </h1>
        
        <p style="
            color: #d6e8ed;
            margin: 0;
            font-size: 15px;
        ">
            Train your concentration, reasoning, and problem-solving skills.
        </p>
        """, unsafe_allow_html=True)

# =========================================================
# GAME SETTINGS
# =========================================================

st.markdown("### Game Settings")

settings_col, button_col = st.columns([2, 1])

with settings_col:
    st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"],
        key="sdk_difficulty_picker",
    )

with button_col:
    st.markdown("<div style='height: 28px'></div>", unsafe_allow_html=True)

    st.button(
        "＋ New Game",
        key="sdk_new_game",
        use_container_width=True,
        type="primary",
        on_click=start_new_game,
    )


# =========================================================
# GAME INFORMATION
# =========================================================

board = get_player_board()
solution = st.session_state.sdk_solution
puzzle = st.session_state.sdk_puzzle

elapsed = int(time.monotonic() - st.session_state.sdk_started)
minutes, seconds = divmod(elapsed, 60)

filled_cells = sum(
    value != 0
    for row in board
    for value in row
)

mistakes = sum(
    board[row][col] != 0
    and board[row][col] != solution[row][col]
    for row in range(9)
    for col in range(9)
)

m1, m2, m3 = st.columns(3)

m1.metric("Difficulty", st.session_state.sdk_difficulty)
m2.metric("Filled Cells", f"{filled_cells}/81")
m3.metric("Mistakes", mistakes)

st.caption(f"Elapsed time: {minutes:02d}:{seconds:02d}")


# =========================================================
# BLACK AND WHITE SUDOKU BOARD
# =========================================================

cell_css = []

for row in range(9):
    for col in range(9):
        key = f"sdk_cell_{row}_{col}"
        fixed = bool(st.session_state.sdk_puzzle[row][col])
        value = st.session_state.get(key, 0)

        background = "#E5E5E5" if fixed else "#FFFFFF"
        text_color = "#111111" if fixed else "#000000"

        right_border = (
            "3px solid #000000" if col in (2, 5)
            else "1px solid #555555"
        )
        bottom_border = (
            "3px solid #000000" if row in (2, 5)
            else "1px solid #555555"
        )

        cell_css.append(f"""
        .st-key-sdk_wrap_{row}_{col} {{
            background: {background} !important;
            border-right: {right_border} !important;
            border-bottom: {bottom_border} !important;
            padding: 3px !important;
            border-radius: 0 !important;
        }}

        .st-key-sdk_wrap_{row}_{col} [data-testid="stNumberInput"] {{
            width: 100% !important;
        }}

        .st-key-sdk_wrap_{row}_{col} [data-testid="stNumberInput"] input {{
            background: {background} !important;
            color: {text_color} !important;
            -webkit-text-fill-color: {text_color} !important;
            font-size: 25px !important;
            font-weight: 800 !important;
            text-align: center !important;
            border: none !important;
            border-radius: 0 !important;
            padding: 0 !important;
            height: 62px !important;
            min-height: 62px !important;
        }}

        .st-key-sdk_wrap_{row}_{col} [data-testid="stNumberInput"] button {{
            display: none !important;
        }}

        .st-key-sdk_wrap_{row}_{col} [data-testid="stNumberInput"] > div {{
            border: none !important;
            box-shadow: none !important;
        }}
        """)

st.markdown(f"""
<style>
.st-key-sdk_board_container {{
    background: #FFFFFF !important;
    border: 4px solid #000000 !important;
    padding: 0 !important;
    width: 100% !important;
    max-width: 850px !important;
    margin: 0 auto !important;
}}

.st-key-sdk_board_container [data-testid="stHorizontalBlock"] {{
    gap: 0 !important;
}}

{''.join(cell_css)}
</style>
""", unsafe_allow_html=True)


# =========================================================
# SUDOKU BOARD
# =========================================================

with st.container(key="sdk_board_container"):
    for row in range(9):
        columns = st.columns(9, gap=None)

        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            fixed = bool(st.session_state.sdk_puzzle[row][col])

            with columns[col]:
                with st.container(key=f"sdk_wrap_{row}_{col}"):
                    st.number_input(
                        f"Row {row + 1}, Column {col + 1}",
                        min_value=0,
                        max_value=9,
                        step=1,
                        key=key,
                        disabled=fixed,
                        label_visibility="collapsed",
                    )

# =========================================================
# GAME ACTIONS
# =========================================================

st.markdown("### Game Actions")

action1, action2, action3 = st.columns(3)

with action1:
    st.button(
        "✓ Check Answers",
        use_container_width=True,
        on_click=check_answers,
        disabled=st.session_state.sdk_revealed,
    )

with action2:
    st.button(
        "💡 Get a Hint",
        use_container_width=True,
        on_click=give_hint,
        disabled=st.session_state.sdk_revealed,
    )

with action3:
    st.button(
        "👁 Reveal Solution",
        use_container_width=True,
        on_click=reveal_solution,
        disabled=st.session_state.sdk_revealed,
    )


# =========================================================
# RESULTS
# =========================================================

if st.session_state.sdk_completed:
    st.success(
        f"🎉 Congratulations! You solved the puzzle in "
        f"{minutes:02d}:{seconds:02d}!"
    )

elif st.session_state.sdk_revealed:
    st.warning(
        "The solution has been revealed. Start a new game to play again."
    )

elif st.session_state.sdk_incorrect > 0:
    st.error(
        f"{st.session_state.sdk_incorrect} incorrect cell(s) found. "
        "Review your answers and try again."
    )

elif st.session_state.sdk_empty > 0:
    st.info(
        f"Your filled cells are correct! "
        f"{st.session_state.sdk_empty} cell(s) remaining."
    )


# =========================================================
# SUDOKU RULES
# =========================================================

with st.expander("📖 How to Play Sudoku"):

    st.markdown(
        """
        ### Objective

        Complete the 9 × 9 grid using the numbers 1 through 9.

        ### Rules

        1. Each row must contain numbers 1–9 without repetition.
        2. Each column must contain numbers 1–9 without repetition.
        3. Each 3 × 3 box must contain numbers 1–9 without repetition.
        4. Fixed numbers cannot be changed.
        5. Every generated puzzle has exactly one solution.

        ### Difficulty

        | Difficulty | Empty cells |
        |---|---:|
        | Easy | 35 |
        | Medium | 45 |
        | Hard | 52 |

        ### Game Controls

        - **New Game:** Generates a new puzzle.
        - **Check Answers:** Checks your current entries.
        - **Get a Hint:** Reveals one correct empty cell.
        - **Reveal Solution:** Displays the complete solution.
        """
    )
