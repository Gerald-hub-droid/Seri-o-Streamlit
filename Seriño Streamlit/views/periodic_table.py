"""RSC-inspired interactive periodic table for The Engineer's Hub."""

import json

import streamlit as st
import streamlit.components.v1 as components

from core.element_data import ELEMENTS, CATEGORY_COLORS
from core.ui import setup_page


setup_page(
    "periodic_table",
    "Periodic Table",
    "Explore all 118 chemical elements and their properties.",
    "⚛️",
    header=False,
)

# Standard-state reference at approximately 20–25 °C.
GASES = {1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86}
LIQUIDS = {35, 80}
UNKNOWN_STATE = set(range(104, 119)) | {85, 117, 118}

ELEMENT_PAYLOAD = []

for source in ELEMENTS:
    item = dict(source)
    number = item["number"]

    # IMPORTANT:
    # Helium belongs to Group 18, not Group 2.
    if number == 2:
        item["group"] = 18
        item["column"] = 18
        item["table_col"] = 18

    if number in UNKNOWN_STATE:
        state = "Unknown"
    elif number in GASES:
        state = "Gas"
    elif number in LIQUIDS:
        state = "Liquid"
    else:
        state = "Solid"

    item["state"] = state
    item["is_metal"] = item["category"] not in {
        "Metalloid",
        "Reactive nonmetal",
        "Halogen",
        "Noble gas",
        "Unknown",
    }

    ELEMENT_PAYLOAD.append(item)


DATA_JSON = json.dumps(
    ELEMENT_PAYLOAD,
    ensure_ascii=False,
).replace("</", "<\\/")

COLORS_JSON = json.dumps(CATEGORY_COLORS)


HTML = r'''
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
:root {
    color-scheme: dark;
    --page: #101a2a;
    --panel: #172438;
    --line: #31445d;
    --text: #edf3fa;
    --muted: #9aabc0;
    --accent: #35a9bd;
    --accent2: #75d0dc;
}

* {
    box-sizing: border-box;
}

html,
body {
    margin: 0;
    padding: 0;
    width: 100%;
    background: transparent;
    color: var(--text);
    font-family: Inter, ui-sans-serif, system-ui, sans-serif;
}

.app {
    width: 100%;
    max-width: 1600px;
    margin: 0 auto;
    padding: 8px 8px 20px;
}

.topline {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 12px;
}

.kicker {
    color: var(--accent2);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.heading {
    font-size: clamp(19px, 2.2vw, 27px);
    font-weight: 800;
    margin-top: 3px;
}

.subheading {
    color: var(--muted);
    font-size: 11px;
    margin-top: 3px;
}

.pill {
    border: 1px solid var(--line);
    border-radius: 999px;
    color: #c6d4e5;
    padding: 7px 11px;
    font-size: 10px;
    white-space: nowrap;
}

.controls {
    display: grid;
    grid-template-columns: 1.25fr 1fr 1fr;
    gap: 9px;
    margin-bottom: 10px;
}

.control-card {
    min-width: 0;
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 9px;
    padding: 10px 11px;
}

.control-title {
    color: #c8d6e7;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 8px;
}

.button-row {
    display: flex;
    flex-wrap: wrap;
    gap: 5px;
}

button {
    font: inherit;
    cursor: pointer;
}

.chip {
    color: #c7d4e3;
    background: #1d2d43;
    border: 1px solid #3a506b;
    border-radius: 5px;
    padding: 5px 8px;
    font-size: 10px;
}

.chip:hover {
    border-color: var(--accent2);
    color: #fff;
}

.chip.active {
    background: #1b5966;
    border-color: #42b9c8;
    color: #fff;
}

.clear {
    background: #24364d;
    border: 1px solid #49617d;
    color: #dce8f5;
    border-radius: 5px;
    padding: 6px 10px;
    font-size: 10px;
}

.temp-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.temp-value {
    color: #fff;
    font-weight: 800;
    font-size: 12px;
}

input[type=range] {
    width: 100%;
    accent-color: #42b9c8;
    margin: 8px 0 2px;
}

.temp-scale {
    display: flex;
    justify-content: space-between;
    color: var(--muted);
    font-size: 9px;
}

.filters-line {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 8px;
    margin: 8px 0 10px;
}

.filter-label {
    color: var(--muted);
    font-size: 9px;
    font-weight: 800;
    letter-spacing: .8px;
    text-transform: uppercase;
}

.table-shell {
    background: #111d2d;
    border: 1px solid #293c53;
    border-radius: 10px;
    padding: 12px 10px 13px;
    overflow-x: auto;
}

.table-inner {
    min-width: 860px;
}

.group-row,
.period-row {
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 4px;
}

.group-row {
    margin-bottom: 5px;
}

.group-label {
    text-align: center;
    color: #7f94ad;
    font-size: 9px;
    font-weight: 700;
    padding: 2px 0;
}

.period-row {
    margin-bottom: 4px;
}

.cell {
    min-width: 0;
    min-height: 64px;
    position: relative;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    border: 1px solid var(--tile);
    border-radius: 5px;
    background: color-mix(
        in srgb,
        var(--tile) 24%,
        #172438
    );
    color: #f4f7fb;
    padding: 4px 2px;
    text-align: center;
    transition: .13s ease;
}

.cell:hover {
    transform: translateY(-2px);
    filter: brightness(1.25);
    z-index: 2;
}

.cell.selected {
    outline: 2px solid #fff;
    outline-offset: 1px;
}

.cell.dimmed {
    opacity: .15;
    filter: grayscale(.65);
}

.cell .num {
    position: absolute;
    top: 4px;
    left: 5px;
    color: #d4dfeb;
    font-size: 8px;
    font-weight: 700;
}

.cell .symbol {
    font-size: clamp(15px, 1.7vw, 21px);
    font-weight: 850;
    line-height: 1.1;
    margin-top: 5px;
}

.cell .name {
    width: 100%;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    color: #e0e9f2;
    font-size: 8px;
    margin-top: 3px;
}

.cell .mass {
    color: #bdcada;
    font-size: 7px;
    margin-top: 2px;
}

.empty {
    min-height: 64px;
    border: 1px dashed #26384e;
    border-radius: 5px;
    opacity: .45;
}

.series-wrap {
    margin-top: 11px;
}

.series-title {
    color: #8fa4bc;
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 1.1px;
    margin: 0 0 5px 2px;
    text-transform: uppercase;
}

.series-grid {
    display: grid;
    grid-template-columns: repeat(15, minmax(0, 1fr));
    gap: 4px;
}

.series-grid .cell {
    min-height: 61px;
}

.series-note {
    color: #7489a2;
    font-size: 9px;
    margin: 8px 0 0;
}

.legend {
    display: flex;
    flex-wrap: wrap;
    gap: 7px 12px;
    padding: 10px 2px 1px;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 5px;
    color: #aebed0;
    font-size: 9px;
}

.swatch {
    width: 8px;
    height: 8px;
    border-radius: 2px;
}

.detail {
    display: grid;
    grid-template-columns: minmax(175px, .7fr) minmax(0, 2.3fr);
    gap: 10px;
    margin-top: 11px;
}

.detail-main,
.detail-data {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 9px;
    padding: 12px;
    min-width: 0;
}

.detail-main {
    display: flex;
    align-items: center;
    gap: 12px;
}

.detail-symbol {
    display: flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 66px;
    height: 70px;
    border-radius: 8px;
    background: color-mix(
        in srgb,
        var(--tile) 28%,
        #172438
    );
    border: 1px solid var(--tile);
    color: #fff;
    font-size: 30px;
    font-weight: 900;
}

.detail-number {
    color: var(--muted);
    font-size: 9px;
    font-weight: 800;
    letter-spacing: 1px;
}

.detail-name {
    font-size: 18px;
    font-weight: 850;
    margin: 4px 0 2px;
}

.detail-category {
    color: #c8d7e8;
    font-size: 10px;
}

.detail-data-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-bottom: 9px;
}

.detail-data-head strong {
    font-size: 11px;
}

.detail-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 7px;
}

.datum {
    background: #1d2c41;
    border-radius: 6px;
    padding: 8px;
    min-width: 0;
}

.datum span {
    display: block;
    color: #91a5bd;
    font-size: 8px;
    margin-bottom: 4px;
}

.datum b {
    display: block;
    color: #edf4fb;
    font-size: 11px;
    overflow-wrap: anywhere;
}

.footer {
    color: #657b95;
    text-align: right;
    font-size: 8px;
    margin-top: 9px;
}

@media(max-width:900px) {
    .controls {
        grid-template-columns: 1fr 1fr;
    }

    .controls .control-card:first-child {
        grid-column: 1 / -1;
    }

    .detail {
        grid-template-columns: 1fr;
    }

    .detail-grid {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
}

@media(max-width:560px) {
    .app {
        padding: 5px 2px 14px;
    }

    .pill {
        display: none;
    }

    .controls {
        grid-template-columns: 1fr;
    }

    .controls .control-card:first-child {
        grid-column: auto;
    }

    .table-shell {
        padding: 8px 6px;
    }

    .table-inner {
        min-width: 820px;
    }

    .detail-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
</style>
</head>

<body>
<div class="app">

    <div class="topline">
        <div>
            <div class="kicker">
                The Engineer's Hub · Chemistry reference
            </div>
            <div class="heading">
                Periodic Table of Elements
            </div>
            <div class="subheading">
                Select an element to explore its position and properties.
            </div>
        </div>

        <div class="pill">
            118 ELEMENTS · 18 GROUPS · 7 PERIODS
        </div>
    </div>

    <div class="controls">

        <section class="control-card">
            <div class="control-title">Temperature reference</div>

            <div class="temp-head">
                <span class="subheading">Temperature display</span>
                <span class="temp-value" id="tempValue">
                    298 K · 25 °C
                </span>
            </div>

            <input
                id="temperature"
                type="range"
                min="0"
                max="6000"
                step="1"
                value="298"
            >

            <div class="temp-scale">
                <span>0 K</span>
                <span>3,000 K</span>
                <span>6,000 K</span>
            </div>

            <div class="subheading">
                Element states use standard room-temperature data.
            </div>
        </section>

        <section class="control-card">
            <div class="control-title">Classification</div>

            <div class="button-row" id="classification">
                <button class="chip" data-value="Metal">Metal</button>
                <button class="chip" data-value="Non-metal">Non-metal</button>
                <button class="chip" data-value="Metalloid">Metalloid</button>
                <button class="chip" data-value="Unknown">Unknown</button>
            </div>
        </section>

        <section class="control-card">
            <div class="control-title">Physical state</div>

            <div class="button-row" id="states">
                <button class="chip" data-value="Solid">Solid</button>
                <button class="chip" data-value="Liquid">Liquid</button>
                <button class="chip" data-value="Gas">Gas</button>
                <button class="chip" data-value="Unknown">Unknown</button>
            </div>
        </section>

    </div>

    <div class="filters-line">
        <span class="filter-label">Groups</span>
        <div class="button-row" id="groups"></div>

        <span class="filter-label">Blocks</span>

        <div class="button-row" id="blocks">
            <button class="chip" data-value="s">s</button>
            <button class="chip" data-value="p">p</button>
            <button class="chip" data-value="d">d</button>
            <button class="chip" data-value="f">f</button>
        </div>
    </div>

    <div class="filters-line">
        <span class="filter-label">Periods</span>
        <div class="button-row" id="periods"></div>

        <button class="clear" id="clearFilters" style="margin-left:auto">
            Clear filters ↺
        </button>
    </div>

    <div class="table-shell">
        <div class="table-inner">

            <div class="group-row" id="groupLabels"></div>

            <div id="mainTable"></div>

            <div class="series-wrap">
                <div class="series-title">Lanthanides · 57–71</div>
                <div class="series-grid" id="lanthanides"></div>
            </div>

            <div class="series-wrap">
                <div class="series-title">Actinides · 89–103</div>
                <div class="series-grid" id="actinides"></div>
            </div>

            <div class="series-note">
                Lanthanide and actinide series are displayed separately.
            </div>

            <div class="legend" id="legend"></div>

        </div>
    </div>

    <section class="detail" id="detail"></section>

    <div class="footer">
        THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS
    </div>

</div>

<script>
const elements = __DATA__;
const colors = __COLORS__;

const byNumber = new Map(
    elements.map(e => [e.number, e])
);

let selected = 26;

const filters = {
    classification: new Set(),
    states: new Set(),
    groups: new Set(),
    blocks: new Set(),
    periods: new Set()
};

const nonMetalCategories = new Set([
    "Reactive nonmetal",
    "Halogen",
    "Noble gas"
]);

const categoryGroup = [
    "Alkali metal",
    "Alkaline earth metal",
    "Transition metal",
    "Post-transition metal",
    "Metalloid",
    "Reactive nonmetal",
    "Halogen",
    "Noble gas",
    "Lanthanide",
    "Actinide",
    "Unknown"
];


function isDimmed(e) {

    const c = filters.classification;

    if (c.size) {

        const ok = [...c].some(v =>
            v === "Metal"
                ? e.is_metal
                : v === "Non-metal"
                ? nonMetalCategories.has(e.category)
                : v === "Metalloid"
                ? e.category === "Metalloid"
                : e.category === "Unknown"
        );

        if (!ok) return true;
    }

    if (
        filters.states.size &&
        !filters.states.has(e.state)
    ) {
        return true;
    }

    if (
        filters.groups.size &&
        !filters.groups.has(String(e.group))
    ) {
        return true;
    }

    if (
        filters.blocks.size &&
        !filters.blocks.has(e.block)
    ) {
        return true;
    }

    if (filters.periods.size) {

        const p =
            e.number >= 57 && e.number <= 71
                ? "Lanthanides"
                : e.number >= 89 && e.number <= 103
                ? "Actinides"
                : String(e.period);

        if (!filters.periods.has(p)) return true;
    }

    return false;
}


function tile(e) {

    const color = colors[e.category] || "#7d8994";

    return `
        <button
            class="cell ${
                selected === e.number ? "selected" : ""
            } ${
                isDimmed(e) ? "dimmed" : ""
            }"
            style="--tile:${color}"
            data-number="${e.number}"
            title="${e.name} · ${e.number}"
            aria-label="${e.name}, atomic number ${e.number}"
        >
            <span class="num">${e.number}</span>
            <span class="symbol">${e.symbol}</span>
            <span class="name">${e.name}</span>
            <span class="mass">
                ${Number(e.mass).toFixed(3).replace(/0+$/,'').replace(/\.$/,'')}
            </span>
        </button>
    `;
}


function empty() {
    return '<div class="empty" aria-hidden="true"></div>';
}


function renderTable() {

    const labels = Array.from(
        {length:18},
        (_,i) => `<div class="group-label">${i+1}</div>`
    ).join("");

    document.getElementById("groupLabels").innerHTML = labels;

    let rows = "";

    for (let p = 1; p <= 7; p++) {

        rows += '<div class="period-row">';

        for (let g = 1; g <= 18; g++) {

            const e = elements.find(x =>
                x.period === p &&
                x.group === g &&
                !(x.number >= 57 && x.number <= 71) &&
                !(x.number >= 89 && x.number <= 103)
            );

            rows += e ? tile(e) : empty();
        }

        rows += "</div>";
    }

    document.getElementById("mainTable").innerHTML = rows;

    document.getElementById("lanthanides").innerHTML =
        elements
            .filter(e => e.number >= 58 && e.number <= 71)
            .map(tile)
            .join("");

    document.getElementById("actinides").innerHTML =
        elements
            .filter(e => e.number >= 90 && e.number <= 103)
            .map(tile)
            .join("");

    document.querySelectorAll(".cell").forEach(btn => {

        btn.addEventListener("click", () => {

            selected = Number(btn.dataset.number);

            renderTable();
            renderDetail();

        });

    });
}


function renderDetail() {

    const e = byNumber.get(selected);

    const color = colors[e.category] || "#7d8994";

    const group =
        (e.number >= 58 && e.number <= 71) ||
        (e.number >= 90 && e.number <= 103)
            ? "f-block"
            : e.group;

    const data = [
        ["Atomic number", e.number],
        ["Relative atomic mass", `${e.mass} u`],
        ["Group", group],
        ["Period", e.period],
        ["Block", `${e.block}-block`],
        ["Physical state", e.state],
        ["Classification", e.category],
        ["Symbol", e.symbol]
    ];

    document.getElementById("detail").innerHTML = `
        <div class="detail-main" style="--tile:${color}">
            <div class="detail-symbol">${e.symbol}</div>

            <div>
                <div class="detail-number">
                    ATOMIC NUMBER ${e.number}
                </div>

                <div class="detail-name">${e.name}</div>

                <div class="detail-category">
                    ${e.category}
                </div>
            </div>
        </div>

        <div class="detail-data">
            <div class="detail-data-head">
                <strong>Element information</strong>
                <span class="subheading">Selected element</span>
            </div>

            <div class="detail-grid">
                ${data.map(d => `
                    <div class="datum">
                        <span>${d[0]}</span>
                        <b>${d[1]}</b>
                    </div>
                `).join("")}
            </div>
        </div>
    `;
}


function addChips(id, values, setName) {

    const root = document.getElementById(id);

    root.innerHTML = values.map(v => `
        <button class="chip" data-value="${v}">
            ${v}
        </button>
    `).join("");

    root.querySelectorAll("button").forEach(b => {

        b.addEventListener("click", () => {

            const value = b.dataset.value;
            const set = filters[setName];

            set.has(value)
                ? set.delete(value)
                : set.add(value);

            b.classList.toggle(
                "active",
                set.has(value)
            );

            renderTable();

        });

    });
}


function setupFilter(id, setName) {

    document
        .querySelectorAll(`#${id} .chip`)
        .forEach(b => {

            b.addEventListener("click", () => {

                const value = b.dataset.value;
                const set = filters[setName];

                set.has(value)
                    ? set.delete(value)
                    : set.add(value);

                b.classList.toggle(
                    "active",
                    set.has(value)
                );

                renderTable();

            });

        });
}


addChips(
    "groups",
    Array.from({length:18}, (_,i) => String(i+1)),
    "groups"
);

addChips(
    "periods",
    ["1","2","3","4","5","6","7","Lanthanides","Actinides"],
    "periods"
);

setupFilter("classification", "classification");
setupFilter("states", "states");
setupFilter("blocks", "blocks");


function renderLegend() {

    document.getElementById("legend").innerHTML =
        categoryGroup.map(c => `
            <div class="legend-item">
                <i
                    class="swatch"
                    style="background:${colors[c] || '#7d8994'}"
                ></i>
                ${c}
            </div>
        `).join("");
}


document
    .getElementById("clearFilters")
    .addEventListener("click", () => {

        Object.values(filters).forEach(s => s.clear());

        document
            .querySelectorAll(".chip.active")
            .forEach(b => b.classList.remove("active"));

        renderTable();

    });


const temp = document.getElementById("temperature");

function updateTemperature() {

    const k = Number(temp.value);
    const c = k - 273.15;

    document.getElementById("tempValue").textContent =
        `${k.toLocaleString()} K · ${c.toFixed(1)} °C`;
}

temp.addEventListener("input", updateTemperature);


renderTable();
renderDetail();
renderLegend();
updateTemperature();

</script>
</body>
</html>
'''

HTML = HTML.replace(
    "__DATA__",
    DATA_JSON
).replace(
    "__COLORS__",
    COLORS_JSON
)

components.html(
    HTML,
    height=1120,
    scrolling=False
)
