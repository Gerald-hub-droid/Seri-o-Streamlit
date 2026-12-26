
import random
import time
import streamlit as st

from core.ui import setup_page


# =========================================================
# PAGE SETUP
# =========================================================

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
    used = set(board[row])

    used.update(board[r][col] for r in range(9))

    box_row = (row // 3) * 3
    box_col = (col // 3) * 3

    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            used.add(board[r][c])

    return [
        number for number in range(1, 10)
        if number not in used
    ]


def find_best_empty(board):
    best_cell = None
    best_candidates = None

    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                candidates = get_candidates(board, row, col)

                if not candidates:
                    return row, col, []

                if best_candidates is None or len(candidates) < len(best_candidates):
                    best_cell = (row, col)
                    best_candidates = candidates

                    if len(candidates) == 1:
                        return row, col, candidates

    if best_cell is None:
        return None

    return best_cell[0], best_cell[1], best_candidates


def solve_board(board, randomize=False):
    empty = find_best_empty(board)

    if empty is None:
        return True

    row, col, candidates = empty

    if randomize:
        random.shuffle(candidates)

    for number in candidates:
        board[row][col] = number

        if solve_board(board, randomize):
            return True

        board[row][col] = 0

    return False


def count_solutions(board, limit=2):
    empty = find_best_empty(board)

    if empty is None:
        return 1

    row, col, candidates = empty

    if not candidates:
        return 0

    total = 0

    for number in candidates:
        board[row][col] = number

        total += count_solutions(board, limit - total)

        board[row][col] = 0

        if total >= limit:
            return total

    return total


def generate_solution():
    board = [[0 for _ in range(9)] for _ in range(9)]
    solve_board(board, randomize=True)
    return board


def generate_puzzle(difficulty):
    solution = generate_solution()

    puzzle = [
        row[:] for row in solution
    ]

    holes_by_difficulty = {
        "Easy": 35,
        "Medium": 45,
        "Hard": 52,
    }

    target_holes = holes_by_difficulty[difficulty]

    positions = [
        (row, col)
        for row in range(9)
        for col in range(9)
    ]

    random.shuffle(positions)

    removed = 0

    for row, col in positions:
        if removed >= target_holes:
            break

        original = puzzle[row][col]
        puzzle[row][col] = 0

        test_board = [
            line[:] for line in puzzle
        ]

        if count_solutions(test_board) == 1:
            removed += 1
        else:
            puzzle[row][col] = original

    return puzzle, solution


# =========================================================
# SESSION STATE
# =========================================================

def initialize_game():
    puzzle, solution = generate_puzzle("Medium")

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_difficulty = "Medium"
    st.session_state.sdk_started = time.time()
    st.session_state.sdk_revealed = False
    st.session_state.sdk_completed = False
    st.session_state.sdk_incorrect = 0
    st.session_state.sdk_empty = 0

    for row in range(9):
        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            st.session_state[key] = puzzle[row][col]


if "sdk_puzzle" not in st.session_state:
    initialize_game()

if "sdk_completed" not in st.session_state:
    st.session_state.sdk_completed = False

if "sdk_revealed" not in st.session_state:
    st.session_state.sdk_revealed = False

if "sdk_incorrect" not in st.session_state:
    st.session_state.sdk_incorrect = 0

if "sdk_empty" not in st.session_state:
    st.session_state.sdk_empty = 0

if "sdk_started" not in st.session_state:
    st.session_state.sdk_started = time.time()

if "sdk_difficulty_picker" not in st.session_state:
    st.session_state.sdk_difficulty_picker = st.session_state.sdk_difficulty


# =========================================================
# GAME CALLBACKS
# =========================================================

def start_new_game():
    difficulty = st.session_state.get(
        "sdk_difficulty_picker",
        "Medium"
    )

    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_difficulty = difficulty
    st.session_state.sdk_started = time.time()
    st.session_state.sdk_revealed = False
    st.session_state.sdk_completed = False
    st.session_state.sdk_incorrect = 0
    st.session_state.sdk_empty = 0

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
            value = st.session_state.get(key, 0)

            current_row.append(int(value or 0))

        board.append(current_row)

    return board


def give_hint():
    if st.session_state.sdk_completed:
        return

    player_board = get_player_board()
    solution = st.session_state.sdk_solution

    available = []

    for row in range(9):
        for col in range(9):
            if st.session_state.sdk_puzzle[row][col] == 0:
                if player_board[row][col] != solution[row][col]:
                    available.append((row, col))

    if not available:
        return

    row, col = random.choice(available)

    key = f"sdk_cell_{row}_{col}"
    st.session_state[key] = solution[row][col]


def reveal_solution():
    solution = st.session_state.sdk_solution

    for row in range(9):
        for col in range(9):
            key = f"sdk_cell_{row}_{col}"
            st.session_state[key] = solution[row][col]

    st.session_state.sdk_revealed = True
    st.session_state.sdk_completed = True


def check_answers():
    player_board = get_player_board()
    solution = st.session_state.sdk_solution

    incorrect = 0
    empty = 0

    for row in range(9):
        for col in range(9):
            value = player_board[row][col]

            if value == 0:
                empty += 1
            elif value != solution[row][col]:
                incorrect += 1

    st.session_state.sdk_incorrect = incorrect
    st.session_state.sdk_empty = empty

    if incorrect == 0 and empty == 0:
        st.session_state.sdk_completed = True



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
# GAME CONTROLS
# =========================================================

st.markdown("### Game Settings")

control_col1, control_col2 = st.columns([2, 1])

with control_col1:
    st.selectbox(
        "Difficulty",
        ["Easy", "Medium", "Hard"],
        key="sdk_difficulty_picker",
    )

with control_col2:
    st.markdown("<div style='height: 28px'></div>", unsafe_allow_html=True)

    st.button(
        "＋ New Game",
        key="sdk_new_game",
        type="primary",
        use_container_width=True,
        on_click=start_new_game,
    )


# =========================================================
# GAME INFORMATION
# =========================================================

elapsed = int(time.time() - st.session_state.sdk_started)

minutes = elapsed // 60
seconds = elapsed % 60

metric1, metric2, metric3 = st.columns(3)

with metric1:
    st.metric(
        "Difficulty",
        st.session_state.sdk_difficulty,
    )

with metric2:
    st.metric(
        "Elapsed Time",
        f"{minutes:02d}:{seconds:02d}",
    )

with metric3:
    filled = sum(
        1
        for row in get_player_board()
        for value in row
        if value != 0
    )

    st.metric(
        "Filled Cells",
        f"{filled}/81",
    )


st.divider()


# =========================================================
# BOARD STYLING
# =========================================================

cell_css = []

for row in range(9):
    for col in range(9):

        fixed = bool(st.session_state.sdk_puzzle[row][col])

        background = "#DCDCDC" if fixed else "#FFFFFF"
        text_color = "#000000"

        right_border = (
            "3px solid #000000"
            if col in (2, 5)
            else "1px solid #555555"
        )

        bottom_border = (
            "3px solid #000000"
            if row in (2, 5)
            else "1px solid #555555"
        )

        left_border = (
            "1px solid #000000"
            if col == 0
            else "none"
        )

        top_border = (
            "1px solid #000000"
            if row == 0
            else "none"
        )

        cell_css.append(f"""
        .st-key-sdk_wrap_{row}_{col} {{
            background: {background} !important;
            border-right: {right_border} !important;
            border-bottom: {bottom_border} !important;
            border-left: {left_border} !important;
            border-top: {top_border} !important;
            padding: 3px !important;
            border-radius: 0 !important;
            min-width: 0 !important;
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


st.markdown(
    f"""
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
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SUDOKU BOARD
# =========================================================

st.markdown(
    """
    <h3 style="text-align:center; color:inherit; margin-bottom:18px;">
        Sudoku Puzzle
    </h3>
    """,
    unsafe_allow_html=True,
)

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
                        disabled=fixed or st.session_state.sdk_completed,
                        label_visibility="collapsed",
                    )


# =========================================================
# BOARD LEGEND
# =========================================================

st.markdown(
    """
    <div style="
        display:flex;
        justify-content:center;
        gap:24px;
        flex-wrap:wrap;
        margin:18px 0;
        font-size:14px;
    ">
        <span>
            <span style="
                display:inline-block;
                width:14px;
                height:14px;
                background:#DCDCDC;
                border:1px solid #000;
                vertical-align:middle;
                margin-right:6px;
            "></span>
            Original numbers
        </span>

        <span>
            <span style="
                display:inline-block;
                width:14px;
                height:14px;
                background:#FFFFFF;
                border:1px solid #000;
                vertical-align:middle;
                margin-right:6px;
            "></span>
            Your entries
        </span>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# GAME ACTIONS
# =========================================================

st.divider()

st.markdown("### Puzzle Actions")

action1, action2, action3 = st.columns(3)

with action1:
    st.button(
        "💡 Give Hint",
        key="sdk_hint",
        use_container_width=True,
        disabled=st.session_state.sdk_completed,
        on_click=give_hint,
    )

with action2:
    st.button(
        "✓ Check Answers",
        key="sdk_check",
        use_container_width=True,
        disabled=st.session_state.sdk_completed,
        on_click=check_answers,
    )

with action3:
    st.button(
        "👁 Reveal Solution",
        key="sdk_reveal",
        use_container_width=True,
        disabled=st.session_state.sdk_completed,
        on_click=reveal_solution,
    )


# =========================================================
# GAME RESULTS
# =========================================================

if st.session_state.sdk_completed:

    if st.session_state.sdk_revealed:

        st.warning(
            "The solution has been revealed. Start a new game to play again."
        )

    else:

        st.success(
            "🎉 Congratulations! You successfully completed the Sudoku puzzle!"
        )

elif st.session_state.sdk_incorrect > 0:

    st.error(
        f"You have {st.session_state.sdk_incorrect} incorrect entries. "
        f"Please review your answers."
    )

elif st.session_state.sdk_empty > 0:

    st.info(
        f"You still have {st.session_state.sdk_empty} empty cells."
    )


# =========================================================
# HOW TO PLAY
# =========================================================

with st.expander("📖 How to Play Sudoku"):

    st.markdown(
        """
        **Objective**

        Fill the 9×9 grid with numbers from 1 to 9.

        **Rules**

        1. Every row must contain numbers 1–9 without repetition.
        2. Every column must contain numbers 1–9 without repetition.
        3. Every 3×3 square must contain numbers 1–9 without repetition.
        4. Original puzzle numbers cannot be changed.

        **Difficulty Levels**

        - **Easy:** Fewer missing numbers.
        - **Medium:** Moderate challenge.
        - **Hard:** More missing numbers and greater difficulty.

        **Controls**

        - **New Game:** Generates a new puzzle.
        - **Give Hint:** Fills one incorrect or empty cell.
        - **Check Answers:** Checks your current entries.
        - **Reveal Solution:** Displays the completed puzzle.
        """
    )
