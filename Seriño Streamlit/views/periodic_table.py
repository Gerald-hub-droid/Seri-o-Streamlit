
import json

import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS, GROUP_FAMILIES


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "periodic_table",
    "Periodic Table",
    "Explore all 118 chemical elements and their properties.",
    "⚛️",
    header=False,
)


# =========================================================
# ELEMENT DATA
# =========================================================

DATA_JSON = json.dumps(ELEMENTS, ensure_ascii=False).replace("</", "<\\/")
COLORS_JSON = json.dumps(CATEGORY_COLORS)
GROUPS_JSON = json.dumps(GROUP_FAMILIES)


# =========================================================
# HTML APPLICATION
# =========================================================

HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>

:root {
    color-scheme: dark;

    --background: #0b1220;
    --panel: #111d2e;
    --border: #27384d;
    --muted: #9aabc0;
    --text: #eef4fb;
    --accent: #63b3ed;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: transparent;
    color: var(--text);
    font-family: Inter, Arial, sans-serif;
}

.shell {
    width: 100%;
    padding: 5px 2px 20px;
}

/* =====================================================
   HEADER
===================================================== */

.topline {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 15px;
}

.kicker {
    font-size: 10px;
    letter-spacing: 2px;
    color: #86a9c9;
    font-weight: 800;
}

.headline {
    font-size: 23px;
    font-weight: 850;
    margin-top: 4px;
}

.subtitle {
    font-size: 12px;
    color: var(--muted);
    margin-top: 4px;
}

.pills {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
}

.pill {
    border: 1px solid #30445c;
    border-radius: 99px;
    padding: 6px 10px;
    color: #b8c9dc;
    font-size: 10px;
}

/* =====================================================
   DROPDOWN FILTERS
===================================================== */

.controls {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 8px;
    margin-bottom: 14px;
}

.filter {
    background: #101b2b;
    border: 1px solid var(--border);
    border-radius: 10px;
    min-width: 0;
}

.filter summary {
    list-style: none;
    cursor: pointer;
    padding: 12px;
    font-size: 12px;
    font-weight: 750;
    color: #dce9f6;

    display: flex;
    align-items: center;
    justify-content: space-between;
}

.filter summary::-webkit-details-marker {
    display: none;
}

.filter summary::after {
    content: "+";
    color: #7fa6cb;
    font-size: 17px;
}

.filter[open] summary::after {
    content: "−";
}

.filterbody {
    padding: 0 12px 12px;
    border-top: 1px solid #26384d;
}

.field {
    margin-top: 11px;
}

.field label {
    display: block;
    font-size: 10px;
    color: #9eb2c8;
    margin-bottom: 6px;
}

select,
input[type="search"] {
    width: 100%;
    background: #0b1523;
    border: 1px solid #34465d;
    color: #e8f1fa;
    border-radius: 7px;
    padding: 9px;
    font-size: 11px;
    outline: none;
}

select:focus,
input:focus {
    border-color: #63b3ed;
}

select[multiple] {
    height: 145px;
}

input[type="range"] {
    width: 100%;
    accent-color: #64b5e8;
}

.range-line {
    display: flex;
    justify-content: space-between;
    font-size: 10px;
    color: #aabbd0;
    margin-top: 4px;
}

.checkgrid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 7px;
    margin-top: 9px;
}

.check {
    font-size: 10px;
    color: #c1d0df;
    display: flex;
    align-items: center;
    gap: 6px;
}

.check input {
    accent-color: #68b7e8;
}

.actions {
    display: flex;
    gap: 8px;
    margin-top: 11px;
}

.smallbtn {
    background: #1b3048;
    color: #dbeafa;
    border: 1px solid #3b5875;
    border-radius: 7px;
    padding: 8px 11px;
    font-size: 10px;
    cursor: pointer;
}

.smallbtn:hover {
    background: #294866;
}

/* =====================================================
   PERIODIC TABLE
===================================================== */

.tablewrap {
    overflow-x: auto;
    padding: 12px 7px 15px;
    border: 1px solid #26394e;
    border-radius: 12px;
    background: linear-gradient(145deg, #101b2a, #0b1421);
}

.tablegrid {
    display: grid;
    grid-template-columns: 32px repeat(18, minmax(45px, 1fr));
    gap: 5px;
    min-width: 900px;
}

.groupnum,
.periodnum {
    font-size: 9px;
    color: #829ab3;
    display: flex;
    align-items: center;
    justify-content: center;
}

.groupnum {
    padding: 3px 0 6px;
}

.element {
    position: relative;
    min-height: 76px;

    border-radius: 7px;
    border: 1px solid var(--c);

    background: color-mix(in srgb, var(--c) 18%, #101b2b);
    color: #f3f7fb;

    padding: 5px 4px;
    text-align: left;
    cursor: pointer;

    transition: 0.14s;
    overflow: hidden;
}

.element:hover {
    transform: translateY(-2px);
    background: color-mix(in srgb, var(--c) 35%, #101b2b);
    border-color: #ffffff;
    z-index: 2;
}

.element.selected {
    outline: 2px solid #ffffff;
    box-shadow: 0 0 0 3px var(--c), 0 0 16px #ffffff25;
}

.element.dim {
    opacity: 0.17;
    filter: grayscale(0.6);
}

.num {
    font-size: 9px;
    color: #d4deea;
}

.sym {
    font-size: 22px;
    font-weight: 850;
    line-height: 1.15;
    margin: 2px 0;
}

.ename {
    font-size: 9px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}

.mass {
    font-size: 8px;
    color: #b8c7d8;
    margin-top: 3px;
}

.placeholder {
    min-height: 76px;
    border: 1px dashed #40536a;
    border-radius: 7px;

    color: #a9bed4;
    background: #142235;

    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;

    text-align: center;
    font-size: 9px;
    padding: 3px;
}

.placeholder b {
    font-size: 12px;
    color: #dce9f6;
}

/* =====================================================
   LANTHANIDES AND ACTINIDES
===================================================== */

.series {
    margin-top: 13px;
}

.series-title {
    font-size: 11px;
    color: #a9bed4;
    font-weight: 800;
    margin: 0 0 7px 2px;
    letter-spacing: 0.5px;
}

.seriesgrid {
    display: grid;
    grid-template-columns: repeat(15, minmax(45px, 1fr));
    gap: 5px;
    min-width: 750px;
}

.table-note {
    font-size: 10px;
    color: #8297ae;
    margin: 10px 3px 0;
}

/* =====================================================
   LEGEND
===================================================== */

.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 9px 13px;
    margin: 12px 2px 0;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 5px;
    font-size: 9px;
    color: #aebfd1;
}

.swatch {
    width: 10px;
    height: 10px;
    border-radius: 3px;
}

/* =====================================================
   SELECTED ELEMENT PANEL
===================================================== */

.detail {
    margin-top: 17px;
    border: 1px solid #30465e;
    border-radius: 13px;
    overflow: hidden;
    background: #101b2b;
}

.detailhead {
    display: flex;
    gap: 15px;
    align-items: center;

    padding: 17px;

    background: linear-gradient(110deg, #172a40, #101b2b);
    border-bottom: 1px solid #2b4057;
}

.big-symbol {
    width: 100px;
    min-width: 100px;
    height: 100px;

    border-radius: 12px;
    border: 1px solid var(--c);
    background: color-mix(in srgb, var(--c) 22%, #0b1421);

    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.big-symbol strong {
    font-size: 43px;
    line-height: 1.05;
}

.big-symbol span {
    font-size: 10px;
    color: #c6d5e5;
}

.detail-title {
    font-size: 24px;
    font-weight: 850;
}

.detail-meta {
    font-size: 11px;
    color: #a9bbcf;
    margin-top: 5px;
}

.tags {
    display: flex;
    gap: 5px;
    flex-wrap: wrap;
    margin-top: 9px;
}

.tag {
    font-size: 9px;
    border: 1px solid #40556e;
    color: #c8d7e6;
    padding: 4px 7px;
    border-radius: 99px;
}

.detailbody {
    padding: 15px;
}

.sectiontitle {
    font-size: 12px;
    font-weight: 850;
    color: #dbe9f7;
    margin: 14px 0 8px;
}

.sectiontitle:first-child {
    margin-top: 0;
}

.cards {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 8px;
}

.info {
    background: #0b1523;
    border: 1px solid #263b52;
    border-radius: 8px;
    padding: 10px;
    min-width: 0;
}

.info .label {
    font-size: 9px;
    color: #91a8c0;
}

.info .value {
    font-size: 12px;
    color: #edf5fc;
    font-weight: 750;
    margin-top: 5px;
    overflow-wrap: anywhere;
}

.textcard {
    background: #0b1523;
    border: 1px solid #263b52;
    border-radius: 8px;
    padding: 11px;

    font-size: 11px;
    line-height: 1.55;
    color: #c7d5e4;
}

.muted {
    color: #8398af;
    font-size: 10px;
}

.empty {
    padding: 24px;
    text-align: center;
    color: #9db0c4;

    border: 1px dashed #354a62;
    border-radius: 10px;
    margin-top: 14px;
}

/* =====================================================
   RESPONSIVE
===================================================== */

@media (max-width: 850px) {
    .controls {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .cards {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }

    .topline {
        align-items: flex-start;
        flex-direction: column;
    }
}

@media (max-width: 520px) {
    .controls {
        grid-template-columns: 1fr;
    }

    .detailhead {
        align-items: flex-start;
    }

    .big-symbol {
        width: 78px;
        min-width: 78px;
        height: 88px;
    }

    .big-symbol strong {
        font-size: 34px;
    }

    .detail-title {
        font-size: 20px;
    }

    .cards {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

</style>
</head>

<body>

<div class="shell">

    <!-- HEADER -->

    <div class="topline">

        <div>
            <div class="kicker">
                THE ENGINEER'S HUB · CHEMISTRY REFERENCE
            </div>

            <div class="headline">
                Periodic Table of Elements
            </div>

            <div class="subtitle">
                Explore the elements, compare classifications, and inspect scientific data.
            </div>
        </div>

        <div class="pills">
            <span class="pill">118 elements</span>
            <span class="pill">18 groups</span>
            <span class="pill">7 periods</span>
        </div>

    </div>


    <!-- COLLAPSIBLE FILTERS -->

    <div class="controls">

        <!-- SEARCH AND TEMPERATURE -->

        <details class="filter">

            <summary>Search & Temperature</summary>

            <div class="filterbody">

                <div class="field">
                    <label>Find an element</label>
                    <input
                        id="search"
                        type="search"
                        placeholder="Name, symbol or atomic number"
                    >
                </div>

                <div class="field">

                    <label>Temperature</label>

                    <input
                        id="temp"
                        type="range"
                        min="0"
                        max="6000"
                        step="1"
                        value="298"
                    >

                    <div class="range-line">
                        <span>0 K</span>
                        <b id="tempout">298 K · 25 °C</b>
                        <span>6000 K</span>
                    </div>

                </div>

                <div class="muted">
                    Phase changes update where melting and boiling data
                    are available. Other elements retain standard-state
                    information or show an uncertainty note.
                </div>

            </div>

        </details>


        <!-- CLASSIFICATIONS -->

        <details class="filter">

            <summary>Classifications</summary>

            <div class="filterbody">

                <div class="field">

                    <label>Primary chemical classification</label>

                    <select id="primary">
                        <option value="">All classifications</option>
                        <option value="Metal">Metal</option>
                        <option value="Nonmetal">Nonmetal</option>
                        <option value="Metalloid">Metalloid</option>
                        <option value="Unknown">Unknown</option>
                    </select>

                </div>

                <div class="field">

                    <label>
                        Element families and additional classifications
                    </label>

                    <select id="families" multiple></select>

                </div>

                <div class="muted">
                    Multiple selected classifications use OR matching:
                    an element is highlighted when it matches at least one.
                </div>

            </div>

        </details>


        <!-- GROUPS, BLOCKS AND PERIODS -->

        <details class="filter">

            <summary>Groups, Blocks & Periods</summary>

            <div class="filterbody">

                <div class="field">
                    <label>Periodic group</label>
                    <select id="group">
                        <option value="">All groups</option>
                    </select>
                </div>

                <div class="field">
                    <label>Block</label>
                    <select id="block">
                        <option value="">All blocks</option>
                        <option value="s">S-block</option>
                        <option value="p">P-block</option>
                        <option value="d">D-block</option>
                        <option value="f">F-block</option>
                    </select>
                </div>

                <div class="field">
                    <label>Period</label>
                    <select id="period">
                        <option value="">All periods</option>
                    </select>
                </div>

            </div>

        </details>


        <!-- PHYSICAL STATE -->

        <details class="filter">

            <summary>Physical State</summary>

            <div class="filterbody">

                <div class="field">

                    <label>State at selected temperature</label>

                    <select id="state">
                        <option value="">All states</option>
                        <option>Solid</option>
                        <option>Liquid</option>
                        <option>Gas</option>
                        <option>Unknown</option>
                        <option>Not established for this temperature</option>
                    </select>

                </div>

                <div class="muted">
                    State information depends on available phase data.
                </div>

            </div>

        </details>


        <!-- DISPLAY AND RESET -->

        <details class="filter">

            <summary>Display & Reset</summary>

            <div class="filterbody">

                <div class="field">

                    <label>Element tile colors</label>

                    <select id="colorMode">
                        <option value="family">Element family colors</option>
                        <option value="block">Block colors</option>
                    </select>

                </div>

                <div class="actions">
                    <button class="smallbtn" id="clear">
                        Clear all filters
                    </button>

                    <button class="smallbtn" id="closeFilters">
                        Close dropdowns
                    </button>
                </div>

            </div>

        </details>


        <!-- CLASSIFICATION LEGEND -->

        <details class="filter">

            <summary>Classification Color Key</summary>

            <div class="filterbody">

                <div class="legend" id="legend"></div>

                <div class="muted">
                    Colors show the primary displayed element family.
                    Additional classifications can overlap.
                </div>

            </div>

        </details>

    </div>


    <!-- MAIN PERIODIC TABLE -->

    <div class="tablewrap">

        <div class="tablegrid" id="main"></div>


        <!-- LANTHANIDES -->

        <div class="series">

            <div class="series-title">
                LANTHANIDES · 57–71
            </div>

            <div class="seriesgrid" id="lanth"></div>

        </div>


        <!-- ACTINIDES -->

        <div class="series">

            <div class="series-title">
                ACTINIDES · 89–103
            </div>

            <div class="seriesgrid" id="act"></div>

        </div>


        <div class="table-note">
            The two placeholders in groups 3 of periods 6 and 7
            indicate the separate Lanthanide and Actinide rows.
        </div>

    </div>


    <!-- SELECTED ELEMENT DETAILS -->

    <div id="detail"></div>

</div>


<script>

const DATA = __DATA__;
const COLORS = __COLORS__;
const GROUPS = __GROUPS__;

const byNum = new Map(DATA.map(e => [e.number, e]));

const families = document.getElementById("families");
const groupSelect = document.getElementById("group");
const periodSelect = document.getElementById("period");

let selected = null;


/* =====================================================
   POPULATE FILTER DROPDOWNS
===================================================== */

const allTags = [
    ...new Set(
        DATA.flatMap(e => e.classifications || [])
    )
].sort((a, b) => a.localeCompare(b));

allTags.forEach(tag => {

    const option = document.createElement("option");

    option.value = tag;
    option.textContent = tag;

    families.appendChild(option);

});


for (let i = 1; i <= 18; i++) {

    const option = document.createElement("option");

    option.value = i;
    option.textContent = `Group ${i} · ${GROUPS[i] || ""}`;

    groupSelect.appendChild(option);

}


for (let i = 1; i <= 7; i++) {

    const option = document.createElement("option");

    option.value = i;
    option.textContent = `Period ${i}`;

    periodSelect.appendChild(option);

}


/* =====================================================
   CREATE ELEMENT TILE
===================================================== */

function makeTile(element) {

    const button = document.createElement("button");

    button.className = "element";
    button.dataset.n = element.number;

    button.style.setProperty("--c", element.color || "#64748b");

    button.innerHTML = `
        <div class="num">${element.number}</div>
        <div class="sym">${element.symbol}</div>
        <div class="ename">${element.name}</div>
        <div class="mass">${element.mass}</div>
    `;

    button.title =
        `${element.name} · ${element.symbol} · Atomic number ${element.number}`;

    button.addEventListener("click", () => {

        selected = element.number;

        render();
        renderDetail();

    });

    return button;

}


/* =====================================================
   BUILD MAIN TABLE
===================================================== */

const main = document.getElementById("main");


// First row: group numbers.
const emptyHeader = document.createElement("div");
main.appendChild(emptyHeader);

for (let g = 1; g <= 18; g++) {

    const header = document.createElement("div");

    header.className = "groupnum";
    header.textContent = g;

    main.appendChild(header);

}


// Seven periods.
for (let p = 1; p <= 7; p++) {

    const periodNumber = document.createElement("div");

    periodNumber.className = "periodnum";
    periodNumber.textContent = p;

    main.appendChild(periodNumber);


    for (let g = 1; g <= 18; g++) {

        let element = DATA.find(e =>
            e.period === p &&
            e.group === g &&
            !(e.number >= 58 && e.number <= 71) &&
            !(e.number >= 90 && e.number <= 103)
        );


        // Reserve the f-block insertion positions.
        if (p === 6 && g === 3) {
            element = null;
        }

        if (p === 7 && g === 3) {
            element = null;
        }


        if (element) {

            main.appendChild(makeTile(element));

        } else if (
            (p === 6 && g === 3) ||
            (p === 7 && g === 3)
        ) {

            const placeholder = document.createElement("div");

            placeholder.className = "placeholder";

            placeholder.innerHTML =
                p === 6
                ? "<b>57–71 ↓</b> LANTHANIDES"
                : "<b>89–103 ↓</b> ACTINIDES";

            main.appendChild(placeholder);

        } else {

            const spacer = document.createElement("div");

            main.appendChild(spacer);

        }

    }

}


/* =====================================================
   BUILD F-BLOCK ROWS
===================================================== */

const lanth = document.getElementById("lanth");
const act = document.getElementById("act");


DATA
    .filter(e => e.number >= 57 && e.number <= 71)
    .forEach(e => lanth.appendChild(makeTile(e)));


DATA
    .filter(e => e.number >= 89 && e.number <= 103)
    .forEach(e => act.appendChild(makeTile(e)));


/* =====================================================
   COLOR LEGEND
===================================================== */

const legend = document.getElementById("legend");

Object.entries(COLORS).forEach(([name, color]) => {

    const item = document.createElement("div");

    item.className = "legend-item";

    item.innerHTML = `
        <span class="swatch" style="background:${color}"></span>
        ${name}
    `;

    legend.appendChild(item);

});


/* =====================================================
   PHYSICAL STATE AT TEMPERATURE
===================================================== */

function stateAt(element, temperature) {

    const melting = element.melting_k;
    const boiling = element.boiling_k;

    if (
        melting !== null &&
        melting !== undefined &&
        boiling !== null &&
        boiling !== undefined
    ) {

        if (temperature < melting) {
            return "Solid";
        }

        if (temperature < boiling) {
            return "Liquid";
        }

        return "Gas";

    }


    if (Math.abs(temperature - 298.15) < 1) {

        return element.state || "Unknown";

    }


    if (element.state === "Unknown") {
        return "Unknown";
    }

    return "Not established for this temperature";

}


/* =====================================================
   GET ACTIVE FILTERS
===================================================== */

function filters() {

    return {

        q: document
            .getElementById("search")
            .value
            .trim()
            .toLowerCase(),

        primary: document
            .getElementById("primary")
            .value,

        families: [
            ...families.selectedOptions
        ].map(option => option.value),

        group: groupSelect.value,

        block: document
            .getElementById("block")
            .value,

        period: periodSelect.value,

        state: document
            .getElementById("state")
            .value,

        temperature: Number(
            document.getElementById("temp").value
        )

    };

}


/* =====================================================
   CHECK ELEMENT FILTER MATCH
===================================================== */

function matches(element, filter) {

    if (
        filter.q &&
        !(
            `${element.name} ${element.symbol} ${element.number}`
            .toLowerCase()
            .includes(filter.q)
        )
    ) {
        return false;
    }


    if (
        filter.primary &&
        element.primary_classification !== filter.primary
    ) {
        return false;
    }


    if (
        filter.families.length &&
        !filter.families.some(tag =>
            (element.classifications || []).includes(tag)
        )
    ) {
        return false;
    }


    if (
        filter.group &&
        String(element.group) !== filter.group
    ) {
        return false;
    }


    if (
        filter.block &&
        element.block !== filter.block
    ) {
        return false;
    }


    if (
        filter.period &&
        String(element.period) !== filter.period
    ) {
        return false;
    }


    if (
        filter.state &&
        stateAt(element, filter.temperature) !== filter.state
    ) {
        return false;
    }


    return true;

}


/* =====================================================
   UPDATE TABLE HIGHLIGHTS
===================================================== */

function applyHighlights() {

    const filter = filters();

    const hasFilter = Boolean(
        filter.q ||
        filter.primary ||
        filter.families.length ||
        filter.group ||
        filter.block ||
        filter.period ||
        filter.state
    );


    document.querySelectorAll(".element").forEach(button => {

        const element = byNum.get(
            Number(button.dataset.n)
        );

        button.classList.toggle(
            "dim",
            hasFilter && !matches(element, filter)
        );

        button.classList.toggle(
            "selected",
            selected === element.number
        );

    });


    const celsius = (
        filter.temperature - 273.15
    ).toFixed(1);

    document.getElementById("tempout").textContent =
        `${filter.temperature} K · ${celsius} °C`;

}


/* =====================================================
   FORMAT MISSING VALUES
===================================================== */

function fmt(value, unit = "") {

    if (
        value === null ||
        value === undefined ||
        value === ""
    ) {
        return "Not available";
    }

    return `${value}${unit}`;

}


/* =====================================================
   ELEMENT INFORMATION PANEL
===================================================== */

function renderDetail() {

    const root = document.getElementById("detail");


    // No selected element: keep the panel hidden.
    if (selected === null) {

        root.innerHTML = "";

        return;

    }


    const element = byNum.get(selected);

    const temperature = Number(
        document.getElementById("temp").value
    );

    const state = stateAt(element, temperature);


    const tags = (
        element.classifications || []
    ).map(tag => `
        <span class="tag">${tag}</span>
    `).join("");


    const density = element.density === null
        ? null
        : `${element.density} ${element.density_unit || "g/cm³"}`;


    const ionisation = element.ionisation_energy === null
        ? null
        : `${element.ionisation_energy} kJ/mol`;


    const melting = element.melting_k === null
        ? null
        : `${element.melting_k} K`;


    const boiling = element.boiling_k === null
        ? null
        : `${element.boiling_k} K`;


    root.innerHTML = `

        <div class="detail" style="--c:${element.color}">

            <div class="detailhead">

                <div class="big-symbol">

                    <span>${element.number}</span>

                    <strong>${element.symbol}</strong>

                    <span>${element.mass} u</span>

                </div>


                <div>

                    <div class="detail-title">
                        ${element.name}
                    </div>

                    <div class="detail-meta">
                        Atomic number ${element.number}
                        · Group ${element.group}
                        · Period ${element.period}
                        · ${element.block.toUpperCase()}-block
                    </div>

                    <div class="tags">
                        ${tags}
                    </div>

                </div>

            </div>


            <div class="detailbody">


                <!-- GENERAL PROPERTIES -->

                <div class="sectiontitle">
                    General Properties
                </div>

                <div class="cards">

                    <div class="info">
                        <div class="label">Atomic mass</div>
                        <div class="value">
                            ${element.mass} u
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">
                            Physical state · ${temperature} K
                        </div>
                        <div class="value">
                            ${state}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Element family</div>
                        <div class="value">
                            ${element.category}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Group family</div>
                        <div class="value">
                            ${element.group_family}
                        </div>
                    </div>

                </div>


                <!-- SCIENTIFIC PROPERTIES -->

                <div class="sectiontitle">
                    Scientific Properties
                </div>

                <div class="cards">

                    <div class="info">
                        <div class="label">
                            Electron configuration
                        </div>
                        <div class="value">
                            ${fmt(element.electron_configuration)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Density</div>
                        <div class="value">
                            ${fmt(density)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">
                            First ionisation energy
                        </div>
                        <div class="value">
                            ${fmt(ionisation)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Key isotopes</div>
                        <div class="value">
                            ${fmt(element.isotopes)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Melting point</div>
                        <div class="value">
                            ${fmt(melting)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Boiling point</div>
                        <div class="value">
                            ${fmt(boiling)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Supply risk</div>
                        <div class="value">
                            ${fmt(element.supply_risk)}
                        </div>
                    </div>

                    <div class="info">
                        <div class="label">Radioactivity</div>
                        <div class="value">
                            ${
                                element.radioactive
                                ? "No stable isotopes"
                                : "At least one stable isotope"
                            }
                        </div>
                    </div>

                </div>


                <!-- USES -->

                <div class="sectiontitle">
                    Uses & Applications
                </div>

                <div class="textcard">
                    ${fmt(element.uses)}
                </div>


                <!-- DISCOVERY -->

                <div class="sectiontitle">
                    Discovery & History
                </div>

                <div class="textcard">
                    ${
                        element.discovery
                        ? element.discovery
                        : "Not available in the current local reference dataset."
                    }
                </div>


                <!-- CLASSIFICATION NOTES -->

                <div class="sectiontitle">
                    Classification Notes
                </div>

                <div class="textcard">
                    Element classifications can overlap.
                    Some labels, including metalloid boundaries,
                    group 3 membership and rare-earth definitions,
                    depend on the convention used.

                    "Synthetic or predominantly synthetic" is a broad
                    occurrence label and does not mean that every atom
                    of the element has only been made artificially.
                </div>


                <div class="muted" style="margin-top:10px">
                    Missing measurements are shown as "Not available".
                    Density units depend on the reference data.
                    Ionisation energy is expressed in kJ/mol.
                </div>


            </div>

        </div>

    `;

}


/* =====================================================
   TILE COLOR MODES
===================================================== */

const BLOCK_COLORS = {
    s: "#d69b67",
    p: "#65aaa7",
    d: "#719dcc",
    f: "#c184a6"
};


document.getElementById("colorMode").addEventListener(
    "change",
    () => {

        const mode = document.getElementById("colorMode").value;

        document.querySelectorAll(".element").forEach(button => {

            const element = byNum.get(
                Number(button.dataset.n)
            );

            button.style.setProperty(
                "--c",
                mode === "block"
                    ? BLOCK_COLORS[element.block]
                    : element.color
            );

        });

        if (selected !== null) {
            renderDetail();
        }

    }
);


/* =====================================================
   FILTER EVENTS
===================================================== */

[
    "search",
    "primary",
    "group",
    "block",
    "period",
    "state",
    "families",
    "temp"
].forEach(id => {

    document.getElementById(id).addEventListener(
        "input",
        () => {

            applyHighlights();

            if (selected !== null) {
                renderDetail();
            }

        }
    );

});


/* =====================================================
   CLEAR FILTERS
===================================================== */

document.getElementById("clear").addEventListener(
    "click",
    () => {

        [
            "search",
            "primary",
            "group",
            "block",
            "period",
            "state"
        ].forEach(id => {

            document.getElementById(id).value = "";

        });


        [...families.options].forEach(option => {
            option.selected = false;
        });


        document.getElementById("temp").value = 298;

        document.getElementById("colorMode").value = "family";


        document.querySelectorAll(".element").forEach(button => {

            const element = byNum.get(
                Number(button.dataset.n)
            );

            button.style.setProperty("--c", element.color);

        });


        applyHighlights();

        if (selected !== null) {
            renderDetail();
        }

    }
);


/* =====================================================
   CLOSE ALL FILTER DROPDOWNS
===================================================== */

document.getElementById("closeFilters").addEventListener(
    "click",
    () => {

        document.querySelectorAll(".filter").forEach(item => {
            item.open = false;
        });

    }
);


/* =====================================================
   INITIALIZE
===================================================== */

function render() {
    applyHighlights();
}

render();
renderDetail();

</script>

</body>
</html>
"""


# =========================================================
# INSERT DATA
# =========================================================

HTML = (
    HTML
    .replace("__DATA__", DATA_JSON)
    .replace("__COLORS__", COLORS_JSON)
    .replace("__GROUPS__", GROUPS_JSON)
)


# =========================================================
# DISPLAY
# =========================================================

components.html(
    HTML,
    height=1850,
    scrolling=False
)
