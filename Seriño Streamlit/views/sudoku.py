
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "sudoku",
    "Sudoku Corner",
    "Train your concentration, reasoning, and problem-solving skills.",
    "🔢",
)


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown(
    """
    <div style="
        background: linear-gradient(120deg, #263d83, #174f77);
        padding: 25px 28px;
        border-radius: 18px;
        margin-bottom: 22px;
        color: white;
    ">
        <h2 style="margin:0 0 8px 0; color:white;">
            🔢 Sudoku Corner
        </h2>
        <p style="margin:0; color:#d6e5fa;">
            Train your concentration, reasoning, and problem-solving skills.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# SUDOKU WIDGET
# =========================================================

SUDOKU_HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    font-family: Arial, Helvetica, sans-serif;
}

:root {
    --page: #141a32;
    --panel: #202a49;
    --cell: #1a2442;
    --given: #303c60;
    --line: #414d70;
    --box-line: #7180a9;
    --text: #f4f5ff;
    --muted: #c1cbe0;
    --accent: #535d8b;
    --error: #f06c78;
    --success: #63c9a5;
}

.game-card {
    position: relative;
    overflow: hidden;
    width: 100%;
    max-width: 1050px;
    margin: 0 auto;
    padding: 28px;
    background: var(--page);
    border: 2px solid #343b5c;
    border-radius: 22px;
    color: var(--text);
    box-shadow: 0 12px 35px rgba(0,0,0,.16);
}

/* COUNTDOWN OVERLAY */

.countdown-overlay {
    position: absolute;
    inset: 0;
    z-index: 1000;
    display: none;
    align-items: center;
    justify-content: center;
    background: rgba(12, 17, 39, 0.96);
    border-radius: 20px;
}

.countdown-overlay.active {
    display: flex;
}

.countdown-content {
    text-align: center;
}

.countdown-label {
    color: #c1cbe0;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 5px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.countdown-number {
    font-size: clamp(90px, 18vw, 150px);
    font-weight: 900;
    color: #a5b4fc;
    text-shadow: 0 0 35px rgba(129, 140, 248, 0.7);
    animation: countdownPop 0.65s ease;
}

@keyframes countdownPop {
    0% {
        transform: scale(0.35);
        opacity: 0;
    }
    60% {
        transform: scale(1.15);
        opacity: 1;
    }
    100% {
        transform: scale(1);
        opacity: 1;
    }
}

.game-title {
    font-size: 42px;
    line-height: 1.15;
    font-weight: 750;
    letter-spacing: -1px;
    margin: 0 0 26px;
    color: var(--text);
}

.game-layout {
    display: grid;
    grid-template-columns: minmax(0, 1.08fr) minmax(300px, 1fr);
    align-items: center;
    gap: 26px;
}

.board-wrap {
    width: 100%;
    max-width: 510px;
    margin: 0 auto;
}

.board {
    display: grid;
    grid-template-columns: repeat(9, minmax(0, 1fr));
    width: 100%;
    aspect-ratio: 1 / 1;
    border: 3px solid var(--box-line);
    background: var(--line);
    gap: 0;
    user-select: none;
}

.cell {
    position: relative;
    min-width: 0;
    min-height: 0;
    display: flex;
    justify-content: center;
    align-items: center;
    background: var(--cell);
    border-right: 1px solid var(--line);
    border-bottom: 1px solid var(--line);
    color: var(--text);
    font-size: clamp(15px, 2.5vw, 25px);
    font-weight: 500;
    cursor: pointer;
    padding: 0;
    transition: background .12s ease;
}

.cell:nth-child(3n) {
    border-right: 3px solid var(--box-line);
}

.cell:nth-child(9n) {
    border-right: none;
}

.cell:nth-child(n+19):nth-child(-n+27),
.cell:nth-child(n+46):nth-child(-n+54) {
    border-bottom: 3px solid var(--box-line);
}

.cell:nth-child(n+73) {
    border-bottom: none;
}

.cell.given {
    background: var(--given);
    color: #f5f6ff;
    font-weight: 700;
}

.cell.selected {
    background: var(--accent) !important;
    color: white !important;
    outline: 2px solid #aab6ed;
    outline-offset: -2px;
    z-index: 2;
}

.cell.related {
    background: #263253;
}

.cell.same-number {
    background: #39456c;
}

.cell.error {
    color: #ff9ba5 !important;
    background: #552f48 !important;
}

.cell .notes-grid {
    position: absolute;
    inset: 2px;
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: repeat(3, 1fr);
    align-items: center;
    justify-items: center;
    font-size: clamp(7px, 1vw, 10px);
    color: #bfcaf0;
    line-height: 1;
}

.cell .notes-grid span {
    display: flex;
    align-items: center;
    justify-content: center;
}

.side-panel {
    width: 100%;
    background: var(--panel);
    border: 1px solid #414d70;
    border-radius: 20px;
    padding: 22px;
}

.status-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
}

.difficulty-label {
    font-size: 17px;
    font-weight: 750;
    color: var(--text);
    letter-spacing: .3px;
}

.timer {
    font-size: 25px;
    font-weight: 750;
    color: var(--text);
    font-variant-numeric: tabular-nums;
}

.mistakes {
    margin: 15px 0 20px;
    color: var(--muted);
    font-size: 18px;
}

.mistakes strong {
    color: var(--text);
}

.mistake-dots {
    display: inline-flex;
    gap: 6px;
    margin-left: 8px;
    vertical-align: middle;
}

.mistake-dot {
    height: 8px;
    width: 8px;
    border-radius: 50%;
    background: #4b5879;
}

.mistake-dot.used {
    background: var(--error);
}

.number-pad {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
}

.number-button {
    border: 1px solid #293657;
    background: #18223f;
    color: var(--text);
    min-height: 55px;
    border-radius: 11px;
    font-size: 23px;
    font-weight: 750;
    cursor: pointer;
    transition: background .12s ease, transform .12s ease;
}

.number-button:hover {
    background: var(--accent);
    transform: translateY(-1px);
}

.number-button:disabled {
    opacity: .35;
    cursor: not-allowed;
    transform: none;
}

.number-button .count {
    display: block;
    font-size: 10px;
    font-weight: 500;
    color: #9eabc9;
    margin-top: 2px;
}

.action-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-top: 20px;
}

.action-button {
    min-height: 50px;
    border: 1px solid #303c60;
    border-radius: 11px;
    background: #2a3556;
    color: var(--text);
    font-size: 16px;
    font-weight: 700;
    cursor: pointer;
    padding: 10px;
}

.action-button:hover {
    background: #3a4770;
}

.action-button.active {
    background: var(--accent);
    border-color: #8795c7;
}

.action-button.primary {
    background: #535d8b;
    border-color: #7886b6;
}

.action-button.primary:hover {
    background: #6470a2;
}

.action-button:disabled {
    opacity: .4;
    cursor: not-allowed;
}

.selected-info {
    color: var(--muted);
    font-size: 13px;
    margin-top: 16px;
    min-height: 18px;
}

.number-counts {
    display: flex;
    justify-content: space-between;
    gap: 4px;
    margin-top: 18px;
}

.number-count {
    flex: 1;
    text-align: center;
    color: #c4cde4;
    font-size: 11px;
}

.number-count strong {
    display: block;
    color: white;
    font-size: 14px;
    margin-bottom: 3px;
}

.number-count.complete strong {
    color: var(--success);
}

.game-message {
    display: none;
    margin-top: 17px;
    padding: 12px 14px;
    border-radius: 10px;
    font-size: 14px;
    line-height: 1.5;
}

.game-message.show {
    display: block;
}

.game-message.success {
    background: rgba(58, 153, 117, .17);
    color: #8ee0bd;
    border: 1px solid rgba(99, 201, 165, .35);
}

.game-message.error {
    background: rgba(240, 108, 120, .14);
    color: #ffabb2;
    border: 1px solid rgba(240, 108, 120, .3);
}

.game-message.info {
    background: rgba(113, 128, 169, .16);
    color: #d1dcff;
    border: 1px solid rgba(113, 128, 169, .3);
}

.instructions {
    margin-top: 22px;
    border-top: 1px solid #343d5c;
    padding-top: 17px;
}

.instructions summary {
    color: #dce4fa;
    font-weight: 700;
    cursor: pointer;
    font-size: 14px;
}

.instructions-content {
    color: #bac6e1;
    font-size: 13px;
    line-height: 1.7;
    padding-top: 10px;
}

.instructions-content ul {
    padding-left: 20px;
}

.keyboard-hint {
    color: #8795b5;
    font-size: 11px;
    margin-top: 13px;
    text-align: center;
}

@media (max-width: 760px) {
    .game-card {
        padding: 16px;
        border-radius: 16px;
    }

    .game-title {
        font-size: 32px;
        margin-bottom: 18px;
    }

    .game-layout {
        grid-template-columns: 1fr;
        gap: 18px;
    }

    .board-wrap {
        max-width: 100%;
    }

    .side-panel {
        padding: 16px;
    }

    .cell {
        font-size: clamp(13px, 4vw, 22px);
    }

    .number-button {
        min-height: 48px;
    }
}
</style>
</head>

<body>

<div class="game-card">

    <div class="countdown-overlay" id="countdownOverlay">
        <div class="countdown-content">
            <div class="countdown-label">Get ready</div>
            <div class="countdown-number" id="countdownNumber">3</div>
        </div>
    </div>

    <h1 class="game-title">Indigo Hour</h1>

    <div class="game-layout">

        <div class="board-wrap">
            <div class="board" id="board"></div>
        </div>

        <div class="side-panel">

            <div class="status-row">
                <div class="difficulty-label" id="difficultyLabel">
                    MEDIUM
                </div>
                <div class="timer" id="timer">00:00</div>
            </div>

            <div class="mistakes">
                Mistakes <strong id="mistakeCount">0 / 3</strong>
                <span class="mistake-dots" id="mistakeDots">
                    <span class="mistake-dot"></span>
                    <span class="mistake-dot"></span>
                    <span class="mistake-dot"></span>
                </span>
            </div>

            <div class="number-pad" id="numberPad"></div>

            <div class="number-counts" id="numberCounts"></div>

            <div class="action-row">
                <button class="action-button" id="notesButton">
                    Notes
                </button>

                <button class="action-button primary" id="newGameButton">
                    New game
                </button>
            </div>

            <div class="action-row" style="margin-top:10px;">
                <button class="action-button" id="eraseButton">
                    Clear cell
                </button>

                <button class="action-button" id="difficultyButton">
                    Difficulty
                </button>
            </div>

            <div id="difficultyMenu" style="display:none; margin-top:10px;">
                <select id="difficultySelect" style="
                    width:100%;
                    padding:12px;
                    border-radius:9px;
                    background:#18223f;
                    color:#f4f5ff;
                    border:1px solid #414d70;
                    font-size:14px;
                ">
                    <option value="Easy">Easy</option>
                    <option value="Medium" selected>Medium</option>
                    <option value="Hard">Hard</option>
                </select>
            </div>

            <div class="selected-info" id="selectedInfo">
                Select a cell to begin.
            </div>

            <div class="game-message" id="gameMessage"></div>

            <div class="keyboard-hint">
                Keyboard: 1–9 enter · Backspace clear · N notes · Arrow keys move
            </div>

        </div>
    </div>

    <details class="instructions">
        <summary>How to play</summary>
        <div class="instructions-content">
            <ul>
                <li>Fill every empty cell with a number from 1 to 9.</li>
                <li>Each row must contain every number exactly once.</li>
                <li>Each column must contain every number exactly once.</li>
                <li>Each 3×3 box must contain every number exactly once.</li>
                <li>Select a cell and enter a number using the keypad or keyboard.</li>
                <li>Use Notes to record possible numbers in a cell.</li>
                <li>You can make up to three mistakes.</li>
            </ul>
        </div>
    </details>

</div>


<script>
(function () {
    "use strict";

    const SIZE = 9;

    let puzzle = [];
    let solution = [];
    let values = [];
    let notes = [];
    let selected = null;
    let mistakes = 0;
    let noteMode = false;
    let gameOver = false;
    let startedAt = null;
    let difficulty = "Medium";
    let timerInterval = null;
    let countdownInterval = null;
    let countdownTimeout = null;
    let countdownActive = false;

    const boardElement = document.getElementById("board");
    const numberPad = document.getElementById("numberPad");
    const numberCounts = document.getElementById("numberCounts");

    const timerElement = document.getElementById("timer");
    const mistakeElement = document.getElementById("mistakeCount");
    const mistakeDots = document.getElementById("mistakeDots");
    const difficultyLabel = document.getElementById("difficultyLabel");
    const selectedInfo = document.getElementById("selectedInfo");
    const gameMessage = document.getElementById("gameMessage");

    const notesButton = document.getElementById("notesButton");
    const newGameButton = document.getElementById("newGameButton");
    const eraseButton = document.getElementById("eraseButton");
    const difficultyButton = document.getElementById("difficultyButton");
    const difficultyMenu = document.getElementById("difficultyMenu");
    const difficultySelect = document.getElementById("difficultySelect");

    const countdownOverlay = document.getElementById("countdownOverlay");
    const countdownNumber = document.getElementById("countdownNumber");


    // -----------------------------------------------------
    // SUDOKU GENERATION
    // -----------------------------------------------------

    function shuffle(array) {
        const result = array.slice();

        for (let i = result.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [result[i], result[j]] = [result[j], result[i]];
        }

        return result;
    }

    function pattern(row, col) {
        return (3 * (row % 3) + Math.floor(row / 3) + col) % 9;
    }

    function makeSolution() {
        const groups = [0, 1, 2];

        const rows = shuffle(groups).flatMap(group =>
            shuffle([0, 1, 2]).map(n => group * 3 + n)
        );

        const cols = shuffle(groups).flatMap(group =>
            shuffle([0, 1, 2]).map(n => group * 3 + n)
        );

        const numbers = shuffle([1, 2, 3, 4, 5, 6, 7, 8, 9]);

        return rows.map(r =>
            cols.map(c => numbers[pattern(r, c)])
        );
    }

    function candidates(grid, row, col) {
        const used = new Set();

        for (let i = 0; i < 9; i++) {
            used.add(grid[row][i]);
            used.add(grid[i][col]);
        }

        const boxRow = Math.floor(row / 3) * 3;
        const boxCol = Math.floor(col / 3) * 3;

        for (let r = boxRow; r < boxRow + 3; r++) {
            for (let c = boxCol; c < boxCol + 3; c++) {
                used.add(grid[r][c]);
            }
        }

        const result = [];

        for (let n = 1; n <= 9; n++) {
            if (!used.has(n)) result.push(n);
        }

        return result;
    }

    function findBestEmpty(grid) {
        let best = null;
        let bestOptions = null;

        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                if (grid[r][c] !== 0) continue;

                const options = candidates(grid, r, c);

                if (options.length === 0) {
                    return { row: r, col: c, options: [] };
                }

                if (bestOptions === null || options.length < bestOptions.length) {
                    best = { row: r, col: c };
                    bestOptions = options;

                    if (options.length === 1) {
                        return { ...best, options };
                    }
                }
            }
        }

        if (best === null) return null;

        return { ...best, options: bestOptions };
    }

    function solveGrid(grid) {
        const empty = findBestEmpty(grid);

        if (!empty) return true;
        if (!empty.options.length) return false;

        for (const n of empty.options) {
            grid[empty.row][empty.col] = n;

            if (solveGrid(grid)) return true;

            grid[empty.row][empty.col] = 0;
        }

        return false;
    }

    function countSolutions(grid, limit = 2) {
        const empty = findBestEmpty(grid);

        if (!empty) return 1;
        if (!empty.options.length) return 0;

        let total = 0;

        for (const n of empty.options) {
            grid[empty.row][empty.col] = n;
            total += countSolutions(grid, limit - total);
            grid[empty.row][empty.col] = 0;

            if (total >= limit) return total;
        }

        return total;
    }

    function makePuzzle(level) {
        const solved = makeSolution();
        const grid = solved.map(row => row.slice());

        const targetHoles = {
            Easy: 38,
            Medium: 46,
            Hard: 52
        }[level];

        const positions = shuffle(
            Array.from({ length: 81 }, (_, i) => i)
        );

        let removed = 0;

        for (const index of positions) {
            if (removed >= targetHoles) break;

            const r = Math.floor(index / 9);
            const c = index % 9;
            const original = grid[r][c];

            grid[r][c] = 0;

            const test = grid.map(row => row.slice());

            if (countSolutions(test) === 1) {
                removed++;
            } else {
                grid[r][c] = original;
            }
        }

        return {
            puzzle: grid,
            solution: solved
        };
    }


    // -----------------------------------------------------
    // COUNTDOWN
    // -----------------------------------------------------

    function startCountdown() {
        if (countdownInterval) {
            clearInterval(countdownInterval);
            countdownInterval = null;
        }

        if (countdownTimeout) {
            clearTimeout(countdownTimeout);
            countdownTimeout = null;
        }

        countdownActive = true;

        let count = 3;

        countdownOverlay.classList.add("active");
        countdownNumber.textContent = count;
        countdownNumber.style.animation = "none";
        void countdownNumber.offsetWidth;
        countdownNumber.style.animation = "countdownPop 0.65s ease";

        countdownInterval = setInterval(() => {
            count--;

            if (count > 0) {
                countdownNumber.textContent = count;

                countdownNumber.style.animation = "none";
                void countdownNumber.offsetWidth;
                countdownNumber.style.animation = "countdownPop 0.65s ease";
            } else {
                clearInterval(countdownInterval);
                countdownInterval = null;

                countdownNumber.textContent = "GO!";

                countdownNumber.style.animation = "none";
                void countdownNumber.offsetWidth;
                countdownNumber.style.animation = "countdownPop 0.65s ease";

                countdownTimeout = setTimeout(() => {
                    countdownOverlay.classList.remove("active");

                    startedAt = Date.now();

                    if (timerInterval) {
                        clearInterval(timerInterval);
                    }

                    timerInterval = setInterval(updateTimer, 1000);

                    countdownActive = false;
                    countdownTimeout = null;
                }, 600);
            }
        }, 1000);
    }


    // -----------------------------------------------------
    // GAME INITIALIZATION
    // -----------------------------------------------------

    function startNewGame(level) {
        difficulty = level || difficulty;

        const generated = makePuzzle(difficulty);

        puzzle = generated.puzzle;
        solution = generated.solution;

        values = puzzle.map(row => row.slice());

        notes = Array.from(
            { length: 9 },
            () => Array.from({ length: 9 }, () => new Set())
        );

        selected = null;
        mistakes = 0;
        noteMode = false;
        gameOver = false;
        startedAt = null;

        if (timerInterval) {
            clearInterval(timerInterval);
            timerInterval = null;
        }

        difficultySelect.value = difficulty;
        difficultyLabel.textContent = difficulty.toUpperCase();

        notesButton.classList.remove("active");

        timerElement.textContent = "00:00";

        hideMessage();
        renderAll();

        startCountdown();
    }


    // -----------------------------------------------------
    // BOARD RENDERING
    // -----------------------------------------------------

    function renderBoard() {
        boardElement.innerHTML = "";

        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                const cell = document.createElement("button");

                cell.type = "button";
                cell.className = "cell";
                cell.setAttribute(
                    "aria-label",
                    `Row ${r + 1}, column ${c + 1}`
                );

                const value = values[r][c];
                const isGiven = puzzle[r][c] !== 0;

                const isSelected = selected &&
                    selected.row === r &&
                    selected.col === c;

                const selectedValue = selected
                    ? values[selected.row][selected.col]
                    : 0;

                const related = selected && (
                    selected.row === r ||
                    selected.col === c ||
                    (
                        Math.floor(selected.row / 3) === Math.floor(r / 3) &&
                        Math.floor(selected.col / 3) === Math.floor(c / 3)
                    )
                );

                if (isGiven) cell.classList.add("given");
                if (related) cell.classList.add("related");
                if (isSelected) cell.classList.add("selected");

                if (
                    value !== 0 &&
                    selectedValue !== 0 &&
                    value === selectedValue &&
                    !isSelected
                ) {
                    cell.classList.add("same-number");
                }

                if (value !== 0) {
                    cell.textContent = value;
                } else if (notes[r][c].size > 0) {
                    const notesGrid = document.createElement("div");
                    notesGrid.className = "notes-grid";

                    for (let n = 1; n <= 9; n++) {
                        const span = document.createElement("span");
                        span.textContent = notes[r][c].has(n) ? n : "";
                        notesGrid.appendChild(span);
                    }

                    cell.appendChild(notesGrid);
                } else {
                    cell.innerHTML = "&nbsp;";
                }

                cell.addEventListener("click", () => {
                    if (gameOver || countdownActive) return;

                    selected = { row: r, col: c };
                    renderAll();
                });

                boardElement.appendChild(cell);
            }
        }

        updateSelectedInfo();
    }


    // -----------------------------------------------------
    // NUMBER PAD AND COUNTS
    // -----------------------------------------------------

    function renderNumberPad() {
        numberPad.innerHTML = "";

        for (let n = 1; n <= 9; n++) {
            const button = document.createElement("button");

            button.type = "button";
            button.className = "number-button";

            const remaining = 9 - values.flat().filter(v => v === n).length;

            button.innerHTML = `
                ${n}
                <span class="count">${remaining} remaining</span>
            `;

            button.disabled = gameOver || countdownActive || remaining === 0;

            button.addEventListener("click", () => enterNumber(n));

            numberPad.appendChild(button);
        }

        renderNumberCounts();
    }

    function renderNumberCounts() {
        numberCounts.innerHTML = "";

        for (let n = 1; n <= 9; n++) {
            const count = values.flat().filter(v => v === n).length;
            const item = document.createElement("div");

            item.className = "number-count";

            if (count >= 9) item.classList.add("complete");

            item.innerHTML = `
                <strong>${n}</strong>
                ${count}/9
            `;

            numberCounts.appendChild(item);
        }
    }


    // -----------------------------------------------------
    // CELL INTERACTION
    // -----------------------------------------------------

    function enterNumber(number) {
        if (gameOver || countdownActive || !selected) {
            if (!selected && !countdownActive) {
                showMessage("Select a cell first.", "info");
            }
            return;
        }

        const r = selected.row;
        const c = selected.col;

        if (puzzle[r][c] !== 0) {
            showMessage("Original puzzle numbers cannot be changed.", "info");
            return;
        }

        hideMessage();

        if (noteMode) {
            if (notes[r][c].has(number)) {
                notes[r][c].delete(number);
            } else {
                notes[r][c].add(number);
            }

            renderAll();
            return;
        }

        notes[r][c].clear();

        if (number === solution[r][c]) {
            values[r][c] = number;

            if (isPuzzleComplete()) {
                gameOver = true;

                if (timerInterval) {
                    clearInterval(timerInterval);
                    timerInterval = null;
                }

                showMessage(
                    `Congratulations! You solved the puzzle in ${timerElement.textContent}.`,
                    "success"
                );
            }
        } else {
            mistakes++;

            if (mistakes >= 3) {
                gameOver = true;

                if (timerInterval) {
                    clearInterval(timerInterval);
                    timerInterval = null;
                }

                showMessage(
                    "Game over! You reached the maximum of three mistakes. Start a new game to try again.",
                    "error"
                );
            } else {
                showMessage(
                    `That number is incorrect. You have ${3 - mistakes} mistake(s) remaining.`,
                    "error"
                );
            }
        }

        renderAll();
    }

    function clearSelected() {
        if (gameOver || countdownActive || !selected) return;

        const r = selected.row;
        const c = selected.col;

        if (puzzle[r][c] !== 0) return;

        values[r][c] = 0;
        notes[r][c].clear();

        hideMessage();
        renderAll();
    }

    function toggleNotes() {
        if (gameOver || countdownActive) return;

        noteMode = !noteMode;

        notesButton.classList.toggle("active", noteMode);

        if (noteMode) {
            showMessage(
                "Notes mode is active. Select a number to add or remove a note.",
                "info"
            );
        } else {
            hideMessage();
        }
    }


    // -----------------------------------------------------
    // KEYBOARD CONTROLS
    // -----------------------------------------------------

    document.addEventListener("keydown", function (event) {
        if (gameOver || countdownActive) return;

        if (event.key >= "1" && event.key <= "9") {
            enterNumber(Number(event.key));
            return;
        }

        if (
            event.key === "Backspace" ||
            event.key === "Delete" ||
            event.key === "0"
        ) {
            clearSelected();
            return;
        }

        if (event.key.toLowerCase() === "n") {
            toggleNotes();
            return;
        }

        if (!selected) return;

        let { row, col } = selected;

        if (event.key === "ArrowUp") row = Math.max(0, row - 1);
        else if (event.key === "ArrowDown") row = Math.min(8, row + 1);
        else if (event.key === "ArrowLeft") col = Math.max(0, col - 1);
        else if (event.key === "ArrowRight") col = Math.min(8, col + 1);
        else return;

        event.preventDefault();

        selected = { row, col };
        renderAll();
    });


    // -----------------------------------------------------
    // GAME STATUS
    // -----------------------------------------------------

    function isPuzzleComplete() {
        for (let r = 0; r < 9; r++) {
            for (let c = 0; c < 9; c++) {
                if (values[r][c] !== solution[r][c]) {
                    return false;
                }
            }
        }

        return true;
    }

    function updateMistakes() {
        mistakeElement.textContent = `${mistakes} / 3`;

        const dots = mistakeDots.querySelectorAll(".mistake-dot");

        dots.forEach((dot, index) => {
            dot.classList.toggle("used", index < mistakes);
        });
    }

    function updateSelectedInfo() {
        if (!selected) {
            selectedInfo.textContent = "Select a cell to begin.";
            return;
        }

        selectedInfo.textContent =
            `Selected cell: Row ${selected.row + 1}, Column ${selected.col + 1}`;
    }

    function updateTimer() {
        if (gameOver || startedAt === null) return;

        const elapsed = Math.floor((Date.now() - startedAt) / 1000);

        const minutes = Math.floor(elapsed / 60);
        const seconds = elapsed % 60;

        timerElement.textContent =
            String(minutes).padStart(2, "0") +
            ":" +
            String(seconds).padStart(2, "0");
    }

    function showMessage(message, type) {
        gameMessage.textContent = message;
        gameMessage.className = `game-message show ${type}`;
    }

    function hideMessage() {
        gameMessage.textContent = "";
        gameMessage.className = "game-message";
    }

    function renderAll() {
        renderBoard();
        renderNumberPad();
        updateMistakes();

        if (gameOver) {
            numberPad.querySelectorAll("button").forEach(button => {
                button.disabled = true;
            });
        }
    }


    // -----------------------------------------------------
    // CONTROL EVENTS
    // -----------------------------------------------------

    notesButton.addEventListener("click", toggleNotes);

    eraseButton.addEventListener("click", clearSelected);

    newGameButton.addEventListener("click", () => {
        startNewGame(difficulty);
    });

    difficultyButton.addEventListener("click", () => {
        difficultyMenu.style.display =
            difficultyMenu.style.display === "none"
                ? "block"
                : "none";
    });

    difficultySelect.addEventListener("change", () => {
        startNewGame(difficultySelect.value);
        difficultyMenu.style.display = "none";
    });


    // -----------------------------------------------------
    // START
    // -----------------------------------------------------

    startNewGame("Medium");

})();
</script>

</body>
</html>
"""


# =========================================================
# RENDER INTERACTIVE GAME
# =========================================================

components.html(
    SUDOKU_HTML,
    height=940,
    scrolling=True,
)
