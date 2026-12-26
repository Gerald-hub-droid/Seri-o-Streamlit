"""Sudoku — Compact Streamlit view matching the reference dashboard layout."""

from __future__ import annotations

import random
import time
import streamlit as st

from core.ui import setup_page


setup_page("sudoku", "Sudoku", "Fill every row, column, and 3x3 box with numbers 1-9.", "🧩")

DIFFICULTY_CLUES = {"Easy": 42, "Medium": 34, "Hard": 28}


def _find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def _is_valid(board: list[list[int]], row: int, col: int, val: int) -> bool:
    if any(board[row][i] == val or board[i][col] == val for i in range(9)):
        return False
    br, bc = (row // 3) * 3, (col // 3) * 3
    return all(board[r][c] != val for r in range(br, br + 3) for c in range(bc, bc + 3))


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


def _generate_puzzle(difficulty: str = "Easy", seed: int | None = None) -> tuple[list[list[int]], list[list[int]]]:
    rng = random.Random(seed)
    solution = [[0] * 9 for _ in range(9)]
    _solve_board(solution, shuffle=True, rng=rng)
    puzzle = [row[:] for row in solution]
    cells = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(cells)
    removals = 81 - DIFFICULTY_CLUES.get(difficulty, 42)
    for r, c in cells:
        if removals <= 0:
            break
        backup = puzzle[r][c]
        puzzle[r][c] = 0
        test = [row[:] for row in puzzle]
        if _solve_board(test):
            removals -= 1
        else:
            puzzle[r][c] = backup
    return puzzle, solution


def _init_game(difficulty: str = "Easy", countdown: bool = True):
    seed = random.SystemRandom().randrange(1, 10**9)
    puzzle, solution = _generate_puzzle(difficulty=difficulty, seed=seed)
    now = time.monotonic()
    st.session_state.update({
        "sdk_difficulty": difficulty,
        "sdk_givens": puzzle,
        "sdk_solution": solution,
        "sdk_board": [row[:] for row in puzzle],
        "sdk_notes": {f"{r}_{c}": set() for r in range(9) for c in range(9)},
        "sdk_history": [],
        "sdk_selected": (0, 0),
        "sdk_active_num": 0,
        "sdk_notes_mode": False,
        "sdk_mistakes": 0,
        "sdk_max_mistakes": 3,
        "sdk_elapsed": 0.0,
        "sdk_last_tick": now,
        "sdk_countdown_end": now + 3.0 if countdown else 0.0,
        "sdk_status": "playing",
    })


if not all(k in st.session_state for k in ("sdk_board", "sdk_history", "sdk_notes", "sdk_solution", "sdk_givens")):
    _init_game("Easy", countdown=False)


def _countdown_remaining() -> int:
    end = float(st.session_state.get("sdk_countdown_end", 0.0))
    if end <= 0.0:
        return 0
    rem = end - time.monotonic()
    if rem <= 0.0:
        st.session_state.sdk_countdown_end = 0.0
        st.session_state.sdk_last_tick = time.monotonic()
        return 0
    return max(1, int(rem + 0.999))


def _sync_timer():
    now = time.monotonic()
    if _countdown_remaining() > 0:
        st.session_state.sdk_last_tick = now
        return
    last = st.session_state.get("sdk_last_tick", now)
    if st.session_state.get("sdk_status", "playing") == "playing":
        st.session_state.sdk_elapsed = st.session_state.get("sdk_elapsed", 0.0) + max(0.0, now - last)
    st.session_state.sdk_last_tick = now


def _format_timer(seconds: float) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins}:{secs:02d}"


def _push_history():
    hist = st.session_state.setdefault("sdk_history", [])
    hist.append({
        "board": [row[:] for row in st.session_state.sdk_board],
        "notes": {k: set(v) for k, v in st.session_state.setdefault("sdk_notes", {}).items()},
        "mistakes": st.session_state.get("sdk_mistakes", 0),
        "status": st.session_state.get("sdk_status", "playing"),
    })
    if len(hist) > 60:
        del hist[0]


def _clear_cell():
    _sync_timer()
    if _countdown_remaining() > 0 or st.session_state.get("sdk_status", "playing") != "playing":
        return
    r, c = st.session_state.get("sdk_selected", (0, 0))
    if st.session_state.sdk_givens[r][c] != 0:
        return
    notes = st.session_state.setdefault("sdk_notes", {})
    key = f"{r}_{c}"
    if st.session_state.sdk_board[r][c] == 0 and not notes.get(key):
        return
    _push_history()
    st.session_state.sdk_board[r][c] = 0
    notes[key] = set()


def _clear_related_notes(row: int, col: int, num: int):
    notes = st.session_state.setdefault("sdk_notes", {})
    for i in range(9):
        notes.setdefault(f"{row}_{i}", set()).discard(num)
        notes.setdefault(f"{i}_{col}", set()).discard(num)
    br, bc = (row // 3) * 3, (col // 3) * 3
    for r in range(br, br + 3):
        for c in range(bc, bc + 3):
            notes.setdefault(f"{r}_{c}", set()).discard(num)


def _apply_number(num: int):
    _sync_timer()
    st.session_state.sdk_active_num = num
    if _countdown_remaining() > 0 or st.session_state.get("sdk_status", "playing") != "playing":
        return
    r, c = st.session_state.get("sdk_selected", (0, 0))
    if st.session_state.sdk_givens[r][c] != 0:
        return
    board = st.session_state.sdk_board
    sol = st.session_state.sdk_solution
    notes = st.session_state.setdefault("sdk_notes", {})
    key = f"{r}_{c}"
    if st.session_state.get("sdk_notes_mode", False):
        if board[r][c] != 0:
            return
        _push_history()
        marks = notes.setdefault(key, set())
        marks.discard(num) if num in marks else marks.add(num)
        return
    if board[r][c] == sol[r][c] and board[r][c] != 0:
        return
    _push_history()
    if sol[r][c] == num:
        board[r][c] = num
        notes[key] = set()
        _clear_related_notes(r, c, num)
        if all(board[rr][cc] == sol[rr][cc] for rr in range(9) for cc in range(9)):
            st.session_state.sdk_status = "won"
    else:
        st.session_state.sdk_mistakes = st.session_state.get("sdk_mistakes", 0) + 1
        if st.session_state.sdk_mistakes >= st.session_state.get("sdk_max_mistakes", 3):
            st.session_state.sdk_status = "lost"


def _remaining_counts() -> dict[int, int]:
    counts = {n: 9 for n in range(1, 10)}
    for r in range(9):
        for c in range(9):
            val = st.session_state.sdk_board[r][c]
            if val != 0 and val == st.session_state.sdk_solution[r][c]:
                counts[val] = max(0, counts[val] - 1)
    return counts


@st.cache_data(show_spinner=False)
def _base_css() -> str:
    return """
    <style>
    .stApp{background:#0D1120;}
    .block-container{max-width:860px !important;padding-top:0.85rem !important;padding-bottom:1.25rem !important;}
    header[data-testid="stHeader"]{z-index:100 !important;}
    .sdk-title{text-align:center;font-size:32px;font-weight:800;color:#F8FAFC;margin:0 0 14px 0;letter-spacing:-0.02em;}

    /* Tight, seamless 9x9 board */
    .st-key-sdk_board_col,
    .st-key-sdk_board_col > [data-testid="stVerticalBlock"],
    .st-key-sdk_grid_box{
        position:relative !important;
        border-radius:14px !important;
        overflow:hidden !important;
    }
    .st-key-sdk_board_col > [data-testid="stVerticalBlock"]{gap:0 !important;}
    .st-key-sdk_grid_box{
        width:100% !important;
        max-width:468px !important;
        margin:0 auto !important;
        border:2px solid #64748B;
        background:#13182C;
        box-shadow:0 12px 28px rgba(0,0,0,0.35);
    }
    .st-key-sdk_grid_box [data-testid='stVerticalBlock'],
    .st-key-sdk_grid_box [data-testid='stHorizontalBlock']{
        gap:0 !important;
        row-gap:0 !important;
        column-gap:0 !important;
        margin:0 !important;
        padding:0 !important;
        min-height:48px !important;
        height:48px !important;
        line-height:0 !important;
    }
    .st-key-sdk_grid_box [data-testid='stColumn'],
    .st-key-sdk_grid_box [data-testid='stElementContainer'],
    .st-key-sdk_grid_box [data-testid='stButton']{
        flex:1 1 0 !important;
        width:100% !important;
        min-width:0 !important;
        padding:0 !important;
        margin:0 !important;
        gap:0 !important;
    }

    .st-key-sdk_countdown_slot,
    .st-key-sdk_countdown_slot > div,
    .st-key-sdk_countdown_slot [data-testid="stMarkdown"]{
        position:absolute !important;
        top:0 !important;
        left:0 !important;
        right:0 !important;
        height:436px !important;
        z-index:40 !important;
        pointer-events:none !important;
        margin:0 !important;
        padding:0 !important;
    }
    .sdk-countdown-overlay{
        width:100%;
        height:100%;
        display:flex;
        flex-direction:column;
        align-items:center;
        justify-content:center;
        text-align:center;
        background:#13182C;
        border:2px solid #64748B;
        border-radius:14px;
    }
    .sdk-countdown-num{font-size:76px;font-weight:800;color:#FFFFFF;line-height:1;text-shadow:0 6px 24px rgba(0,0,0,0.45);}
    .sdk-countdown-sub{font-size:18px;font-weight:600;color:#E2E8F0;margin-top:8px;}

    .sdk-stat-card{background:#182038;border:1px solid #2D395E;border-radius:14px;padding:11px 14px;margin-bottom:9px;}
    .sdk-stat-label{font-size:12px;font-weight:600;color:#94A3B8;margin-bottom:2px;}
    .sdk-stat-val{font-size:21px;font-weight:800;color:#F8FAFC;font-variant-numeric:tabular-nums;line-height:1.1;}
    .sdk-hint-card{background:#141B30;border:1px solid #283457;border-radius:14px;padding:11px 14px;font-size:12px;line-height:1.4;color:#94A3B8;margin-top:8px;}
    .sdk-footer{text-align:center;font-size:13px;color:#94A3B8;margin-top:14px;}
    .sdk-pad [data-testid='stHorizontalBlock']{gap:8px !important;margin-bottom:8px !important;}
    .sdk-diff-row [data-testid='stHorizontalBlock'],.sdk-act-row [data-testid='stHorizontalBlock']{gap:8px !important;margin-bottom:9px !important;}
    </style>
    """


def _inject_css(
    selected: tuple[int, int],
    active_num: int,
    notes_mode: bool,
    difficulty: str,
    countdown: int = 0,
):
    st.markdown(_base_css(), unsafe_allow_html=True)
    sel_r, sel_c = selected
    givens, board, sol = st.session_state.sdk_givens, st.session_state.sdk_board, st.session_state.sdk_solution
    notes_map = st.session_state.setdefault("sdk_notes", {})
    rules: list[str] = []
    is_counting = countdown > 0

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            is_given = givens[r][c] != 0
            same_area = (r // 3 == sel_r // 3 and c // 3 == sel_c // 3) or r == sel_r or c == sel_c

            if is_counting:
                bg, fg, fw = "#13182C", "transparent", "500"
            elif (r, c) == (sel_r, sel_c):
                bg, fg, fw = "#4F5D92", "#FFFFFF", "800"
            elif val != 0 and val == active_num:
                bg, fg, fw = "#3A4673", "#FFFFFF", "700"
            elif same_area:
                bg, fg, fw = "#252F4D", "#F8FAFC" if is_given else "#CBD5E1", "700" if is_given else "500"
            elif is_given:
                bg, fg, fw = "#2B3554", "#F8FAFC", "700"
            else:
                bg, fg, fw = "#1B233B", "#CBD5E1", "500"

            if not is_counting and val != 0 and val != sol[r][c]:
                bg, fg = "#7F1D1D", "#FECACA"

            shadows: list[str] = []
            if r in (3, 6):
                shadows.append("inset 0 2px 0 #94A3B8")
            if c in (3, 6):
                shadows.append("inset 2px 0 0 #94A3B8")
            box_shadow = ", ".join(shadows) if shadows else "none"

            fs = "8.5px" if (val == 0 and notes_map.get(f"{r}_{c}")) else "20px"
            extra_btn = "pointer-events:none !important;" if is_counting else ""

            rules.append(
                f".st-key-sdk_c_{r}_{c},"
                f".st-key-sdk_c_{r}_{c} > div{{width:100% !important;height:100% !important;margin:0 !important;padding:0 !important;}}"
                f".st-key-sdk_c_{r}_{c} [data-testid='stButton'] button{{"
                f"background:{bg} !important;color:{fg} !important;font-weight:{fw} !important;"
                f"border:none !important;border-radius:0 !important;"
                f"width:100% !important;height:48px !important;min-height:48px !important;max-height:48px !important;"
                f"padding:0 !important;margin:0 !important;box-shadow:{box_shadow} !important;"
                f"display:flex !important;align-items:center !important;justify-content:center !important;{extra_btn}}}"
                f".st-key-sdk_c_{r}_{c} [data-testid='stButton'] button p{{color:{fg} !important;font-size:{fs} !important;line-height:1.0 !important;margin:0 !important;white-space:pre-line !important;}}"
            )

    rem = _remaining_counts()
    for n in range(1, 10):
        selected_pad = n == active_num
        bg = "#2563EB" if selected_pad else "#182038"
        fg = "#FFFFFF" if selected_pad else ("#64748B" if rem[n] == 0 else "#F8FAFC")
        bd = "#3B82F6" if selected_pad else "#2D395E"
        rules.append(
            f".st-key-sdk_n_{n} [data-testid='stButton'] button{{background:{bg} !important;color:{fg} !important;border:1px solid {bd} !important;"
            f"border-radius:12px !important;height:52px !important;min-height:52px !important;padding:4px 0 !important;}}"
            f".st-key-sdk_n_{n} [data-testid='stButton'] button p{{white-space:pre-line !important;line-height:1.15 !important;margin:0 !important;}}"
            f".st-key-sdk_n_{n} [data-testid='stButton'] button p::first-line{{font-size:18px !important;font-weight:700 !important;}}"
        )

    for d in DIFFICULTY_CLUES:
        active = d == difficulty
        bg = "#2563EB" if active else "#182038"
        fg = "#FFFFFF" if active else "#E2E8F0"
        bd = "#2563EB" if active else "#334155"
        rules.append(
            f".st-key-sdk_diff_{d.lower()} [data-testid='stButton'] button{{background:{bg} !important;color:{fg} !important;"
            f"border:1px solid {bd} !important;border-radius:10px !important;height:38px !important;font-weight:700 !important;font-size:14px !important;}}"
        )

    notes_bg = "#2563EB" if notes_mode else "#182038"
    notes_bd = "#3B82F6" if notes_mode else "#334155"
    rules.append(f".st-key-sdk_notes_btn [data-testid='stButton'] button{{background:{notes_bg} !important;color:#F8FAFC !important;border:1px solid {notes_bd} !important;border-radius:12px !important;height:44px !important;font-weight:700 !important;}}")
    rules.append(".st-key-sdk_clear_btn [data-testid='stButton'] button{background:#182038 !important;color:#E2E8F0 !important;border:1px solid #334155 !important;border-radius:12px !important;height:44px !important;font-weight:700 !important;}")
    rules.append(".st-key-sdk_new_btn [data-testid='stButton'] button{background:#1E293B !important;color:#F8FAFC !important;border:1px solid #475569 !important;border-radius:12px !important;height:46px !important;font-weight:800 !important;font-size:15px !important;}")
    st.markdown(f"<style>{''.join(rules)}</style>", unsafe_allow_html=True)


def _cell_label(r: int, c: int) -> str:
    val = st.session_state.sdk_board[r][c]
    if val != 0:
        return str(val)
    marks = sorted(st.session_state.setdefault("sdk_notes", {}).get(f"{r}_{c}", set()))
    if not marks:
        return " "
    return "\n".join(" ".join(str(n) if n in marks else "·" for n in range(i + 1, i + 4)) for i in range(0, 9, 3))


@st.fragment(run_every=1)
def _countdown_ticker(slot):
    countdown = _countdown_remaining()
    if countdown > 0:
        slot.markdown(
            f'<div class="sdk-countdown-overlay">'
            f'<div class="sdk-countdown-num">{countdown}</div>'
            f'<div class="sdk-countdown-sub">Starting in</div>'
            f'</div>',
            unsafe_allow_html=True,
        )
    else:
        slot.empty()
        st.rerun(scope="fragment")


@st.fragment
def render_sudoku():
    countdown = _countdown_remaining()
    _sync_timer()

    selected = st.session_state.get("sdk_selected", (0, 0))
    active_num = st.session_state.get("sdk_active_num", 0)
    notes_mode = st.session_state.get("sdk_notes_mode", False)
    difficulty = st.session_state.get("sdk_difficulty", "Easy")
    mistakes = st.session_state.get("sdk_mistakes", 0)
    elapsed = st.session_state.get("sdk_elapsed", 0.0)
    rem = _remaining_counts()

    _inject_css(selected, active_num, notes_mode, difficulty, countdown=countdown)
    st.markdown('<h1 class="sdk-title">Sudoku</h1>', unsafe_allow_html=True)

    board_col, side_col = st.columns([1.35, 1.0], gap="large", vertical_alignment="top")

    with board_col, st.container(key="sdk_board_col"):
        overlay_slot = st.empty()
        if countdown > 0:
            _countdown_ticker(overlay_slot)
        with st.container(key="sdk_grid_box"):
            for r in range(9):
                cols = st.columns(9, gap=None)
                for c in range(9):
                    with cols[c], st.container(key=f"sdk_c_{r}_{c}"):
                        if st.button(_cell_label(r, c), key=f"btn_sdk_{r}_{c}", use_container_width=True):
                            _sync_timer()
                            st.session_state.sdk_selected = (r, c)
                            val = st.session_state.sdk_board[r][c]
                            if val != 0:
                                st.session_state.sdk_active_num = val
                            st.rerun(scope="fragment")

    with side_col:
        st.markdown('<div class="sdk-diff-row">', unsafe_allow_html=True)
        d_cols = st.columns(3, gap="small")
        for i, level in enumerate(DIFFICULTY_CLUES):
            with d_cols[i], st.container(key=f"sdk_diff_{level.lower()}"):
                if st.button(level, key=f"btn_sdk_diff_{level}", use_container_width=True):
                    _init_game(level, countdown=True)
                    st.rerun(scope="fragment")
        st.markdown("</div>", unsafe_allow_html=True)

        m_left, m_right = st.columns(2, gap="small")
        with m_left:
            st.markdown(
                f'<div class="sdk-stat-card"><div class="sdk-stat-label">Time</div><div class="sdk-stat-val">{_format_timer(elapsed)}</div></div>',
                unsafe_allow_html=True,
            )
        with m_right:
            st.markdown(
                f'<div class="sdk-stat-card"><div class="sdk-stat-label">Mistakes</div><div class="sdk-stat-val">{mistakes}</div></div>',
                unsafe_allow_html=True,
            )

        st.markdown('<div class="sdk-pad">', unsafe_allow_html=True)
        for row_idx in range(3):
            pad_cols = st.columns(3, gap="small")
            for col_idx in range(3):
                num = row_idx * 3 + col_idx + 1
                with pad_cols[col_idx], st.container(key=f"sdk_n_{num}"):
                    if st.button(f"{num}\n{rem[num]}", key=f"pad_sdk_{num}", use_container_width=True):
                        _apply_number(num)
                        st.rerun(scope="fragment")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="sdk-act-row">', unsafe_allow_html=True)
        a_left, a_right = st.columns(2, gap="small")
        with a_left, st.container(key="sdk_notes_btn"):
            if st.button("Notes ✓" if notes_mode else "Notes", key="btn_sdk_notes", use_container_width=True):
                _sync_timer()
                st.session_state.sdk_notes_mode = not notes_mode
                st.rerun(scope="fragment")
        with a_right, st.container(key="sdk_clear_btn"):
            if st.button("Clear cell", key="btn_sdk_clear", use_container_width=True):
                _clear_cell()
                st.rerun(scope="fragment")
        st.markdown("</div>", unsafe_allow_html=True)

        with st.container(key="sdk_new_btn"):
            if st.button("New game", key="btn_sdk_new", use_container_width=True):
                _init_game(difficulty, countdown=True)
                st.rerun(scope="fragment")

        st.markdown(
            '<div class="sdk-hint-card">Keyboard: arrows move, 1-9 fill, N notes, Backspace clears.</div>',
            unsafe_allow_html=True,
        )

        status = st.session_state.get("sdk_status", "playing")
        if status == "won":
            st.success(f"Solved in {_format_timer(elapsed)}!")
        elif status == "lost":
            st.error("Out of mistakes — click New game to try again.")

    st.markdown('<div class="sdk-footer">Fill every row, column, and 3x3 box with numbers 1-9.</div>', unsafe_allow_html=True)


render_sudoku()
