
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

    return [n for n in range(1, 10) if n not in used]


def find_empty_cell(board):
    best = None
    best_options = None

    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                options = get_candidates(board, row, col)

                if not options:
                    return row, col, []

                if best_options is None or len(options) < len(best_options):
                    best = (row, col)
                    best_options = options

                    if len(options) == 1:
                        return row, col, options

    if best is None:
        return None

    return best[0], best[1], best_options


def solve_board(board, randomize=False):
    empty = find_empty_cell(board)

    if empty is None:
        return True

    row, col, options = empty

    if randomize:
        random.shuffle(options)

    for number in options:
        board[row][col] = number

        if solve_board(board, randomize):
            return True

        board[row][col] = 0

    return False


def count_solutions(board, limit=2):
    empty = find_empty_cell(board)

    if empty is None:
        return 1

    row, col, options = empty

    if not options:
        return 0

    total = 0

    for number in options:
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
    puzzle = [row[:] for row in solution]

    holes = {
        "Easy": 36,
        "Medium": 45,
        "Hard": 52,
    }[difficulty]

    positions = [
        (r, c)
        for r in range(9)
        for c in range(9)
    ]

    random.shuffle(positions)
    removed = 0

    for row, col in positions:
        if removed >= holes:
            break

        original = puzzle[row][col]
        puzzle[row][col] = 0

        test_board = [line[:] for line in puzzle]

        if count_solutions(test_board) == 1:
            removed += 1
        else:
            puzzle[row][col] = original

    return puzzle, solution


# =========================================================
# SESSION STATE AND GAME CALLBACKS
# =========================================================

def reset_game():
    difficulty = st.session_state.get(
        "sdk_difficulty_picker",
        "Medium"
    )

    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_difficulty = difficulty
    st.session_state.sdk_started = time.time()
    st.session_state.sdk_completed = False
    st.session_state.sdk_revealed = False
    st.session_state.sdk_incorrect = 0
    st.session_state.sdk_empty = 0

    for r in range(9):
        for c in range(9):
            st.session_state[f"sdk_cell_{r}_{c}"] = puzzle[r][c]


def current_board():
    return [
        [
            int(st.session_state.get(f"sdk_cell_{r}_{c}", 0) or 0)
            for c in range(9)
        ]
        for r in range(9)
    ]


def give_hint():
    if st.session_state.sdk_completed:
        return

    board = current_board()
    solution = st.session_state.sdk_solution
    choices = []

    for r in range(9):
        for c in range(9):
            if st.session_state.sdk_puzzle[r][c] == 0:
                if board[r][c] != solution[r][c]:
                    choices.append((r, c))

    if choices:
        r, c = random.choice(choices)
        st.session_state[f"sdk_cell_{r}_{c}"] = solution[r][c]


def check_answers():
    board = current_board()
    solution = st.session_state.sdk_solution

    incorrect = 0
    empty = 0

    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                empty += 1
            elif board[r][c] != solution[r][c]:
                incorrect += 1

    st.session_state.sdk_incorrect = incorrect
    st.session_state.sdk_empty = empty

    if incorrect == 0 and empty == 0:
        st.session_state.sdk_completed = True


def reveal_solution():
    for r in range(9):
        for c in range(9):
            st.session_state[f"sdk_cell_{r}_{c}"] = (
                st.session_state.sdk_solution[r][c]
            )

    st.session_state.sdk_revealed = True
    st.session_state.sdk_completed = True


# =========================================================
# INITIALIZE GAME
# =========================================================

if "sdk_puzzle" not in st.session_state:
    st.session_state.sdk_difficulty_picker = "Medium"
    reset_game()

for key, default in {
    "sdk_completed": False,
    "sdk_revealed": False,
    "sdk_incorrect": 0,
    "sdk_empty": 0,
    "sdk_started": time.time(),
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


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
        color: #ffffff;
    ">
        <div style="
            font-size: 12px;
            letter-spacing: 3px;
            color: #b9d8df;
        ">
            THE ENGINEER'S HUB · INTERESTS
        </div>

        <h1 style="
            color: #ffffff;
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
# BOARD STYLING
# =========================================================

cell_styles = []

for row in range(9):
    for col in range(9):

        fixed = bool(st.session_state.sdk_puzzle[row][col])

        background = "#DADADA" if fixed else "#FFFFFF"
        text_color = "#111111"

        right = (
            "4px solid #000000"
            if col in (2, 5, 8)
            else "1px solid #333333"
        )

        bottom = (
            "4px solid #000000"
            if row in (2, 5, 8)
            else "1px solid #333333"
        )

        left = "4px solid #000000" if col == 0 else "0"
        top = "4px solid #000000" if row == 0 else "0"

        cell_styles.append(f"""
        .st-key-sdk_cell_wrap_{row}_{col} {{
            background: {background} !important;
            border-right: {right} !important;
            border-bottom: {bottom} !important;
            border-left: {left} !important;
            border-top: {top} !important;
            padding: 2px !important;
            margin: 0 !important;
            border-radius: 0 !important;
        }}

        .st-key-sdk_cell_wrap_{row}_{col} [data-testid="stNumberInput"] {{
            width: 100% !important;
        }}

        .st-key-sdk_cell_wrap_{row}_{col} [data-testid="stNumberInput"] input {{
            background: {background} !important;
            color: {text_color} !important;
            -webkit-text-fill-color: {text_color} !important;
            font-size: 25px !important;
            font-weight: 800 !important;
            text-align: center !important;
            height: 62px !important;
            min-height: 62px !important;
            padding: 0 !important;
            border: 0 !important;
            border-radius: 0 !important;
            box-shadow: none !important;
        }}

        .st-key-sdk_cell_wrap_{row}_{col} [data-testid="stNumberInput"] button {{
            display: none !important;
        }}

        .st-key-sdk_cell_wrap_{row}_{col} [data-testid="stNumberInput"] > div {{
            border: 0 !important;
            box-shadow: none !important;
            background: {background} !important;
        }}
        """)

st.markdown(
    "<style>\n"
    ".st-key-sdk_board [data-testid='stHorizontalBlock'] "
    "{ gap: 0 !important; }\n"
    ".st-key-sdk_board { "
    "max-width: 850px; width: 100%; margin: 0 auto; }\n"
    + "\n".join(cell_styles)
    + "</style>",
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
    st.markdown(
        "<div style='height: 28px'></div>",
        unsafe_allow_html=True,
    )

    st.button(
        "＋ New Game",
        key="sdk_new_game",
        type="primary",
        use_container_width=True,
        on_click=reset_game,
    )


# =========================================================
# GAME INFORMATION
# =========================================================

elapsed = max(
    0,
    int(time.time() - st.session_state.sdk_started)
)

minutes, seconds = divmod(elapsed, 60)

filled_count = sum(
    value != 0
    for line in current_board()
    for value in line
)

m1, m2, m3 = st.columns(3)

m1.metric("Difficulty", st.session_state.sdk_difficulty)
m2.metric("Elapsed Time", f"{minutes:02d}:{seconds:02d}")
m3.metric("Filled Cells", f"{filled_count}/81")

st.divider()


# =========================================================
# SUDOKU BOARD
# =========================================================

st.markdown("### Sudoku Puzzle")

with st.container(key="sdk_board"):

    for row in range(9):

        columns = st.columns(9, gap=None)

        for col in range(9):

            fixed = bool(st.session_state.sdk_puzzle[row][col])

            with columns[col]:

                with st.container(
                    key=f"sdk_cell_wrap_{row}_{col}"
                ):

                    st.number_input(
                        f"Row {row + 1}, Column {col + 1}",
                        min_value=0,
                        max_value=9,
                        step=1,
                        key=f"sdk_cell_{row}_{col}",
                        disabled=(
                            fixed or st.session_state.sdk_completed
                        ),
                        label_visibility="collapsed",
                    )


# =========================================================
# BOARD LEGEND
# =========================================================

st.markdown(
    """
    <div style="
        display: flex;
        justify-content: center;
        gap: 24px;
        flex-wrap: wrap;
        margin: 16px 0;
        font-size: 14px;
    ">
        <span>
            <span style="
                display: inline-block;
                width: 14px;
                height: 14px;
                background: #DADADA;
                border: 1px solid #000;
                vertical-align: middle;
                margin-right: 6px;
            "></span>
            Original numbers
        </span>

        <span>
            <span style="
                display: inline-block;
                width: 14px;
                height: 14px;
                background: #FFFFFF;
                border: 1px solid #000;
                vertical-align: middle;
                margin-right: 6px;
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
        key="sdk_hint_button",
        use_container_width=True,
        disabled=st.session_state.sdk_completed,
        on_click=give_hint,
    )

with action2:
    st.button(
        "✓ Check Answers",
        key="sdk_check_button",
        use_container_width=True,
        disabled=st.session_state.sdk_completed,
        on_click=check_answers,
    )

with action3:
    st.button(
        "👁 Reveal Solution",
        key="sdk_reveal_button",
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
            "The solution has been revealed. "
            "Start a new game to play again."
        )
    else:
        st.success(
            "🎉 Congratulations! You successfully completed "
            "the Sudoku puzzle!"
        )

elif st.session_state.sdk_incorrect:
    st.error(
        f"You have {st.session_state.sdk_incorrect} incorrect "
        "entries. Please review your answers."
    )

elif st.session_state.sdk_empty:
    st.info(
        f"You still have {st.session_state.sdk_empty} empty cells."
    )


# =========================================================
# HOW TO PLAY
# =========================================================

with st.expander("📖 How to Play Sudoku"):

    st.markdown(
        """
        **Objective:** Fill the 9×9 grid with numbers from 1 to 9.

        **Rules:**

        1. Every row must contain numbers 1–9 without repetition.
        2. Every column must contain numbers 1–9 without repetition.
        3. Every 3×3 square must contain numbers 1–9 without repetition.
        4. Original puzzle numbers cannot be changed.

        **Controls:**

        - **New Game:** Generates a new puzzle.
        - **Give Hint:** Fills one incorrect or empty cell.
        - **Check Answers:** Checks your current entries.
        - **Reveal Solution:** Displays the completed puzzle.
        """
    )
