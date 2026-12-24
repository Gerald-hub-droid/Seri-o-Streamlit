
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
    </div>
    """,
    unsafe_allow_html=True,
)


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
# BOARD STYLING
# =========================================================

st.markdown(
    """
    <style>
    /* Sudoku board container */
    .sdk-grid {
        display: grid;
        grid-template-columns: repeat(9, minmax(0, 1fr));
        width: 100%;
        max-width: 650px;
        margin: 18px auto 25px auto;
        border: 3px solid #263d52;
        border-radius: 5px;
        overflow: hidden;
        background: #263d52;
        gap: 1px;
    }

    /* Each cell */
    .sdk-cell {
        aspect-ratio: 1 / 1;
        min-width: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        background: #f0f5fa;
        color: #18344d;
        font-size: clamp(15px, 2.8vw, 25px);
        font-weight: 700;
        border: none;
        box-sizing: border-box;
    }

    /* Fixed numbers */
    .sdk-cell.fixed {
        background: #d5e2ee;
        color: #16334c;
    }

    /* Editable empty cells */
    .sdk-cell.empty {
        background: #ffffff;
        color: #147d9a;
    }

    /* Editable filled cells */
    .sdk-cell.filled {
        background: #e8f7fa;
        color: #087e9b;
    }

    /* Strong vertical divisions after columns 3 and 6 */
    .sdk-cell:nth-child(3n) {
        border-right: 3px solid #263d52;
    }

    /* Strong horizontal divisions after rows 3 and 6 */
    .sdk-row:nth-child(3n) .sdk-cell {
        border-bottom: 3px solid #263d52;
    }

    /* Streamlit input grid */
    .sdk-input-board {
        max-width: 650px;
        margin: 0 auto;
    }

    .sdk-input-board [data-testid="stNumberInput"] {
        margin: 0 !important;
    }

    .sdk-input-board [data-testid="stNumberInput"] input {
        text-align: center !important;
        font-size: 18px !important;
        font-weight: 700 !important;
        min-height: 43px !important;
        padding: 0 !important;
        border-radius: 0 !important;
    }

    .sdk-input-board [data-testid="stNumberInput"] button {
        display: none !important;
    }

    .sdk-input-board [data-testid="stHorizontalBlock"] {
        gap: 2px !important;
    }

    .sdk-input-board [data-testid="stVerticalBlock"] {
        gap: 2px !important;
    }

    @media (max-width: 600px) {
        .sdk-input-board [data-testid="stNumberInput"] input {
            font-size: 13px !important;
            min-height: 34px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SUDOKU BOARD
# =========================================================

st.markdown("### Sudoku Board")

st.caption(
    "Fill the empty cells using numbers 1 through 9."
)

with st.container(border=True):
    st.markdown(
        '<div class="sdk-input-board">',
        unsafe_allow_html=True,
    )

    for row in range(9):
        columns = st.columns(9, gap="small")

        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            fixed = puzzle[row][col] != 0

            with columns[col]:
                st.number_input(
                    f"Row {row + 1}, Column {col + 1}",
                    min_value=0,
                    max_value=9,
                    step=1,
                    key=key,
                    label_visibility="collapsed",
                    disabled=fixed or st.session_state.sdk_revealed,
                )

        if row in (2, 5):
            st.markdown(
                "<div style='height: 7px'></div>",
                unsafe_allow_html=True,
            )

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div style="
        display:flex;
        justify-content:center;
        gap:20px;
        flex-wrap:wrap;
        margin: 10px 0 20px 0;
        font-size:13px;
    ">
        <span>⬜ Editable cell</span>
        <span>🔷 Fixed number</span>
        <span>🔵 Your entries</span>
    </div>
    """,
    unsafe_allow_html=True,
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
