
"""
THE ENGINEER'S HUB
Interactive Periodic Table

Frontend: HTML + CSS + JavaScript
Backend: Python + Streamlit
"""

import json
import streamlit as st
import streamlit.components.v1 as components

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
# DATA TRANSFER: PYTHON -> JAVASCRIPT
# =========================================================

elements_json = json.dumps(
    ELEMENTS,
    ensure_ascii=False
)

colors_json = json.dumps(
    CATEGORY_COLORS,
    ensure_ascii=False
)


# =========================================================
# HTML APPLICATION
# =========================================================

html = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>

* {
    box-sizing: border-box;
}

:root {
    --background: #0b1420;
    --surface: #111e2d;
    --surface-light: #18283a;
    --border: #27394d;
    --muted: #8fa3b8;
    --text: #edf4fb;
    --accent: #54b7db;
}

body {
    margin: 0;
    padding: 0;
    background: transparent;
    color: var(--text);
    font-family: Inter, -apple-system, BlinkMacSystemFont,
                 "Segoe UI", sans-serif;
}

/* =========================================
   APPLICATION
========================================= */

.app {
    width: 100%;
    padding: 10px 4px 25px;
}

.header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 15px;
    flex-wrap: wrap;
    margin-bottom: 20px;
}

.header-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.header-icon {
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, #163e58, #1b647b);
    border: 1px solid #34718a;
    border-radius: 14px;
    font-size: 25px;
}

.header h1 {
    margin: 0;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: -0.8px;
}

.header p {
    margin: 4px 0 0;
    color: var(--muted);
    font-size: 12px;
}

.element-count {
    padding: 9px 13px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 10px;
    font-size: 12px;
    color: #a8c2d6;
}

/* =========================================
   CONTROL PANEL
========================================= */

.controls {
    display: grid;
    grid-template-columns: minmax(180px, 2fr) repeat(3, minmax(125px, 1fr));
    gap: 10px;
    padding: 14px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 13px;
    margin-bottom: 14px;
}

.control label {
    display: block;
    color: #91a6bb;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.control input,
.control select {
    width: 100%;
    height: 39px;
    padding: 0 11px;
    color: #edf4fb;
    background: #0b1725;
    border: 1px solid #2c4055;
    border-radius: 8px;
    outline: none;
    font-size: 12px;
}

.control input:focus,
.control select:focus {
    border-color: #4bafd1;
    box-shadow: 0 0 0 2px rgba(75,175,209,.12);
}

.control input::placeholder {
    color: #61768c;
}

.control select option {
    background: #111e2d;
}

.clear-button {
    height: 39px;
    width: 100%;
    background: #1c3044;
    border: 1px solid #354b60;
    color: #c5d6e5;
    border-radius: 8px;
    cursor: pointer;
    font-size: 12px;
    transition: .2s;
}

.clear-button:hover {
    background: #28445d;
    border-color: #55b9dc;
}

/* =========================================
   FILTER CHIPS
========================================= */

.filter-bar {
    display: flex;
    gap: 7px;
    flex-wrap: wrap;
    align-items: center;
    margin-bottom: 16px;
}

.filter-label {
    font-size: 10px;
    font-weight: 750;
    color: #8096ab;
    letter-spacing: 1px;
    margin-right: 5px;
}

.chip {
    background: #142337;
    color: #a8bed1;
    border: 1px solid #2a4056;
    padding: 6px 11px;
    border-radius: 7px;
    font-size: 11px;
    cursor: pointer;
    transition: .18s;
}

.chip:hover {
    border-color: #4caacb;
    color: white;
}

.chip.active {
    background: #19435a;
    border-color: #4ba9cc;
    color: #dff7ff;
}

/* =========================================
   TABLE WRAPPER
========================================= */

.table-card {
    background: linear-gradient(145deg, #101e2e, #0c1725);
    border: 1px solid #263a4e;
    border-radius: 14px;
    padding: 13px;
    margin-bottom: 16px;
}

.table-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    margin-bottom: 12px;
}

.table-heading h2 {
    margin: 0;
    font-size: 14px;
    font-weight: 750;
}

.table-heading span {
    font-size: 10px;
    color: #8297ac;
}

.table-scroll {
    width: 100%;
    overflow-x: auto;
    padding-bottom: 8px;
    scrollbar-width: thin;
    scrollbar-color: #3c5369 #101d2c;
}

.periodic-grid {
    min-width: 1000px;
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
}

.group-number {
    color: #7890a8;
    font-size: 10px;
    font-weight: 700;
    text-align: center;
    padding: 5px 0 8px;
}

.period-number {
    color: #7890a8;
    font-size: 10px;
    font-weight: 700;
    text-align: center;
    display: flex;
    align-items: center;
    justify-content: center;
}

.empty-cell {
    min-height: 76px;
}

/* =========================================
   ELEMENT TILES
========================================= */

.element {
    position: relative;
    width: 100%;
    min-width: 0;
    height: 76px;
    padding: 5px 3px;
    border: 1px solid rgba(255,255,255,.22);
    border-radius: 7px;
    color: #fff;
    background: var(--element-color);
    cursor: pointer;
    text-align: center;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    transition: transform .16s ease,
                filter .16s ease,
                opacity .16s ease,
                box-shadow .16s ease;
}

.element:hover {
    transform: translateY(-3px) scale(1.035);
    filter: brightness(1.16);
    z-index: 3;
    box-shadow: 0 6px 18px rgba(0,0,0,.3);
}

.element.selected {
    outline: 2px solid #fff;
    outline-offset: 1px;
    box-shadow: 0 0 0 4px rgba(78,183,220,.35);
    z-index: 2;
}

.element.dimmed {
    opacity: .17;
    filter: grayscale(.6);
}

.element-number {
    position: absolute;
    top: 4px;
    left: 5px;
    font-size: 9px;
    font-weight: 600;
    opacity: .9;
}

.element-symbol {
    font-size: clamp(15px, 1.55vw, 21px);
    font-weight: 850;
    line-height: 1.15;
    letter-spacing: -.5px;
}

.element-mass {
    margin-top: 4px;
    font-size: 8px;
    font-weight: 500;
    opacity: .9;
    white-space: nowrap;
}

.element-name {
    display: none;
}

/* =========================================
   F BLOCK
========================================= */

.f-block {
    margin-top: 16px;
    padding-top: 13px;
    border-top: 1px solid #263a4e;
}

.f-block-title {
    font-size: 10px;
    font-weight: 800;
    color: #a6b9cb;
    letter-spacing: 1.2px;
    margin-bottom: 9px;
}

.f-grid {
    display: grid;
    grid-template-columns: repeat(14, minmax(0, 1fr));
    gap: 5px;
}

.f-block .element {
    height: 72px;
}

/* =========================================
   LEGEND
========================================= */

.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 9px 15px;
    margin-top: 13px;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    color: #9eb0c2;
    font-size: 10px;
}

.legend-dot {
    height: 10px;
    width: 10px;
    border-radius: 3px;
}

/* =========================================
   ELEMENT INFORMATION
========================================= */

.details-layout {
    display: grid;
    grid-template-columns: 230px minmax(0, 1fr);
    gap: 14px;
    margin-top: 16px;
}

.element-preview {
    position: relative;
    overflow: hidden;
    min-height: 255px;
    padding: 20px;
    border-radius: 13px;
    border: 1px solid var(--border);
    background: linear-gradient(145deg, #192b3d, #101d2c);
}

.preview-top {
    display: flex;
    justify-content: space-between;
    color: #9aafc3;
    font-size: 10px;
}

.preview-symbol {
    font-size: 76px;
    font-weight: 900;
    letter-spacing: -4px;
    line-height: 1;
    margin-top: 25px;
    text-shadow: 0 8px 25px rgba(0,0,0,.2);
}

.preview-name {
    margin-top: 7px;
    font-size: 21px;
    font-weight: 800;
    color: white;
}

.preview-category {
    display: inline-flex;
    margin-top: 12px;
    padding: 6px 9px;
    border-radius: 6px;
    font-size: 10px;
    font-weight: 650;
    color: white;
}

.preview-mass {
    position: absolute;
    bottom: 18px;
    left: 20px;
    color: #a8bbcd;
    font-size: 11px;
}

.properties-card {
    min-width: 0;
    padding: 17px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 13px;
}

.properties-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 14px;
}

.properties-heading h3 {
    margin: 0;
    font-size: 14px;
}

.properties-heading span {
    font-size: 10px;
    color: #8198ae;
}

.properties-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0,1fr));
    gap: 8px;
}

.property {
    padding: 11px;
    background: #0c1927;
    border: 1px solid #25394d;
    border-radius: 8px;
    min-height: 66px;
}

.property-label {
    color: #8298ad;
    font-size: 10px;
    margin-bottom: 7px;
}

.property-value {
    color: #edf5fb;
    font-size: 15px;
    font-weight: 750;
    overflow-wrap: anywhere;
}

.rsc-link {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    margin-top: 13px;
    padding: 9px 13px;
    border-radius: 8px;
    border: 1px solid #31647d;
    background: #15394e;
    color: #c6efff;
    font-size: 11px;
    text-decoration: none;
    transition: .2s;
}

.rsc-link:hover {
    background: #1c526d;
    color: white;
}

/* =========================================
   EMPTY SEARCH
========================================= */

.no-results {
    padding: 25px;
    text-align: center;
    color: #94a9bc;
    font-size: 12px;
}

/* =========================================
   FOOTER
========================================= */

.footer {
    text-align: center;
    color: #637b91;
    font-size: 10px;
    padding: 20px 0 5px;
    letter-spacing: .5px;
}

/* =========================================
   RESPONSIVE
========================================= */

@media (max-width: 760px) {

    .controls {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .details-layout {
        grid-template-columns: 1fr;
    }

    .element-preview {
        min-height: 220px;
    }

    .properties-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .header h1 {
        font-size: 21px;
    }
}

</style>

</head>

<body>

<div class="app">

    <!-- HEADER -->

    <div class="header">

        <div class="header-left">

            <div class="header-icon">⚛</div>

            <div>
                <h1>Periodic Table</h1>
                <p>Explore the building blocks of matter.</p>
            </div>

        </div>

        <div class="element-count" id="count">
            118 ELEMENTS
        </div>

    </div>


    <!-- SEARCH AND FILTER CONTROLS -->

    <div class="controls">

        <div class="control">

            <label>Search Elements</label>

            <input
                id="search"
                type="text"
                placeholder="Name, symbol or atomic number..."
                autocomplete="off"
            >

        </div>

        <div class="control">

            <label>Classification</label>

            <select id="classification">
                <option value="All">All classifications</option>
            </select>

        </div>

        <div class="control">

            <label>Block</label>

            <select id="block">
                <option value="All">All blocks</option>
                <option value="s">s-block</option>
                <option value="p">p-block</option>
                <option value="d">d-block</option>
                <option value="f">f-block</option>
            </select>

        </div>

        <div class="control">

            <label>Physical State</label>

            <select id="state">
                <option value="All">All states</option>
                <option value="Solid">Solid</option>
                <option value="Liquid">Liquid</option>
                <option value="Gas">Gas</option>
                <option value="Unknown">Unknown</option>
            </select>

        </div>

    </div>


    <!-- QUICK FILTERS -->

    <div class="filter-bar">

        <span class="filter-label">QUICK FILTERS</span>

        <button class="chip active" data-filter="All">
            All elements
        </button>

        <button class="chip" data-filter="Metal">
            Metals
        </button>

        <button class="chip" data-filter="Non-metal">
            Non-metals
        </button>

        <button class="chip" data-filter="Metalloid">
            Metalloids
        </button>

        <button class="chip" data-filter="Lanthanide">
            Lanthanides
        </button>

        <button class="chip" data-filter="Actinide">
            Actinides
        </button>

        <button class="clear-button" id="clear"
                style="width:auto;padding:0 12px;height:30px;">
            ↺ Clear filters
        </button>

    </div>


    <!-- PERIODIC TABLE -->

    <div class="table-card">

        <div class="table-heading">

            <h2>118 Chemical Elements</h2>

            <span>SELECT AN ELEMENT TO EXPLORE</span>

        </div>

        <div class="table-scroll">

            <div id="group-labels"
                 class="periodic-grid"></div>

            <div id="main-table"
                 class="periodic-grid"></div>

            <div class="f-block">

                <div class="f-block-title">
                    LANTHANIDES
                </div>

                <div id="lanthanides"
                     class="f-grid"></div>

                <div class="f-block-title"
                     style="margin-top:15px;">
                    ACTINIDES
                </div>

                <div id="actinides"
                     class="f-grid"></div>

            </div>

        </div>

        <div class="legend" id="legend"></div>

    </div>


    <!-- ELEMENT DETAILS -->

    <div class="table-heading">

        <h2>Element Explorer</h2>

        <span id="selected-caption">IRON · Fe</span>

    </div>

    <div class="details-layout">

        <div class="element-preview" id="preview">

            <div class="preview-top">
                <span id="preview-number">ATOMIC NUMBER 26</span>
                <span id="preview-block">d-BLOCK</span>
            </div>

            <div class="preview-symbol" id="preview-symbol">
                Fe
            </div>

            <div class="preview-name" id="preview-name">
                Iron
            </div>

            <div class="preview-category" id="preview-category">
                Transition metal
            </div>

            <div class="preview-mass" id="preview-mass">
                Relative atomic mass · 55.845
            </div>

        </div>


        <div class="properties-card">

            <div class="properties-heading">

                <h3>Atomic Information</h3>

                <span>ELEMENT PROPERTIES</span>

            </div>

            <div class="properties-grid" id="properties"></div>

            <a
                class="rsc-link"
                id="rsc-link"
                href="https://periodic-table.rsc.org/element/26"
                target="_blank"
                rel="noopener noreferrer"
            >
                Explore full element properties ↗
            </a>

        </div>

    </div>


    <div class="footer">
        THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS
        <br><br>
        118 ELEMENTS · INTERACTIVE CHEMISTRY REFERENCE
    </div>

</div>


<script>

"use strict";


// =====================================================
// DATABASE
// =====================================================

const ELEMENTS = __ELEMENT_DATA__;

const CATEGORY_COLORS = __CATEGORY_COLORS__;

const byNumber = new Map(
    ELEMENTS.map(element => [element.number, element])
);


// =====================================================
// APPLICATION STATE
// =====================================================

let selectedNumber = 26;

let filters = {
    search: "",
    classification: "All",
    block: "All",
    state: "All",
    quick: "All"
};


// =====================================================
// DOM REFERENCES
// =====================================================

const mainTable = document.getElementById("main-table");
const groupLabels = document.getElementById("group-labels");

const lanthanides = document.getElementById("lanthanides");
const actinides = document.getElementById("actinides");

const searchInput = document.getElementById("search");

const classificationSelect =
    document.getElementById("classification");

const blockSelect = document.getElementById("block");

const stateSelect = document.getElementById("state");


// =====================================================
// CREATE CLASSIFICATION OPTIONS
// =====================================================

Object.keys(CATEGORY_COLORS).forEach(category => {

    const option = document.createElement("option");

    option.value = category;
    option.textContent = category;

    classificationSelect.appendChild(option);

});


// =====================================================
// GROUP LABELS
// =====================================================

for (let group = 1; group <= 18; group++) {

    const label = document.createElement("div");

    label.className = "group-number";
    label.textContent = group;

    groupLabels.appendChild(label);

}


// =====================================================
// CREATE ELEMENT TILE
// =====================================================

function createElementTile(element) {

    const button = document.createElement("button");

    button.type = "button";
    button.className = "element";

    button.dataset.number = element.number;

    button.style.setProperty(
        "--element-color",
        element.color
    );

    button.setAttribute(
        "aria-label",
        `${element.name}, atomic number ${element.number}`
    );

    button.title =
        `${element.name} (${element.symbol}) · ${element.category}`;

    button.innerHTML = `
        <span class="element-number">
            ${element.number}
        </span>

        <span class="element-symbol">
            ${element.symbol}
        </span>

        <span class="element-mass">
            ${element.mass}
        </span>

        <span class="element-name">
            ${element.name}
        </span>
    `;

    button.addEventListener("click", () => {

        selectElement(element.number);

    });

    button.addEventListener("mouseenter", () => {

        if (!button.classList.contains("dimmed")) {
            showHoverInformation(element);
        }

    });

    return button;

}


// =====================================================
// MAIN TABLE LAYOUT
// =====================================================

// Every element uses its own correct row and column.
// Empty positions are preserved, not shifted.

const mainFragment = document.createDocumentFragment();

for (let row = 1; row <= 7; row++) {

    for (let column = 1; column <= 18; column++) {

        const number = ELEMENTS.find(element =>
            element.row === row &&
            element.column === column
        )?.number;

        if (number) {

            mainFragment.appendChild(
                createElementTile(byNumber.get(number))
            );

        } else {

            const empty = document.createElement("div");

            empty.className = "empty-cell";

            mainFragment.appendChild(empty);

        }

    }

}

mainTable.appendChild(mainFragment);


// =====================================================
// F-BLOCK LAYOUT
// =====================================================

for (let number = 58; number <= 71; number++) {

    lanthanides.appendChild(
        createElementTile(byNumber.get(number))
    );

}

for (let number = 90; number <= 103; number++) {

    actinides.appendChild(
        createElementTile(byNumber.get(number))
    );

}


// =====================================================
// CLASSIFICATION LEGEND
// =====================================================

const legend = document.getElementById("legend");

Object.entries(CATEGORY_COLORS).forEach(([name, color]) => {

    const item = document.createElement("div");

    item.className = "legend-item";

    item.innerHTML = `
        <span class="legend-dot"
              style="background:${color};">
        </span>
        <span>${name}</span>
    `;

    legend.appendChild(item);

});


// =====================================================
// ELEMENT SELECTION
// =====================================================

function selectElement(number) {

    const element = byNumber.get(number);

    if (!element) return;

    selectedNumber = number;

    document.querySelectorAll(".element").forEach(tile => {

        tile.classList.toggle(
            "selected",
            Number(tile.dataset.number) === number
        );

    });

    updateElementPanel(element);

}


// =====================================================
// UPDATE INFORMATION PANEL
// =====================================================

function updateElementPanel(element) {

    const color = element.color;

    document.getElementById("preview").style.borderTop =
        `4px solid ${color}`;

    document.getElementById("preview-symbol").textContent =
        element.symbol;

    document.getElementById("preview-symbol").style.color =
        color;

    document.getElementById("preview-name").textContent =
        element.name;

    document.getElementById("preview-number").textContent =
        `ATOMIC NUMBER ${element.number}`;

    document.getElementById("preview-block").textContent =
        `${element.block.toUpperCase()}-BLOCK`;

    document.getElementById("preview-mass").textContent =
        `Relative atomic mass · ${element.mass}`;

    const category = document.getElementById("preview-category");

    category.textContent = element.category;

    category.style.background = color;

    document.getElementById("selected-caption").textContent =
        `${element.name.toUpperCase()} · ${element.symbol}`;

    const properties = [

        ["Atomic Number", element.number],
        ["Symbol", element.symbol],
        ["Atomic Mass", element.mass],
        ["Group", element.group],
        ["Period", element.period],
        ["Block", element.block.toUpperCase()],
        ["Classification", element.category],
        ["Physical State", element.state],

    ];

    const propertyContainer =
        document.getElementById("properties");

    propertyContainer.innerHTML = "";

    properties.forEach(([label, value]) => {

        const card = document.createElement("div");

        card.className = "property";

        const labelElement = document.createElement("div");
        labelElement.className = "property-label";
        labelElement.textContent = label;

        const valueElement = document.createElement("div");
        valueElement.className = "property-value";
        valueElement.textContent = value;

        card.append(labelElement, valueElement);

        propertyContainer.appendChild(card);

    });

    document.getElementById("rsc-link").href =
        `https://periodic-table.rsc.org/element/${element.number}`;

}


// =====================================================
// HOVER INFORMATION
// =====================================================

function showHoverInformation(element) {

    const preview = document.getElementById("preview");

    preview.style.borderTop =
        `4px solid ${element.color}`;

    // Hover previews are temporary.
    // The selected element remains locked until clicked.

    if (selectedNumber === element.number) return;

}


// =====================================================
// FILTER ENGINE
// =====================================================

function matchesQuickFilter(element) {

    switch (filters.quick) {

        case "Metal":
            return [
                "Alkali metal",
                "Alkaline earth metal",
                "Transition metal",
                "Post-transition metal",
                "Lanthanide",
                "Actinide"
            ].includes(element.category);

        case "Non-metal":
            return [
                "Reactive nonmetal",
                "Halogen",
                "Noble gas"
            ].includes(element.category);

        case "Metalloid":
            return element.category === "Metalloid";

        case "Lanthanide":
            return element.category === "Lanthanide";

        case "Actinide":
            return element.category === "Actinide";

        default:
            return true;

    }

}


function matchesFilters(element) {

    const search = filters.search.toLowerCase();

    const matchesSearch =
        !search ||
        element.name.toLowerCase().includes(search) ||
        element.symbol.toLowerCase().includes(search) ||
        String(element.number) === search;

    const matchesClassification =
        filters.classification === "All" ||
        element.category === filters.classification;

    const matchesBlock =
        filters.block === "All" ||
        element.block === filters.block;

    const matchesState =
        filters.state === "All" ||
        element.state === filters.state;

    return (
        matchesSearch &&
        matchesClassification &&
        matchesBlock &&
        matchesState &&
        matchesQuickFilter(element)
    );

}


// =====================================================
// APPLY FILTERS
// =====================================================

function applyFilters() {

    let visibleCount = 0;

    document.querySelectorAll(".element").forEach(tile => {

        const number = Number(tile.dataset.number);

        const element = byNumber.get(number);

        const matches = matchesFilters(element);

        tile.classList.toggle("dimmed", !matches);

        if (matches) visibleCount++;

    });

    document.getElementById("count").textContent =
        `${visibleCount} / 118 ELEMENTS`;

    const selectedElement = byNumber.get(selectedNumber);

    if (selectedElement && matchesFilters(selectedElement)) {
        document.getElementById("selected-caption").style.opacity = "1";
    } else {
        document.getElementById("selected-caption").style.opacity = ".45";
    }

}


// =====================================================
// CONTROL EVENTS
// =====================================================

searchInput.addEventListener("input", event => {

    filters.search = event.target.value.trim();

    applyFilters();

});


classificationSelect.addEventListener("change", event => {

    filters.classification = event.target.value;

    filters.quick = "All";

    updateQuickButtons();

    applyFilters();

});


blockSelect.addEventListener("change", event => {

    filters.block = event.target.value;

    applyFilters();

});


stateSelect.addEventListener("change", event => {

    filters.state = event.target.value;

    applyFilters();

});


// =====================================================
// QUICK FILTERS
// =====================================================

function updateQuickButtons() {

    document.querySelectorAll("[data-filter]").forEach(button => {

        button.classList.toggle(
            "active",
            button.dataset.filter === filters.quick
        );

    });

}


document.querySelectorAll("[data-filter]").forEach(button => {

    button.addEventListener("click", () => {

        filters.quick = button.dataset.filter;

        filters.classification = "All";

        classificationSelect.value = "All";

        updateQuickButtons();

        applyFilters();

    });

});


// =====================================================
// RESET
// =====================================================

document.getElementById("clear").addEventListener("click", () => {

    filters = {
        search: "",
        classification: "All",
        block: "All",
        state: "All",
        quick: "All"
    };

    searchInput.value = "";

    classificationSelect.value = "All";
    blockSelect.value = "All";
    stateSelect.value = "All";

    updateQuickButtons();

    applyFilters();

    selectElement(26);

});


// =====================================================
// INITIALIZE
// =====================================================

applyFilters();

selectElement(26);

</script>

</body>
</html>
"""


# =========================================================
# INJECT PYTHON DATA
# =========================================================

html = html.replace(
    "__ELEMENT_DATA__",
    elements_json
)

html = html.replace(
    "__CATEGORY_COLORS__",
    colors_json
)


# =========================================================
# RENDER INTERACTIVE APPLICATION
# =========================================================

components.html(
    html,
    height=1080,
    scrolling=True
)
