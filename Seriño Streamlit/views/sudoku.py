
import random
import time

import streamlit as st

from core.ui import setup_page


# =========================================================
# PAGE CONFIGURATION
# =========================================================

setup_page(
    "sudoku",
    "Sudoku Corner",
    "Challenge your logic with Sudoku puzzles.",
    "🔢",
)


# =========================================================
# SUDOKU GENERATOR
# =========================================================

def generate_solution():
    """Generate a complete valid Sudoku solution."""

    base = 3
    side = base * base

    def pattern(row, col):
        return (base * (row % base) + row // base + col) % side

    def shuffled_groups():
        groups = [
            [base * group + i for i in random.sample(range(base), base)]
            for group in random.sample(range(base), base)
        ]
        return [item for group in groups for item in group]

    rows = shuffled_groups()
    cols = shuffled_groups()
    numbers = random.sample(range(1, 10), 9)

    return [
        [numbers[pattern(r, c)] for c in cols]
        for r in rows
    ]


def generate_puzzle(difficulty):
    solution = generate_solution()
    puzzle = [row[:] for row in solution]

    empty_cells = {
        "Easy": 40,
        "Medium": 48,
        "Hard": 54,
    }

    positions = [
        (r, c)
        for r in range(9)
        for c in range(9)
    ]

    random.shuffle(positions)

    for r, c in positions[:empty_cells[difficulty]]:
        puzzle[r][c] = 0

    return puzzle, solution


# =========================================================
# GAME STATE
# =========================================================

def reset_game():
    difficulty = st.session_state.get(
        "sdk_difficulty_picker",
        "Medium"
    )

    puzzle, solution = generate_puzzle(difficulty)

    st.session_state.sdk_puzzle = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_values = [row[:] for row in puzzle]

    st.session_state.sdk_notes = [
        [set() for _ in range(9)]
        for _ in range(9)
    ]

    st.session_state.sdk_selected = None
    st.session_state.sdk_mistakes = 0
    st.session_state.sdk_note_mode = False
    st.session_state.sdk_game_over = False
    st.session_state.sdk_won = False
    st.session_state.sdk_started = time.time()


if "sdk_puzzle" not in st.session_state:
    st.session_state.sdk_difficulty_picker = "Hard"
    reset_game()


# =========================================================
# GAME HELPERS
# =========================================================

def select_cell(row, col):
    if st.session_state.sdk_game_over:
        return

    st.session_state.sdk_selected = (row, col)


def enter_number(number):
    if st.session_state.sdk_game_over:
        return

    selected = st.session_state.sdk_selected

    if selected is None:
        return

    row, col = selected

    if st.session_state.sdk_puzzle[row][col] != 0:
        return

    if st.session_state.sdk_note_mode:
        notes = st.session_state.sdk_notes[row][col]

        if number in notes:
            notes.remove(number)
        else:
            notes.add(number)

        return

    if number == st.session_state.sdk_solution[row][col]:
        st.session_state.sdk_values[row][col] = number
        st.session_state.sdk_notes[row][col].clear()

        if st.session_state.sdk_values == st.session_state.sdk_solution:
            st.session_state.sdk_won = True
            st.session_state.sdk_game_over = True

    else:
        st.session_state.sdk_mistakes += 1

        if st.session_state.sdk_mistakes >= 3:
            st.session_state.sdk_game_over = True


def erase_selected():
    selected = st.session_state.sdk_selected

    if selected is None or st.session_state.sdk_game_over:
        return

    row, col = selected

    if st.session_state.sdk_puzzle[row][col] == 0:
        st.session_state.sdk_values[row][col] = 0
        st.session_state.sdk_notes[row][col].clear()


def toggle_notes():
    st.session_state.sdk_note_mode = not st.session_state.sdk_note_mode


def get_elapsed_time():
    elapsed = int(time.time() - st.session_state.sdk_started)
    minutes, seconds = divmod(elapsed, 60)
    return f"{minutes:02d}:{seconds:02d}"


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown(
    """
    <div style="
        margin-bottom: 24px;
        padding: 25px 28px;
        border-radius: 16px;
        background: linear-gradient(120deg, #263d83, #174f77);
        color: white;
    ">
        <div style="
            font-size: 11px;
            letter-spacing: 3px;
            color: #c4d5f4;
            font-weight: 600;
        ">
            THE ENGINEER'S HUB · INTERESTS
        </div>

        <h1 style="
            color: #ffffff;
            font-size: 34px;
            margin: 10px 0 5px 0;
        ">
            🔢 Sudoku Corner
        </h1>

        <p style="
            color: #d6e5fa;
            font-size: 15px;
            margin: 0;
        ">
            Train your concentration, reasoning, and problem-solving skills.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# BOARD CSS
# =========================================================

cell_css = []

for row in range(9):
    for col in range(9):

        fixed = st.session_state.sdk_puzzle[row][col] != 0
        selected = st.session_state.sdk_selected == (row, col)
        value = st.session_state.sdk_values[row][col]

        if selected:
            background = "#535d8b"
            text_color = "#ffffff"
        elif fixed:
            background = "#303c60"
            text_color = "#f4f6ff"
        elif value:
            background = "#252f50"
            text_color = "#dce7ff"
        else:
            background = "#1a2442"
            text_color = "#e6ebff"

        right_border = (
            "3px solid #7180a9"
            if col in (2, 5)
            else "1px solid #414d70"
        )

        bottom_border = (
            "3px solid #7180a9"
            if row in (2, 5)
            else "1px solid #414d70"
        )

        left_border = "2px solid #7180a9" if col == 0 else "0"
        top_border = "2px solid #7180a9" if row == 0 else "0"

        cell_css.append(f"""
        .st-key-sdk_cell_{row}_{col} {{
            padding: 0 !important;
            margin: 0 !important;
            border-right: {right_border} !important;
            border-bottom: {bottom_border} !important;
            border-left: {left_border} !important;
            border-top: {top_border} !important;
            background: {background} !important;
            border-radius: 0 !important;
            min-width: 0 !important;
        }}

        .st-key-sdk_cell_{row}_{col} [data-testid="stButton"] {{
            width: 100% !important;
        }}

        .st-key-sdk_cell_{row}_{col} [data-testid="stButton"] button {{
            width: 100% !important;
            height: 51px !important;
            min-height: 51px !important;
            padding: 0 !important;
            margin: 0 !important;
            border: none !important;
            border-radius: 0 !important;
            background: {background} !important;
            color: {text_color} !important;
            font-size: 21px !important;
            font-weight: 600 !important;
            box-shadow: none !important;
        }}

        .st-key-sdk_cell_{row}_{col} [data-testid="stButton"] button:hover {{
            background: #535d8b !important;
            color: #ffffff !important;
            border: none !important;
        }}
        """)


st.markdown(
    """
    <style>
    .st-key-sdk_game_card {
        background: #141a32 !important;
        border: 2px solid #343b5c !important;
        border-radius: 20px !important;
        padding: 28px !important;
        width: 100% !important;
    }

    .st-key-sdk_board {
        background: #10162c !important;
        border: 3px solid #7180a9 !important;
        padding: 0 !important;
        width: 100% !important;
        max-width: 540px !important;
        margin: auto !important;
    }

    .st-key-sdk_board [data-testid="stHorizontalBlock"] {
        gap: 0 !important;
    }

    .st-key-sdk_side_panel {
        background: #202a49 !important;
        border: 1px solid #414d70 !important;
        border-radius: 18px !important;
        padding: 22px !important;
    }

    .st-key-sdk_side_panel [data-testid="stButton"] button {
        background: #192340 !important;
        color: #f3f5ff !important;
        border: 1px solid #303c60 !important;
        border-radius: 10px !important;
        font-size: 19px !important;
        font-weight: 700 !important;
        min-height: 52px !important;
    }

    .st-key-sdk_side_panel [data-testid="stButton"] button:hover {
        background: #535d8b !important;
        border-color: #7785b5 !important;
        color: white !important;
    }

    .st-key-sdk_side_panel [data-testid="stSelectbox"] {
        margin-bottom: 8px;
    }

    .st-key-sdk_side_panel [data-testid="stSelectbox"] label {
        color: #dce4fa !important;
    }

    .sdk-panel-text {
        color: #c1cbe0;
        font-size: 14px;
    }

    .sdk-panel-title {
        color: #f4f5ff;
        font-size: 21px;
        font-weight: 750;
    }

    .sdk-panel-time {
        color: #f4f5ff;
        font-size: 24px;
        font-weight: 750;
        text-align: right;
    }

    .sdk-mistake-text {
        color: #c1cbe0;
        font-size: 17px;
        margin-top: 12px;
        margin-bottom: 18px;
    }

    .sdk-note-active {
        color: #ffffff;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }

    @media (max-width: 700px) {
        .st-key-sdk_game_card {
            padding: 12px !important;
        }

        .st-key-sdk_side_panel {
            padding: 12px !important;
        }
    }
    </style>
    """
    + "\n".join(cell_css),
    unsafe_allow_html=True,
)


# =========================================================
# GAME CARD
# =========================================================

with st.container(key="sdk_game_card"):

    # -----------------------------------------------------
    # GAME TITLE
    # -----------------------------------------------------

    st.markdown(
        """
        <h1 style="
            color: #f2f3ff;
            font-size: 40px;
            margin: 0 0 26px 0;
            font-weight: 750;
        ">
            Indigo Hour
        </h1>
        """,
        unsafe_allow_html=True,
    )

    board_column, panel_column = st.columns(
        [1.12, 1],
        gap="large",
        vertical_alignment="center",
    )

    # -----------------------------------------------------
    # LEFT: SUDOKU BOARD
    # -----------------------------------------------------

    with board_column:

        with st.container(key="sdk_board"):

            for row in range(9):

                columns = st.columns(9, gap=None)

                for col in range(9):

                    value = st.session_state.sdk_values[row][col]
                    notes = st.session_state.sdk_notes[row][col]

                    if value:
                        label = str(value)
                    elif notes:
                        label = "·".join(str(n) for n in sorted(notes))
                    else:
                        label = "\u00a0"

                    with columns[col]:

                        with st.container(key=f"sdk_cell_{row}_{col}"):

                            st.button(
                                label,
                                key=f"sdk_select_{row}_{col}",
                                use_container_width=True,
                                disabled=st.session_state.sdk_game_over,
                                on_click=select_cell,
                                args=(row, col),
                            )

    # -----------------------------------------------------
    # RIGHT: CONTROL PANEL
    # -----------------------------------------------------

    with panel_column:

        with st.container(key="sdk_side_panel"):

            # Difficulty and timer
            info_left, info_right = st.columns([1, 1])

            with info_left:
                st.markdown(
                    f"""
                    <div class="sdk-panel-title">
                        {st.session_state.sdk_difficulty.upper()}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with info_right:
                st.markdown(
                    f"""
                    <div class="sdk-panel-time">
                        {get_elapsed_time()}
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            # Mistakes
            mistakes = st.session_state.sdk_mistakes

            st.markdown(
                f"""
                <div class="sdk-mistake-text">
                    Mistakes
                    <strong style="color:#f4f5ff;">
                        {mistakes} / 3
                    </strong>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Number pad
            for row in range(3):

                number_columns = st.columns(3, gap="small")

                for col in range(3):

                    number = row * 3 + col + 1

                    with number_columns[col]:
                        st.button(
                            str(number),
                            key=f"sdk_number_{number}",
                            use_container_width=True,
                            disabled=st.session_state.sdk_game_over,
                            on_click=enter_number,
                            args=(number,),
                        )

            st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

            # Notes and new game
            note_col, new_col = st.columns(2, gap="small")

            with note_col:
                st.button(
                    "Notes",
                    key="sdk_notes_toggle",
                    use_container_width=True,
                    type=(
                        "primary"
                        if st.session_state.sdk_note_mode
                        else "secondary"
                    ),
                    disabled=st.session_state.sdk_game_over,
                    on_click=toggle_notes,
                )

            with new_col:
                st.button(
                    "New game",
                    key="sdk_new_game",
                    use_container_width=True,
                    on_click=reset_game,
                )

            # Erase selected cell
            st.button(
                "⌫ Erase",
                key="sdk_erase",
                use_container_width=True,
                disabled=st.session_state.sdk_game_over,
                on_click=erase_selected,
            )

            # Difficulty selection
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

            st.selectbox(
                "Puzzle difficulty",
                ["Easy", "Medium", "Hard"],
                key="sdk_difficulty_picker",
            )

            # Note mode indicator
            if st.session_state.sdk_note_mode:
                st.markdown(
                    '<div class="sdk-note-active">NOTES MODE ACTIVE</div>',
                    unsafe_allow_html=True,
                )

            # Selected cell
            selected = st.session_state.sdk_selected

            if selected is None:
                selected_text = "Select a cell to begin."
            else:
                selected_text = (
                    f"Selected cell: Row {selected[0] + 1}, "
                    f"Column {selected[1] + 1}"
                )

            st.markdown(
                f"""
                <div class="sdk-panel-text" style="margin-top:14px;">
                    {selected_text}
                </div>
                """,
                unsafe_allow_html=True,
            )


# =========================================================
# GAME RESULTS
# =========================================================

if st.session_state.sdk_won:

    st.success(
        f"🎉 Excellent! You completed the puzzle in "
        f"{get_elapsed_time()} with "
        f"{st.session_state.sdk_mistakes} mistakes."
    )

elif st.session_state.sdk_game_over:

    st.error(
        "Game over! You reached the maximum of three mistakes. "
        "Start a new game to try again."
    )


# =========================================================
# HOW TO PLAY
# =========================================================

with st.expander("How to Play"):

    st.markdown(
        """
        **Objective**

        Fill every empty cell with the correct number from 1 to 9.

        **Rules**

        1. Each row must contain numbers 1–9 without repetition.
        2. Each column must contain numbers 1–9 without repetition.
        3. Each 3×3 square must contain numbers 1–9 without repetition.
        4. Original numbers cannot be changed.
        5. You have a maximum of three mistakes.

        **Controls**

        - Select a cell on the board.
        - Select a number from the number pad.
        - Activate Notes to add or remove candidate numbers.
        - Use Erase to clear an editable cell.
        - Select New game to generate another puzzle.
        """
    )
