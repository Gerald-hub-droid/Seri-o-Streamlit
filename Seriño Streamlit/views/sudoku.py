"""Indigo Hour — Streamlit Sudoku view matching the dark indigo poster layout."""

from __future__ import annotations

import random
import time
import streamlit as st

from core.ui import setup_page


setup_page(
    "sudoku",
    "Indigo Hour",
    "Dark indigo Sudoku board with 3x3 block borders, notes mode, mistakes counter, and timer.",
    "🧩",
)


# ============================================================
# PUZZLE GENERATION (BACKTRACKING SOLVER + SEEDED BOARDS)
# ============================================================

DIFFICULTY_CLUES = {
    "EASY": 42,
    "MEDIUM": 34,
    "HARD": 28,
}


def _find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def _is_valid(board: list[list[int]], row: int, col: int, val: int) -> bool:
    if any(board[row][c] == val for c in range(9)):
        return False
    if any(board[r][col] == val for r in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            if board[r][c] == val:
                return False
    return True


def _solve_board(board: list[list[int]], shuffle: bool = False, rng: random.Random | None = None) -> bool:
    empty = _find_empty(board)
    if empty is None:
        return True
    r, c = empty
    candidates = list(range(1, 10))
    if shuffle:
        (rng or random).shuffle(candidates)
    for val in candidates:
        if _is_valid(board, r, c, val):
            board[r][c] = val
            if _solve_board(board, shuffle=shuffle, rng=rng):
                return True
            board[r][c] = 0
    return False


def _generate_puzzle(difficulty: str = "HARD", seed: int | None = None) -> tuple[list[list[int]], list[list[int]]]:
    rng = random.Random(seed)
    solution = [[0] * 9 for _ in range(9)]
    _solve_board(solution, shuffle=True, rng=rng)

    puzzle = [row[:] for row in solution]
    target_clues = DIFFICULTY_CLUES.get(difficulty.upper(), 28)
    cells = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(cells)

    removals = 81 - target_clues
    for r, c in cells:
        if removals <= 0:
            break
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        # Quick uniqueness guard on a copy for small number of removals
        test = [row[:] for row in puzzle]
        if _solve_board(test):
            removals -= 1
        else:
            puzzle[r][c] = backup

    return puzzle, solution


# ============================================================
# SESSION STATE
# ============================================================

def _init_game(difficulty: str = "HARD"):
    seed = random.SystemRandom().randrange(1, 10**9)
    puzzle, solution = _generate_puzzle(difficulty=difficulty, seed=seed)
    st.session_state.sdk_difficulty = difficulty.upper()
    st.session_state.sdk_givens = puzzle
    st.session_state.sdk_solution = solution
    st.session_state.sdk_board = [row[:] for row in puzzle]
    st.session_state.sdk_notes = {
        f"{r}_{c}": set()
        for r in range(9)
        for c in range(9)
    }
    st.session_state.sdk_selected = (0, 0)
    st.session_state.sdk_active_num = 5
    st.session_state.sdk_notes_mode = False
    st.session_state.sdk_mistakes = 0
    st.session_state.sdk_max_mistakes = 3
    st.session_state.sdk_elapsed = 0
    st.session_state.sdk_last_tick = time.monotonic()
    st.session_state.sdk_status = "playing"  # playing | won | lost


if "sdk_board" not in st.session_state:
    _init_game("HARD")


def _sync_timer():
    if st.session_state.sdk_status == "playing":
        now = time.monotonic()
        last = st.session_state.get("sdk_last_tick", now)
        st.session_state.sdk_elapsed += max(0, int(now - last))
        st.session_state.sdk_last_tick = now


def _format_timer(seconds: int) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins:02d}:{secs:02d}"


def _apply_number(num: int):
    _sync_timer()
    st.session_state.sdk_active_num = num
    if st.session_state.sdk_status != "playing":
        return

    r, c = st.session_state.sdk_selected
    givens = st.session_state.sdk_givens
    solution = st.session_state.sdk_solution
    board = st.session_state.sdk_board
    notes_key = f"{r}_{c}"

    if givens[r][c] != 0:
        return

    if st.session_state.sdk_notes_mode:
        if board[r][c] != 0:
            return
        cell_notes = st.session_state.sdk_notes[notes_key]
        if num in cell_notes:
            cell_notes.remove(num)
        else:
            cell_notes.add(num)
        return

    if solution[r][c] == num:
        board[r][c] = num
        st.session_state.sdk_notes[notes_key].clear()
        if all(board[rr][cc] == solution[rr][cc] for rr in range(9) for cc in range(9)):
            st.session_state.sdk_status = "won"
    else:
        st.session_state.sdk_mistakes += 1
        if st.session_state.sdk_mistakes >= st.session_state.sdk_max_mistakes:
            st.session_state.sdk_status = "lost"


# ============================================================
# STYLING (INDIGO HOUR POSTER CARD)
# ============================================================

def _inject_indigo_css(selected: tuple[int, int], active_num: int, notes_mode: bool):
    sel_r, sel_c = selected
    givens = st.session_state.sdk_givens
    board = st.session_state.sdk_board
    solution = st.session_state.sdk_solution

    cell_rules: list[str] = []
    for r in range(9):
        for c in range(9):
            key = f"sdk_c_{r}_{c}"
            val = board[r][c]
            is_given = givens[r][c] != 0
            is_selected = (r == sel_r and c == sel_c)
            same_box = (r // 3 == sel_r // 3) and (c // 3 == sel_c // 3)
            same_line = (r == sel_r) or (c == sel_c)
            matches_active = (val != 0 and val == active_num)

            if is_selected:
                bg = "#5D6591"
                fg = "#FFFFFF"
                fw = "800"
            elif matches_active:
                bg = "#434C78"
                fg = "#FFFFFF"
                fw = "700"
            elif same_box or same_line:
                bg = "#2A3256"
                fg = "#E6EBF8" if is_given else "#CBD5F5"
                fw = "600" if is_given else "500"
            elif is_given:
                bg = "#323C66"
                fg = "#E6EBF8"
                fw = "600"
            else:
                bg = "#1D2442"
                fg = "#C5D0EC"
                fw = "500"

            if val != 0 and val != solution[r][c]:
                bg = "#6B2737"
                fg = "#FECDD3"

            border_top = "2px solid #596592" if r % 3 == 0 else "1px solid #3B446B"
            border_left = "2px solid #596592" if c % 3 == 0 else "1px solid #3B446B"
            border_right = "2px solid #596592" if c == 8 else "none"
            border_bottom = "2px solid #596592" if r == 8 else "none"

            cell_rules.append(
                f".st-key-{key} [data-testid='stButton'] button{{"
                f"background:{bg} !important;color:{fg} !important;font-weight:{fw} !important;"
                f"border-top:{border_top} !important;border-left:{border_left} !important;"
                f"border-right:{border_right} !important;border-bottom:{border_bottom} !important;"
                f"border-radius:0 !important;height:54px !important;min-height:54px !important;"
                f"padding:0 !important;margin:0 !important;font-size:20px !important;"
                f"line-height:1.05 !important;box-shadow:none !important;}}"
                f".st-key-{key} [data-testid='stButton'] button p{{"
                f"font-size:20px !important;line-height:1.05 !important;margin:0 !important;"
                f"white-space:pre-line !important;}}"
            )

    pad_rules: list[str] = []
    for n in range(1, 10):
        k = f"sdk_n_{n}"
        if n == active_num:
            bg, fg, border = "#5D6591", "#FFFFFF", "1px solid #7C86B8"
        else:
            bg, fg, border = "#151B33", "#E2E8F0", "1px solid #262F54"
        pad_rules.append(
            f".st-key-{k} [data-testid='stButton'] button{{"
            f"background:{bg} !important;color:{fg} !important;border:{border} !important;"
            f"border-radius:12px !important;height:54px !important;min-height:54px !important;"
            f"font-size:20px !important;font-weight:700 !important;}}"
        )

    notes_bg = "#5D6591" if notes_mode else "#293152"
    notes_border = "#7C86B8" if notes_mode else "#3A446E"

    css = f"""
    <style>
    .stApp {{
        background: #0D1120;
    }}
    .block-container {{
        max-width: 980px !important;
        padding-top: 2rem !important;
    }}
    .sdk-shell {{
        background: #13182C;
        border: 1px solid #232C4E;
        border-radius: 24px;
        padding: 32px 34px 36px 34px;
        box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
    }}
    .sdk-title {{
        font-size: 38px;
        font-weight: 800;
        color: #F4F6FC;
        letter-spacing: -0.02em;
        margin: 0 0 22px 0;
        line-height: 1.1;
    }}
    .sdk-panel {{
        background: #1B223D;
        border: 1px solid #2A3459;
        border-radius: 20px;
        padding: 22px 22px 24px 22px;
    }}
    .sdk-meta-row {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        margin-bottom: 6px;
    }}
    .sdk-diff {{
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 0.08em;
        color: #E2E8F0;
        text-transform: uppercase;
    }}
    .sdk-timer {{
        font-size: 24px;
        font-weight: 800;
        color: #F8FAFC;
        font-variant-numeric: tabular-nums;
    }}
    .sdk-mistakes {{
        font-size: 18px;
        font-weight: 500;
        color: #B7C2DF;
        margin-bottom: 18px;
    }}
    .sdk-grid-wrap [data-testid='stHorizontalBlock'] {{
        gap: 0 !important;
        margin-bottom: 0 !important;
    }}
    .sdk-grid-wrap [data-testid='stColumn'] {{
        padding: 0 !important;
    }}
    .sdk-pad-wrap [data-testid='stHorizontalBlock'] {{
        gap: 12px !important;
        margin-bottom: 12px !important;
    }}
    .sdk-actions-wrap .st-key-sdk_notes_btn [data-testid='stButton'] button {{
        background: {notes_bg} !important;
        color: #F8FAFC !important;
        border: 1px solid {notes_border} !important;
        border-radius: 14px !important;
        height: 52px !important;
        font-size: 16px !important;
        font-weight: 700 !important;
    }}
    .sdk-actions-wrap .st-key-sdk_new_btn [data-testid='stButton'] button {{
        background: #2C3559 !important;
        color: #F8FAFC !important;
        border: 1px solid #3C4773 !important;
        border-radius: 14px !important;
        height: 52px !important;
        font-size: 16px !important;
        font-weight: 700 !important;
    }}
    {"".join(cell_rules)}
    {"".join(pad_rules)}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


# ============================================================
# RENDER
# ============================================================

def _cell_label(r: int, c: int) -> str:
    val = st.session_state.sdk_board[r][c]
    if val != 0:
        return str(val)
    marks = sorted(st.session_state.sdk_notes.get(f"{r}_{c}", set()))
    if not marks:
        return " "
    # Compact 3x3 note preview
    rows = []
    for i in range(0, 9, 3):
        chunk = [str(n) if n in marks else "·" for n in range(i + 1, i + 4)]
        rows.append(" ".join(chunk))
    return "\n".join(rows)


def render_sudoku():
    _sync_timer()

    selected = st.session_state.sdk_selected
    active_num = st.session_state.sdk_active_num
    notes_mode = st.session_state.sdk_notes_mode
    difficulty = st.session_state.sdk_difficulty
    mistakes = st.session_state.sdk_mistakes
    max_mistakes = st.session_state.sdk_max_mistakes
    elapsed = st.session_state.sdk_elapsed

    _inject_indigo_css(selected, active_num, notes_mode)

    with st.container(key="sdk_shell_wrap"):
        st.markdown('<div class="sdk-shell">', unsafe_allow_html=True)
        st.markdown('<div class="sdk-title">Indigo Hour</div>', unsafe_allow_html=True)

        board_col, side_col = st.columns([1.18, 1.0], gap="large", vertical_alignment="top")

        with board_col:
            st.markdown('<div class="sdk-grid-wrap">', unsafe_allow_html=True)
            for r in range(9):
                cols = st.columns(9, gap="small")
                for c in range(9):
                    with cols[c]:
                        with st.container(key=f"sdk_c_{r}_{c}"):
                            if st.button(
                                _cell_label(r, c),
                                key=f"btn_sdk_{r}_{c}",
                                use_container_width=True,
                            ):
                                st.session_state.sdk_selected = (r, c)
                                val = st.session_state.sdk_board[r][c]
                                if val != 0:
                                    st.session_state.sdk_active_num = val
                                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

        with side_col:
            st.markdown('<div class="sdk-panel">', unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class="sdk-meta-row">
                    <span class="sdk-diff">{difficulty}</span>
                    <span class="sdk-timer">{_format_timer(elapsed)}</span>
                </div>
                <div class="sdk-mistakes">Mistakes {mistakes} / {max_mistakes}</div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown('<div class="sdk-pad-wrap">', unsafe_allow_html=True)
            for row_idx in range(3):
                pad_cols = st.columns(3, gap="small")
                for col_idx in range(3):
                    num = row_idx * 3 + col_idx + 1
                    with pad_cols[col_idx]:
                        with st.container(key=f"sdk_n_{num}"):
                            if st.button(
                                str(num),
                                key=f"pad_sdk_{num}",
                                use_container_width=True,
                            ):
                                _apply_number(num)
                                st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

            st.markdown('<div class="sdk-actions-wrap">', unsafe_allow_html=True)
            act_left, act_right = st.columns(2, gap="small")
            with act_left:
                with st.container(key="sdk_notes_btn"):
                    notes_label = "Notes ✓" if notes_mode else "Notes"
                    if st.button(notes_label, key="btn_sdk_notes", use_container_width=True):
                        st.session_state.sdk_notes_mode = not notes_mode
                        st.rerun()
            with act_right:
                with st.container(key="sdk_new_btn"):
                    if st.button("New game", key="btn_sdk_new", use_container_width=True):
                        _init_game(difficulty)
                        st.rerun()
            st.markdown("</div>", unsafe_allow_html=True)

            status = st.session_state.sdk_status
            if status == "won":
                st.success(f"Puzzle solved in {_format_timer(elapsed)}!")
            elif status == "lost":
                st.error("Out of mistakes — hit New game to try again.")

            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)


render_sudoku()
