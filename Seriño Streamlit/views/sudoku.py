"""Indigo Hour — Compact Streamlit Sudoku view."""

from __future__ import annotations

import random
import time
import streamlit as st

from core.ui import setup_page


setup_page("sudoku", "Indigo Hour", "Dark indigo Sudoku board.", "🧩")

DIFFICULTY_CLUES = {"EASY": 42, "MEDIUM": 34, "HARD": 28}


def _find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def _is_valid(board: list[list[int]], row: int, col: int, val: int) -> bool:
    if any(board[row][c] == val or board[r][col] == val for r, c in [(row, i) for i in range(9)] + [(i, col) for i in range(9)]):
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


def _generate_puzzle(difficulty: str = "HARD", seed: int | None = None) -> tuple[list[list[int]], list[list[int]]]:
    rng = random.Random(seed)
    solution = [[0] * 9 for _ in range(9)]
    _solve_board(solution, shuffle=True, rng=rng)
    puzzle = [row[:] for row in solution]
    cells = [(r, c) for r in range(9) for c in range(9)]
    rng.shuffle(cells)
    removals = 81 - DIFFICULTY_CLUES.get(difficulty.upper(), 28)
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


def _init_game(difficulty: str = "HARD"):
    seed = random.SystemRandom().randrange(1, 10**9)
    puzzle, solution = _generate_puzzle(difficulty=difficulty, seed=seed)
    st.session_state.update({
        "sdk_difficulty": difficulty.upper(),
        "sdk_givens": puzzle,
        "sdk_solution": solution,
        "sdk_board": [row[:] for row in puzzle],
        "sdk_notes": {f"{r}_{c}": set() for r in range(9) for c in range(9)},
        "sdk_history": [],
        "sdk_selected": (0, 0),
        "sdk_active_num": 5,
        "sdk_notes_mode": False,
        "sdk_mistakes": 0,
        "sdk_max_mistakes": 3,
        "sdk_elapsed": 0.0,
        "sdk_last_tick": time.monotonic(),
        "sdk_status": "playing",
    })


if not all(k in st.session_state for k in ("sdk_board", "sdk_history", "sdk_notes", "sdk_solution", "sdk_givens")):
    _init_game("HARD")


def _sync_timer():
    now = time.monotonic()
    last = st.session_state.get("sdk_last_tick", now)
    if st.session_state.get("sdk_status", "playing") == "playing":
        st.session_state.sdk_elapsed = st.session_state.get("sdk_elapsed", 0.0) + max(0.0, now - last)
    st.session_state.sdk_last_tick = now


def _format_timer(seconds: float) -> str:
    mins, secs = divmod(max(0, int(seconds)), 60)
    return f"{mins:02d}:{secs:02d}"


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


def _undo_move():
    _sync_timer()
    hist = st.session_state.setdefault("sdk_history", [])
    if not hist:
        return
    snap = hist.pop()
    st.session_state.sdk_board = snap["board"]
    st.session_state.sdk_notes = snap["notes"]
    st.session_state.sdk_mistakes = snap["mistakes"]
    st.session_state.sdk_status = snap["status"]


def _erase_cell():
    _sync_timer()
    if st.session_state.get("sdk_status", "playing") != "playing":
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
    if st.session_state.get("sdk_status", "playing") != "playing":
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
    .block-container{max-width:860px !important;padding-top:1rem !important;}
    .sdk-shell{background:#13182C;border:1px solid #232C4E;border-radius:18px;padding:20px 22px;}
    .sdk-head{display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;}
    .sdk-title{font-size:28px;font-weight:800;color:#F4F6FC;margin:0;}
    .sdk-pill{font-size:11px;font-weight:700;color:#C7D2FE;background:#1D2542;border:1px solid #313D6B;border-radius:999px;padding:4px 10px;}
    .sdk-panel{background:#1B223D;border:1px solid #2A3459;border-radius:14px;padding:14px;}
    .sdk-meta{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2px;}
    .sdk-diff{font-size:11px;font-weight:800;letter-spacing:.08em;color:#E2E8F0;}
    .sdk-timer{font-size:20px;font-weight:800;color:#F8FAFC;font-variant-numeric:tabular-nums;}
    .sdk-err{font-size:13px;color:#B7C2DF;margin-bottom:10px;}
    .st-key-sdk_grid_box{border:2px solid #7C8BBF;border-radius:6px;overflow:hidden;background:#1B223D;}
    .st-key-sdk_grid_box [data-testid='stVerticalBlock'],.st-key-sdk_grid_box [data-testid='stHorizontalBlock']{gap:0 !important;margin:0 !important;}
    .st-key-sdk_grid_box [data-testid='stColumn']{padding:0 !important;margin:0 !important;}
    .sdk-pad [data-testid='stHorizontalBlock'],.sdk-act [data-testid='stHorizontalBlock']{gap:6px !important;margin-bottom:6px !important;}
    .sdk-diff-row [data-testid='stHorizontalBlock']{gap:6px !important;margin-top:6px !important;}
    </style>
    """


def _inject_css(selected: tuple[int, int], active_num: int, notes_mode: bool):
    st.markdown(_base_css(), unsafe_allow_html=True)
    sel_r, sel_c = selected
    givens, board, sol = st.session_state.sdk_givens, st.session_state.sdk_board, st.session_state.sdk_solution
    notes_map = st.session_state.setdefault("sdk_notes", {})
    rules: list[str] = []

    for r in range(9):
        for c in range(9):
            val = board[r][c]
            is_given = givens[r][c] != 0
            same_area = (r // 3 == sel_r // 3 and c // 3 == sel_c // 3) or r == sel_r or c == sel_c
            if (r, c) == (sel_r, sel_c):
                bg, fg, fw = "#5D6591", "#FFFFFF", "800"
            elif val != 0 and val == active_num:
                bg, fg, fw = "#434C78", "#FFFFFF", "700"
            elif same_area:
                bg, fg, fw = "#2A3256", "#E6EBF8" if is_given else "#CBD5F5", "700" if is_given else "500"
            elif is_given:
                bg, fg, fw = "#323C66", "#E6EBF8", "700"
            else:
                bg, fg, fw = "#1D2442", "#C5D0EC", "500"
            if val != 0 and val != sol[r][c]:
                bg, fg = "#6B2737", "#FECDD3"
            bt = "2px solid #7C8BBF" if r in (3, 6) else "none"
            bl = "2px solid #7C8BBF" if c in (3, 6) else "none"
            fs = "8.5px" if (val == 0 and notes_map.get(f"{r}_{c}")) else "17px"
            rules.append(
                f".st-key-sdk_c_{r}_{c} [data-testid='stButton'] button{{background:{bg} !important;color:{fg} !important;font-weight:{fw} !important;"
                f"border-top:{bt} !important;border-left:{bl} !important;border-right:none !important;border-bottom:none !important;"
                f"border-radius:0 !important;height:40px !important;min-height:40px !important;padding:0 !important;margin:0 !important;box-shadow:none !important;}}"
                f".st-key-sdk_c_{r}_{c} [data-testid='stButton'] button p{{font-size:{fs} !important;line-height:1.0 !important;margin:0 !important;white-space:pre-line !important;}}"
            )

    rem = _remaining_counts()
    for n in range(1, 10):
        bg, fg, bd = ("#5D6591", "#FFFFFF", "#7C86B8") if n == active_num else (("#141930", "#5B658E", "#222B4D") if rem[n] == 0 else ("#151B33", "#E2E8F0", "#262F54"))
        rules.append(f".st-key-sdk_n_{n} [data-testid='stButton'] button{{background:{bg} !important;color:{fg} !important;border:1px solid {bd} !important;border-radius:9px !important;height:40px !important;min-height:40px !important;font-size:16px !important;font-weight:700 !important;}}")

    cur_diff = st.session_state.get("sdk_difficulty", "HARD")
    for d in DIFFICULTY_CLUES:
        bg, fg, bd = ("#3A446E", "#FFFFFF", "#6E7BB0") if d == cur_diff else ("#151B33", "#9AA7CC", "#252F52")
        rules.append(f".st-key-sdk_diff_{d.lower()} [data-testid='stButton'] button{{background:{bg} !important;color:{fg} !important;border:1px solid {bd} !important;border-radius:8px !important;height:28px !important;min-height:28px !important;font-size:10px !important;font-weight:700 !important;}}")

    notes_bg = "#5D6591" if notes_mode else "#293152"
    rules.append(f".st-key-sdk_notes_btn [data-testid='stButton'] button{{background:{notes_bg} !important;color:#F8FAFC !important;border:1px solid #3A446E !important;border-radius:10px !important;height:38px !important;font-weight:700 !important;}}")
    rules.append(".st-key-sdk_new_btn [data-testid='stButton'] button{background:#2C3559 !important;color:#F8FAFC !important;border:1px solid #3C4773 !important;border-radius:10px !important;height:38px !important;font-weight:700 !important;}")
    rules.append(".st-key-sdk_undo_btn [data-testid='stButton'] button,.st-key-sdk_erase_btn [data-testid='stButton'] button{background:#171E38 !important;color:#CFD8F2 !important;border:1px solid #2A345C !important;border-radius:9px !important;height:32px !important;font-size:12px !important;}")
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
def render_sudoku():
    _sync_timer()
    selected = st.session_state.get("sdk_selected", (0, 0))
    active_num = st.session_state.get("sdk_active_num", 5)
    notes_mode = st.session_state.get("sdk_notes_mode", False)
    difficulty = st.session_state.get("sdk_difficulty", "HARD")
    mistakes = st.session_state.get("sdk_mistakes", 0)
    max_mistakes = st.session_state.get("sdk_max_mistakes", 3)
    elapsed = st.session_state.get("sdk_elapsed", 0.0)
    history = st.session_state.setdefault("sdk_history", [])
    rem = _remaining_counts()
    solved = sum(1 for r in range(9) for c in range(9) if st.session_state.sdk_board[r][c] == st.session_state.sdk_solution[r][c])

    _inject_css(selected, active_num, notes_mode)
    st.markdown(f'<div class="sdk-shell"><div class="sdk-head"><h1 class="sdk-title">Indigo Hour</h1><span class="sdk-pill">{solved}/81</span></div>', unsafe_allow_html=True)

    board_col, side_col = st.columns([1.15, 1.0], gap="medium", vertical_alignment="top")
    with board_col:
        with st.container(key="sdk_grid_box"):
            for r in range(9):
                cols = st.columns(9, gap="small")
                for c in range(9):
                    with cols[c], st.container(key=f"sdk_c_{r}_{c}"):
                        if st.button(_cell_label(r, c), key=f"btn_sdk_{r}_{c}", use_container_width=True):
                            _sync_timer()
                            st.session_state.sdk_selected = (r, c)
                            val = st.session_state.sdk_board[r][c]
                            if val != 0:
                                st.session_state.sdk_active_num = val
                            st.rerun()

    with side_col:
        st.markdown(
            f'<div class="sdk-panel"><div class="sdk-meta"><span class="sdk-diff">{difficulty}</span><span class="sdk-timer">{_format_timer(elapsed)}</span></div>'
            f'<div class="sdk-err">Mistakes {mistakes}/{max_mistakes}</div><div class="sdk-pad">',
            unsafe_allow_html=True,
        )
        for row_idx in range(3):
            pad_cols = st.columns(3, gap="small")
            for col_idx in range(3):
                num = row_idx * 3 + col_idx + 1
                with pad_cols[col_idx], st.container(key=f"sdk_n_{num}"):
                    if st.button(f"{num}\n·" if rem[num] == 0 else str(num), key=f"pad_sdk_{num}", use_container_width=True):
                        _apply_number(num)
                        st.rerun()
        st.markdown('</div><div class="sdk-act">', unsafe_allow_html=True)
        a1, a2 = st.columns(2, gap="small")
        with a1, st.container(key="sdk_notes_btn"):
            if st.button("Notes ✓" if notes_mode else "Notes", key="btn_sdk_notes", use_container_width=True):
                _sync_timer()
                st.session_state.sdk_notes_mode = not notes_mode
                st.rerun()
        with a2, st.container(key="sdk_new_btn"):
            if st.button("New game", key="btn_sdk_new", use_container_width=True):
                _init_game(difficulty)
                st.rerun()
        u1, u2 = st.columns(2, gap="small")
        with u1, st.container(key="sdk_undo_btn"):
            if st.button("Undo", key="btn_sdk_undo", use_container_width=True, disabled=not history):
                _undo_move()
                st.rerun()
        with u2, st.container(key="sdk_erase_btn"):
            if st.button("Erase", key="btn_sdk_erase", use_container_width=True):
                _erase_cell()
                st.rerun()
        st.markdown('</div><div class="sdk-diff-row">', unsafe_allow_html=True)
        d_cols = st.columns(3, gap="small")
        for i, level in enumerate(DIFFICULTY_CLUES):
            with d_cols[i], st.container(key=f"sdk_diff_{level.lower()}"):
                if st.button(level, key=f"btn_sdk_diff_{level}", use_container_width=True):
                    _init_game(level)
                    st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
        status = st.session_state.get("sdk_status", "playing")
        if status == "won":
            st.success(f"Solved in {_format_timer(elapsed)}!")
        elif status == "lost":
            st.error("Out of mistakes.")
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


render_sudoku()
