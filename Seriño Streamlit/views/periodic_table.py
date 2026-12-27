
import streamlit as st
import streamlit.components.v1 as components
import json
import html

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Explore all 118 chemical elements and their properties.",
    "⚛️",
)


# =========================================================
# ELEMENT DATA NORMALIZATION
# =========================================================

def get_value(element, *keys, default=None):
    """Read a property from either a dictionary or an object."""
    if isinstance(element, dict):
        for key in keys:
            if key in element and element[key] is not None:
                return element[key]

    for key in keys:
        if hasattr(element, key):
            value = getattr(element, key)
            if value is not None:
                return value

    return default


def normalize_element(element):
    """Normalize element data into a consistent format."""

    if isinstance(element, (tuple, list)):
        values = list(element)

        atomic_number = values[0] if len(values) > 0 else 0
        symbol = values[1] if len(values) > 1 else ""
        name = values[2] if len(values) > 2 else ""
        atomic_mass = values[3] if len(values) > 3 else ""

        category = "Unknown"
        period = None
        group = None

    else:
        atomic_number = get_value(
            element, "atomic_number", "number", "atomicNumber", "Z", default=0
        )
        symbol = get_value(element, "symbol", default="")
        name = get_value(element, "name", default="")
        atomic_mass = get_value(
            element, "atomic_mass", "atomicMass", "mass", "atomic_weight",
            default=""
        )

        category = get_value(
            element, "category", "element_category", "family",
            default="Unknown"
        )

        period = get_value(
            element, "period", "row", default=None
        )

        group = get_value(
            element, "group", "column", default=None
        )

    try:
        atomic_number = int(atomic_number)
    except (ValueError, TypeError):
        atomic_number = 0

    try:
        period = int(period) if period is not None else None
    except (ValueError, TypeError):
        period = None

    try:
        group = int(group) if group is not None else None
    except (ValueError, TypeError):
        group = None

    return {
        "number": atomic_number,
        "symbol": str(symbol),
        "name": str(name),
        "mass": str(atomic_mass),
        "category": str(category),
        "period": period,
        "group": group,
    }


ELEMENT_LIST = [
    normalize_element(element)
    for element in ELEMENTS
]

ELEMENT_LIST = [
    element for element in ELEMENT_LIST
    if element["number"] > 0
]

ELEMENT_LIST.sort(key=lambda element: element["number"])

ELEMENT_BY_NUMBER = {
    element["number"]: element
    for element in ELEMENT_LIST
}


# =========================================================
# PERIODIC TABLE POSITIONS
# =========================================================

# Standard positions for the 18-column periodic table.
# Lanthanides and actinides are rendered separately.

PERIOD_GROUPS = {
    1: {
        1: 1,
        2: 18,
    },
    2: {
        3: 1, 4: 2,
        5: 13, 6: 14, 7: 15, 8: 16, 9: 17, 10: 18,
    },
    3: {
        11: 1, 12: 2,
        13: 13, 14: 14, 15: 15, 16: 16, 17: 17, 18: 18,
    },
    4: {
        19: 1, 20: 2, 21: 3, 22: 4, 23: 5, 24: 6,
        25: 7, 26: 8, 27: 9, 28: 10, 29: 11, 30: 12,
        31: 13, 32: 14, 33: 15, 34: 16, 35: 17, 36: 18,
    },
    5: {
        37: 1, 38: 2, 39: 3, 40: 4, 41: 5, 42: 6,
        43: 7, 44: 8, 45: 9, 46: 10, 47: 11, 48: 12,
        49: 13, 50: 14, 51: 15, 52: 16, 53: 17, 54: 18,
    },
    6: {
        55: 1, 56: 2,
        72: 4, 73: 5, 74: 6, 75: 7, 76: 8, 77: 9,
        78: 10, 79: 11, 80: 12, 81: 13, 82: 14,
        83: 15, 84: 16, 85: 17, 86: 18,
    },
    7: {
        87: 1, 88: 2,
        104: 4, 105: 5, 106: 6, 107: 7, 108: 8,
        109: 9, 110: 10, 111: 11, 112: 12,
        113: 13, 114: 14, 115: 15, 116: 16,
        117: 17, 118: 18,
    },
}


# Derive positions from the standard layout.
POSITION_BY_NUMBER = {}

for period, elements in PERIOD_GROUPS.items():
    for number, group in elements.items():
        POSITION_BY_NUMBER[number] = (period, group)


# =========================================================
# CATEGORY COLORS
# =========================================================

DEFAULT_COLORS = {
    "Alkali metal": "#e76f51",
    "Alkaline earth metal": "#e9a23b",
    "Transition metal": "#d6b84c",
    "Post-transition metal": "#6da9d8",
    "Metalloid": "#5bb89a",
    "Nonmetal": "#58a6a6",
    "Halogen": "#8c83d8",
    "Noble gas": "#bd83d8",
    "Lanthanide": "#d982a6",
    "Actinide": "#bd7795",
    "Unknown": "#64748b",
}


def category_color(category):
    """Find a category color while supporting different category names."""

    if category in CATEGORY_COLORS:
        return CATEGORY_COLORS[category]

    category_lower = category.lower().replace("_", " ").strip()

    for name, color in DEFAULT_COLORS.items():
        if name.lower() == category_lower:
            return color

    for name, color in DEFAULT_COLORS.items():
        if name.lower() in category_lower or category_lower in name.lower():
            return color

    return DEFAULT_COLORS["Unknown"]


# =========================================================
# PREPARE ELEMENTS FOR HTML
# =========================================================

for element in ELEMENT_LIST:
    number = element["number"]

    if number in (57, 89):
        element["period"] = 6 if number == 57 else 7
        element["group"] = 3

    elif number in POSITION_BY_NUMBER:
        element["period"], element["group"] = POSITION_BY_NUMBER[number]

    elif 58 <= number <= 71:
        element["period"] = 6
        element["group"] = None

    elif 90 <= number <= 103:
        element["period"] = 7
        element["group"] = None

    element["color"] = category_color(element["category"])


ELEMENT_JSON = json.dumps(ELEMENT_LIST, ensure_ascii=False)


# =========================================================
# HTML
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    color: #eaf2ff;
    font-family: Arial, Helvetica, sans-serif;
    overflow-x: hidden;
}

:root {
    --background: #071426;
    --panel: #0d1d33;
    --border: rgba(148, 163, 184, 0.16);
    --muted: #91a4bd;
    --text: #edf5ff;
    --accent: #38bdf8;
}

/* =====================================================
   MAIN CONTAINER
===================================================== */

.periodic-container {
    width: 100%;
    padding: 8px 4px 18px;
}

/* =====================================================
   CONTROLS
===================================================== */

.controls {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 18px;
}

.search-box {
    flex: 1;
    min-width: 210px;
}

.search-box input,
.controls select {
    width: 100%;
    height: 42px;
    padding: 0 13px;
    border: 1px solid var(--border);
    border-radius: 9px;
    background: #0d1d33;
    color: white;
    outline: none;
    font-size: 13px;
}

.search-box input:focus,
.controls select:focus {
    border-color: #38bdf8;
}

.controls select {
    width: 180px;
    cursor: pointer;
}

.controls option {
    background: #0d1d33;
    color: white;
}

/* =====================================================
   TABLE SCROLL AREA
===================================================== */

.table-scroll {
    width: 100%;
    overflow-x: auto;
    overflow-y: hidden;
    padding-bottom: 8px;
    scrollbar-width: thin;
    scrollbar-color: #29435f transparent;
}

.table-scroll::-webkit-scrollbar {
    height: 6px;
}

.table-scroll::-webkit-scrollbar-track {
    background: transparent;
}

.table-scroll::-webkit-scrollbar-thumb {
    background: #29435f;
    border-radius: 20px;
}

/* =====================================================
   PERIODIC GRID
===================================================== */

.periodic-grid {
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
    width: 100%;
    min-width: 1050px;
}

/* =====================================================
   GROUP LABELS
===================================================== */

#group-labels {
    margin-bottom: 7px;
}

.group-label {
    text-align: center;
    color: #7f95af;
    font-size: 10px;
    font-weight: 700;
    padding: 5px 0;
}

/* =====================================================
   ELEMENT TILES
===================================================== */

.element {
    position: relative;
    min-width: 0;
    min-height: 88px;
    padding: 7px 5px 6px;
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 7px;
    background: #152943;
    color: white;
    cursor: pointer;
    text-align: left;
    overflow: hidden;
    transition: transform 0.15s ease,
                border-color 0.15s ease,
                filter 0.15s ease,
                opacity 0.15s ease;
}

.element:hover {
    transform: translateY(-3px);
    border-color: rgba(255,255,255,0.8);
    filter: brightness(1.13);
    z-index: 2;
}

.element.selected {
    outline: 2px solid #ffffff;
    outline-offset: 1px;
    z-index: 3;
}

.element.dimmed {
    opacity: 0.13;
    filter: grayscale(0.8);
}

.atomic-number {
    display: block;
    font-size: 10px;
    line-height: 1.2;
    color: rgba(255,255,255,0.82);
}

.symbol {
    display: block;
    font-size: clamp(19px, 1.7vw, 25px);
    font-weight: 800;
    line-height: 1.2;
    margin: 5px 0 3px;
    letter-spacing: -0.5px;
}

.element-name {
    display: block;
    font-size: 9px;
    line-height: 1.2;
    overflow: hidden;
    white-space: nowrap;
    text-overflow: ellipsis;
    color: rgba(255,255,255,0.9);
}

.atomic-mass {
    display: block;
    font-size: 8px;
    color: rgba(255,255,255,0.7);
    margin-top: 3px;
}

/* =====================================================
   PLACEHOLDERS FOR F-BLOCK
===================================================== */

.series-placeholder {
    min-height: 88px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    border: 1px dashed #7693b5;
    border-radius: 7px;
    background: rgba(56,189,248,0.08);
    color: #c4e9ff;
    text-align: center;
    cursor: pointer;
    padding: 4px;
    transition: background 0.2s ease;
}

.series-placeholder:hover {
    background: rgba(56,189,248,0.18);
}

.series-range {
    font-size: 15px;
    font-weight: 800;
}

.series-arrow {
    font-size: 19px;
    line-height: 1.1;
    margin: 1px 0;
}

.series-name {
    font-size: 8px;
    font-weight: 700;
    letter-spacing: 0.4px;
}

/* =====================================================
   F-BLOCK
===================================================== */

.f-block {
    margin-top: 22px;
    display: flex;
    flex-direction: column;
    gap: 9px;
    min-width: 1050px;
}

.f-row {
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
}

.series-label {
    grid-column: 1 / 4;
    display: flex;
    align-items: center;
    padding-left: 7px;
    color: #a9bfd8;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.f-element {
    min-height: 76px;
}

/* =====================================================
   ELEMENT DETAILS
===================================================== */

.details-panel {
    margin-top: 22px;
    padding: 20px;
    background: linear-gradient(135deg, #10243d, #0b192c);
    border: 1px solid var(--border);
    border-radius: 13px;
    min-height: 160px;
}

.details-empty {
    min-height: 120px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: #8fa5c0;
    font-size: 13px;
}

.details-content {
    display: none;
}

.details-top {
    display: flex;
    align-items: center;
    gap: 20px;
    flex-wrap: wrap;
}

.details-symbol {
    width: 100px;
    height: 100px;
    border-radius: 12px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    color: white;
    flex-shrink: 0;
}

.details-symbol strong {
    font-size: 39px;
    line-height: 1;
}

.details-symbol span {
    font-size: 11px;
    margin-top: 6px;
}

.details-heading {
    flex: 1;
    min-width: 180px;
}

.details-heading h2 {
    font-size: 25px;
    margin: 0 0 6px;
    color: white;
}

.details-heading p {
    color: #a5b8ce;
    margin: 0;
    font-size: 13px;
}

.details-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(135px, 1fr));
    gap: 9px;
    margin-top: 19px;
}

.detail-item {
    padding: 12px;
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 8px;
}

.detail-label {
    color: #91a4bd;
    font-size: 10px;
    margin-bottom: 6px;
}

.detail-value {
    color: #f1f7ff;
    font-size: 14px;
    font-weight: 700;
}

/* =====================================================
   LEGEND
===================================================== */

.legend {
    margin-top: 20px;
    padding: 15px;
    border: 1px solid var(--border);
    border-radius: 10px;
    background: rgba(13,29,51,0.65);
}

.legend-title {
    color: #dbeafe;
    font-size: 12px;
    font-weight: 800;
    margin-bottom: 12px;
}

.legend-items {
    display: flex;
    flex-wrap: wrap;
    gap: 11px 17px;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 10px;
    color: #b5c5d9;
}

.legend-color {
    width: 11px;
    height: 11px;
    border-radius: 3px;
}

/* =====================================================
   RESPONSIVE
===================================================== */

@media (max-width: 650px) {
    .periodic-container {
        padding: 5px 0;
    }

    .controls select {
        flex: 1;
        min-width: 135px;
    }

    .details-panel {
        padding: 13px;
    }
}

</style>
</head>

<body>

<div class="periodic-container">

    <!-- CONTROLS -->

    <div class="controls">

        <div class="search-box">
            <input
                id="searchInput"
                type="text"
                placeholder="Search by element name, symbol, or atomic number..."
                autocomplete="off"
            >
        </div>

        <select id="categoryFilter">
            <option value="all">All Categories</option>
        </select>

        <select id="blockFilter">
            <option value="all">All Blocks</option>
            <option value="s">S-block</option>
            <option value="p">P-block</option>
            <option value="d">D-block</option>
            <option value="f">F-block</option>
        </select>

        <select id="stateFilter">
            <option value="all">All States</option>
            <option value="Solid">Solid</option>
            <option value="Liquid">Liquid</option>
            <option value="Gas">Gas</option>
            <option value="Unknown">Unknown</option>
        </select>

    </div>


    <!-- PERIODIC TABLE -->

    <div class="table-scroll">

        <div id="group-labels"
             class="periodic-grid"></div>

        <div id="main-table"
             class="periodic-grid"></div>

        <div class="f-block">

            <div class="series-label">LANTHANIDES</div>

            <div id="lanthanides"
                 class="periodic-grid"></div>

            <div class="series-label">ACTINIDES</div>

            <div id="actinides"
                 class="periodic-grid"></div>

        </div>

    </div>


    <!-- ELEMENT DETAILS -->

    <div class="details-panel">

        <div class="details-empty" id="detailsEmpty">
            Select an element to explore its properties.
        </div>

        <div class="details-content" id="detailsContent">

            <div class="details-top">

                <div class="details-symbol" id="detailsSymbol">
                    <strong id="detailsSymbolText"></strong>
                    <span id="detailsNumber"></span>
                </div>

                <div class="details-heading">
                    <h2 id="detailsName"></h2>
                    <p id="detailsCategory"></p>
                </div>

            </div>

            <div class="details-grid">

                <div class="detail-item">
                    <div class="detail-label">Atomic Number</div>
                    <div class="detail-value" id="detailAtomicNumber"></div>
                </div>

                <div class="detail-item">
                    <div class="detail-label">Atomic Mass</div>
                    <div class="detail-value" id="detailMass"></div>
                </div>

                <div class="detail-item">
                    <div class="detail-label">Period</div>
                    <div class="detail-value" id="detailPeriod"></div>
                </div>

                <div class="detail-item">
                    <div class="detail-label">Group</div>
                    <div class="detail-value" id="detailGroup"></div>
                </div>

                <div class="detail-item">
                    <div class="detail-label">Block</div>
                    <div class="detail-value" id="detailBlock"></div>
                </div>

                <div class="detail-item">
                    <div class="detail-label">Element Category</div>
                    <div class="detail-value" id="detailCategory"></div>
                </div>

            </div>

        </div>

    </div>


    <!-- LEGEND -->

    <div class="legend">

        <div class="legend-title">ELEMENT CATEGORIES</div>

        <div class="legend-items" id="legendItems"></div>

    </div>

</div>


<script>

const elements = __ELEMENT_DATA__;

const categoryColors = __CATEGORY_COLORS__;

const mainTable = document.getElementById("main-table");
const groupLabels = document.getElementById("group-labels");

const lanthanidesContainer = document.getElementById("lanthanides");
const actinidesContainer = document.getElementById("actinides");

const searchInput = document.getElementById("searchInput");
const categoryFilter = document.getElementById("categoryFilter");
const blockFilter = document.getElementById("blockFilter");
const stateFilter = document.getElementById("stateFilter");

let selectedElement = null;


/* =====================================================
   ELEMENT HELPERS
===================================================== */

function getElement(number) {
    return elements.find(element => element.number === number);
}


function getBlock(element) {

    const number = element.number;

    if ((number >= 57 && number <= 71) ||
        (number >= 89 && number <= 103)) {
        return "f";
    }

    if ([2, 10, 18, 36, 54, 86, 118].includes(number)) {
        return "p";
    }

    if (number <= 4 || number === 11 || number === 12 ||
        number === 19 || number === 20 ||
        number === 37 || number === 38 ||
        number === 55 || number === 56 ||
        number === 87 || number === 88) {
        return "s";
    }

    if (number >= 21 && number <= 30 ||
        number >= 39 && number <= 48 ||
        number >= 72 && number <= 80 ||
        number >= 104 && number <= 112) {
        return "d";
    }

    return "p";
}


function getState(element) {

    const number = element.number;

    if ([1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86, 118].includes(number)) {
        return "Gas";
    }

    if ([35, 80].includes(number)) {
        return "Liquid";
    }

    if (number >= 1 && number <= 118) {
        return "Solid";
    }

    return "Unknown";
}


function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);
}


/* =====================================================
   CREATE ELEMENT TILE
===================================================== */

function createElementTile(element, extraClass = "") {

    const button = document.createElement("button");

    button.type = "button";
    button.className = "element " + extraClass;

    button.dataset.number = element.number;
    button.dataset.category = element.category;
    button.dataset.block = getBlock(element);
    button.dataset.state = getState(element);

    button.style.background =
        "linear-gradient(145deg, " + element.color + ", " +
        adjustColor(element.color, -35) + ")";

    button.innerHTML = `
        <span class="atomic-number">${element.number}</span>
        <span class="symbol">${escapeHTML(element.symbol)}</span>
        <span class="element-name">${escapeHTML(element.name)}</span>
        <span class="atomic-mass">${escapeHTML(element.mass)}</span>
    `;

    button.addEventListener("click", () => {
        selectElement(element);
    });

    return button;
}


function adjustColor(hex, amount) {

    let color = hex.replace("#", "");

    if (color.length !== 6) return hex;

    let number = parseInt(color, 16);

    let red = Math.max(0, Math.min(255, (number >> 16) + amount));
    let green = Math.max(0, Math.min(255, ((number >> 8) & 255) + amount));
    let blue = Math.max(0, Math.min(255, (number & 255) + amount));

    return "#" +
        (red << 16 | green << 8 | blue)
        .toString(16)
        .padStart(6, "0");
}


/* =====================================================
   GROUP LABELS
===================================================== */

for (let group = 1; group <= 18; group++) {

    const label = document.createElement("div");

    label.className = "group-label";
    label.textContent = group;

    groupLabels.appendChild(label);
}


/* =====================================================
   MAIN TABLE
===================================================== */

function renderMainTable() {

    mainTable.innerHTML = "";

    for (let period = 1; period <= 7; period++) {

        for (let group = 1; group <= 18; group++) {

            /*
             * Lanthanide placeholder:
             * Period 6, Group 3.
             */

            if (period === 6 && group === 3) {

                const placeholder = document.createElement("div");

                placeholder.className = "series-placeholder";

                placeholder.innerHTML = `
                    <span class="series-range">57–71</span>
                    <span class="series-arrow">↓</span>
                    <span class="series-name">LANTHANIDES</span>
                `;

                placeholder.addEventListener("click", () => {
                    lanthanidesContainer.scrollIntoView({
                        behavior: "smooth",
                        block: "center"
                    });
                });

                mainTable.appendChild(placeholder);
                continue;
            }


            /*
             * Actinide placeholder:
             * Period 7, Group 3.
             */

            if (period === 7 && group === 3) {

                const placeholder = document.createElement("div");

                placeholder.className = "series-placeholder";

                placeholder.innerHTML = `
                    <span class="series-range">89–103</span>
                    <span class="series-arrow">↓</span>
                    <span class="series-name">ACTINIDES</span>
                `;

                placeholder.addEventListener("click", () => {
                    actinidesContainer.scrollIntoView({
                        behavior: "smooth",
                        block: "center"
                    });
                });

                mainTable.appendChild(placeholder);
                continue;
            }


            const element = elements.find(item =>
                item.period === period &&
                item.group === group &&
                item.number !== 57 &&
                item.number !== 89
            );

            if (element) {
                mainTable.appendChild(createElementTile(element));
            } else {
                const empty = document.createElement("div");
                mainTable.appendChild(empty);
            }

        }

    }

}


/* =====================================================
   LANTHANIDES AND ACTINIDES
===================================================== */

function renderFBlock() {

    lanthanidesContainer.innerHTML = "";
    actinidesContainer.innerHTML = "";

    for (let number = 57; number <= 71; number++) {

        const element = getElement(number);

        if (element) {
            lanthanidesContainer.appendChild(
                createElementTile(element, "f-element")
            );
        } else {
            lanthanidesContainer.appendChild(document.createElement("div"));
        }

    }

    for (let number = 89; number <= 103; number++) {

        const element = getElement(number);

        if (element) {
            actinidesContainer.appendChild(
                createElementTile(element, "f-element")
            );
        } else {
            actinidesContainer.appendChild(document.createElement("div"));
        }

    }

}


/* =====================================================
   ELEMENT SELECTION
===================================================== */

function selectElement(element) {

    selectedElement = element;

    document.querySelectorAll(".element").forEach(tile => {
        tile.classList.remove("selected");
    });

    document.querySelectorAll(
        '.element[data-number="' + element.number + '"]'
    ).forEach(tile => {
        tile.classList.add("selected");
    });

    document.getElementById("detailsEmpty").style.display = "none";

    const details = document.getElementById("detailsContent");

    details.style.display = "block";

    document.getElementById("detailsSymbol").style.background =
        "linear-gradient(145deg, " + element.color + ", " +
        adjustColor(element.color, -35) + ")";

    document.getElementById("detailsSymbolText").textContent =
        element.symbol;

    document.getElementById("detailsNumber").textContent =
        "Atomic number " + element.number;

    document.getElementById("detailsName").textContent =
        element.name;

    document.getElementById("detailsCategory").textContent =
        element.category;

    document.getElementById("detailAtomicNumber").textContent =
        element.number;

    document.getElementById("detailMass").textContent =
        element.mass || "Unknown";

    document.getElementById("detailPeriod").textContent =
        element.period || "Unknown";

    document.getElementById("detailGroup").textContent =
        element.group || (
            getBlock(element) === "f" ? "F-block" : "Unknown"
        );

    document.getElementById("detailBlock").textContent =
        getBlock(element).toUpperCase() + "-block";

    document.getElementById("detailCategory").textContent =
        element.category;

}


/* =====================================================
   FILTER OPTIONS
===================================================== */

function populateCategoryFilter() {

    const categories = [...new Set(
        elements.map(element => element.category)
    )].sort();

    categories.forEach(category => {

        const option = document.createElement("option");

        option.value = category;
        option.textContent = category;

        categoryFilter.appendChild(option);

    });

}


/* =====================================================
   FILTERING
===================================================== */

function applyFilters() {

    const search = searchInput.value.toLowerCase().trim();
    const category = categoryFilter.value;
    const block = blockFilter.value;
    const state = stateFilter.value;

    document.querySelectorAll(".element").forEach(tile => {

        const number = tile.dataset.number;
        const element = getElement(Number(number));

        if (!element) return;

        const matchesSearch =
            !search ||
            element.name.toLowerCase().includes(search) ||
            element.symbol.toLowerCase().includes(search) ||
            String(element.number).includes(search);

        const matchesCategory =
            category === "all" ||
            element.category === category;

        const matchesBlock =
            block === "all" ||
            getBlock(element) === block;

        const matchesState =
            state === "all" ||
            getState(element) === state;

        const matches =
            matchesSearch &&
            matchesCategory &&
            matchesBlock &&
            matchesState;

        tile.classList.toggle("dimmed", !matches);

    });

}


searchInput.addEventListener("input", applyFilters);
categoryFilter.addEventListener("change", applyFilters);
blockFilter.addEventListener("change", applyFilters);
stateFilter.addEventListener("change", applyFilters);


/* =====================================================
   CATEGORY LEGEND
===================================================== */

function renderLegend() {

    const legend = document.getElementById("legendItems");

    const categories = [...new Set(
        elements.map(element => element.category)
    )].sort();

    legend.innerHTML = "";

    categories.forEach(category => {

        const item = document.createElement("div");

        item.className = "legend-item";

        const color = categoryColors[category] ||
            elements.find(element => element.category === category)?.color ||
            "#64748b";

        item.innerHTML = `
            <span class="legend-color"
                  style="background:${color}"></span>
            <span>${escapeHTML(category)}</span>
        `;

        legend.appendChild(item);

    });

}


/* =====================================================
   INITIALIZE
===================================================== */

populateCategoryFilter();
renderMainTable();
renderFBlock();
renderLegend();

</script>

</body>
</html>
"""


# =========================================================
# INJECT DATA
# =========================================================

HTML = HTML.replace(
    "__ELEMENT_DATA__",
    ELEMENT_JSON
)

HTML = HTML.replace(
    "__CATEGORY_COLORS__",
    json.dumps(dict(CATEGORY_COLORS), ensure_ascii=False)
)


# =========================================================
# DISPLAY
# =========================================================

components.html(
    HTML,
    height=1450,
    scrolling=False
)
