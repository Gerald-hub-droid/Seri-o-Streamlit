import json

import streamlit as st
import streamlit.components.v1 as components

from core.element_data import ELEMENTS, CATEGORY_COLORS, GROUP_FAMILIES
from core.ui import setup_page


setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Explore all 118 elements, their families, and the facts scientists know about them.",
    "⚛️",
)

DATA_JSON = json.dumps(ELEMENTS, ensure_ascii=False).replace("</", "<\\/")
COLORS_JSON = json.dumps(CATEGORY_COLORS)
GROUPS_JSON = json.dumps(GROUP_FAMILIES)

HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: transparent; }
body {
    color: #eef3fa;
    font: 14px/1.45 Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}
button, input, select { font: inherit; }
.atlas { --ink: #eef3fa; --muted: #98a9bd; --line: #26374b; --panel: #101b2a; padding: 4px 2px 24px; }
.intro {
    display: flex; justify-content: space-between; align-items: flex-end; gap: 20px;
    padding: 20px 22px; margin-bottom: 14px; border: 1px solid #293c52; border-radius: 16px;
    background: radial-gradient(ellipse at 85% 0%, #324c6738, transparent 55%), linear-gradient(135deg, #131f30, #0c1522);
}
.eyebrow { color: #82d7d0; font-size: 10px; font-weight: 850; letter-spacing: .18em; }
h1 { margin: 5px 0 4px; font-size: clamp(22px, 3vw, 31px); letter-spacing: -.04em; line-height: 1.12; }
.intro p { max-width: 560px; color: #aab9ca; font-size: 12px; margin: 0; }
.stats { display: flex; gap: 8px; flex-shrink: 0; }
.stat { min-width: 70px; padding: 9px 11px; text-align: center; border: 1px solid #31465c; border-radius: 11px; background: #0b1420a8; }
.stat b { display: block; color: #f1f6fb; font-size: 17px; line-height: 1.1; }
.stat span { color: #92a5ba; font-size: 9px; text-transform: uppercase; letter-spacing: .08em; }
.toolbar {
    display: grid; grid-template-columns: minmax(190px, 1.7fr) repeat(5, minmax(100px, 1fr)) auto;
    align-items: end; gap: 8px; padding: 11px; margin-bottom: 9px;
    border: 1px solid var(--line); border-radius: 13px; background: #101a28;
}
.control label { display: block; margin: 0 0 5px 2px; color: #95a9bf; font-size: 10px; font-weight: 700; }
.control input, .control select {
    width: 100%; min-height: 37px; padding: 8px 10px; border: 1px solid #34475e;
    border-radius: 8px; outline: 0; background: #0b1420; color: var(--ink); font-size: 11px;
}
.control input:focus, .control select:focus { border-color: #62c6c0; box-shadow: 0 0 0 2px #62c6c026; }
.searchbox { position: relative; }
.searchbox input { padding-left: 32px; }
.searchbox:before { content: "⌕"; position: absolute; left: 11px; bottom: 6px; color: #8aabc0; font-size: 20px; }
.reset {
    min-height: 37px; padding: 8px 12px; border: 1px solid #39516b; border-radius: 8px;
    color: #d4e4f4; background: #1a2b3e; cursor: pointer; font-size: 10px; font-weight: 750;
}
.reset:hover { background: #243b53; }
.display-row {
    display: flex; align-items: center; justify-content: space-between; gap: 18px;
    padding: 9px 12px; margin-bottom: 8px; border: 1px solid var(--line);
    border-radius: 11px; background: #101a28;
}
.temperature { display: flex; flex: 1; align-items: center; gap: 10px; min-width: 180px; }
.temperature label { color: #95a9bf; font-size: 10px; font-weight: 750; white-space: nowrap; }
.temperature input { width: min(100%, 420px); accent-color: #69c6bf; }
.temperature output { min-width: 106px; color: #c7d7e7; font-size: 10px; text-align: right; }
.color-control { display: flex; align-items: center; gap: 8px; }
.color-control label { color: #95a9bf; font-size: 10px; white-space: nowrap; }
.color-control select { min-height: 32px; padding: 5px 8px; border: 1px solid #34475e; border-radius: 7px; background: #0b1420; color: var(--ink); font-size: 10px; }
.resultline { display: flex; justify-content: space-between; align-items: center; gap: 12px; min-height: 25px; margin: 0 3px 7px; }
.resultcount { color: #9eb1c6; font-size: 10px; }
.resultcount strong { color: #e5eef8; }
.hint { color: #74899f; font-size: 9px; text-align: right; }
.tableframe { overflow-x: auto; padding: 12px; border: 1px solid #26394d; border-radius: 14px; background: linear-gradient(145deg, #111d2c, #0b1420); }
.tablegrid { display: grid; grid-template-columns: 31px repeat(18, minmax(48px, 1fr)); gap: 4px; min-width: 960px; }
.axis { display: flex; align-items: center; justify-content: center; color: #8298ae; font-size: 9px; }
.group-axis { min-height: 20px; }
.element {
    --tile: #7d8994; position: relative; min-width: 0; min-height: 70px; padding: 5px 4px;
    overflow: hidden; text-align: left; color: #f1f6fb; cursor: pointer;
    border: 1px solid color-mix(in srgb, var(--tile) 70%, #53677b);
    border-radius: 8px; background: color-mix(in srgb, var(--tile) 18%, #0d1724);
    transition: transform .14s ease, border-color .14s ease, opacity .14s ease, box-shadow .14s ease;
}
.element:hover { z-index: 2; transform: translateY(-2px); border-color: #fff; background: color-mix(in srgb, var(--tile) 32%, #0d1724); }
.element:focus-visible { outline: 2px solid #e5f5ff; outline-offset: 1px; }
.element.selected { z-index: 1; border-color: #fff; box-shadow: 0 0 0 2px var(--tile), 0 0 17px #fff2; }
.element.dimmed { opacity: .19; filter: grayscale(.7); }
.atomic-no { color: #d1dbe6; font-size: 8px; line-height: 1; }
.symbol { display: block; margin: 3px 0 1px; font-size: 20px; font-weight: 850; line-height: 1; }
.element-name { display: block; overflow: hidden; color: #d6e0eb; font-size: 8px; text-overflow: ellipsis; white-space: nowrap; }
.mass-mini { display: block; margin-top: 3px; color: #9eb0c2; font-size: 7px; }
.placeholder {
    display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 70px;
    border: 1px dashed #3d536b; border-radius: 8px; color: #8198ae; background: #132133;
    text-align: center; font-size: 8px; line-height: 1.35;
}
.placeholder b { color: #d9e7f5; font-size: 10px; }
.series { margin-top: 12px; }
.series-title { margin: 0 0 6px 2px; color: #9db1c6; font-size: 9px; font-weight: 850; letter-spacing: .1em; }
.seriesgrid { display: grid; grid-template-columns: repeat(15, minmax(48px, 1fr)); gap: 4px; min-width: 780px; }
.seriesrow { overflow-x: auto; }
.table-note { margin: 10px 2px 0; color: #73899f; font-size: 9px; }
.legend { display: flex; flex-wrap: wrap; gap: 7px 13px; margin: 11px 3px 0; }
.legend-item { display: flex; align-items: center; gap: 5px; color: #9eb0c3; font-size: 9px; }
.swatch { width: 9px; height: 9px; border-radius: 3px; }
.detail {
    --detail: #7d8994; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 2fr);
    gap: 16px; margin-top: 13px; padding: 16px; border: 1px solid #31465c;
    border-radius: 15px; background: radial-gradient(ellipse at 0% 0%, color-mix(in srgb, var(--detail) 14%, transparent), transparent 48%), #101a28;
}
.detail-empty { display: block; padding: 18px; text-align: center; color: #9eb0c3; }
.identity { display: flex; gap: 13px; align-items: flex-start; }
.big-symbol {
    display: flex; flex: 0 0 84px; flex-direction: column; align-items: center; justify-content: center;
    min-height: 92px; border: 1px solid var(--detail); border-radius: 12px;
    background: color-mix(in srgb, var(--detail) 22%, #0b1420);
}
.big-symbol strong { font-size: 36px; line-height: 1; }
.big-symbol span { color: #b8c8d9; font-size: 9px; }
.identity h2 { margin: 1px 0 3px; font-size: 22px; line-height: 1.2; }
.identity p { margin: 0; color: #a1b2c5; font-size: 10px; }
.badges { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }
.badge { padding: 4px 7px; border: 1px solid #3a5067; border-radius: 99px; color: #cfdeec; font-size: 8px; }
.detail-right { min-width: 0; }
.detail-section + .detail-section { margin-top: 12px; }
.section-title { margin-bottom: 6px; color: #a8bed2; font-size: 9px; font-weight: 850; letter-spacing: .11em; text-transform: uppercase; }
.facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; }
.fact { min-width: 0; padding: 8px; border: 1px solid #26394d; border-radius: 8px; background: #0b1420b8; }
.fact-label { color: #859bb1; font-size: 8px; }
.fact-value { margin-top: 3px; color: #ecf3fa; font-size: 10px; font-weight: 750; overflow-wrap: anywhere; }
.fact-note { margin-top: 3px; color: #73889d; font-size: 8px; }
.uses { padding: 9px 10px; border: 1px solid #26394d; border-radius: 8px; color: #bac9d8; background: #0b1420b8; font-size: 10px; }
.data-note { margin-top: 11px; padding: 9px 10px; border-left: 2px solid #69bbb5; color: #8fa4b8; background: #162638; font-size: 9px; }
.empty { margin-top: 12px; padding: 22px; border: 1px dashed #3a5067; border-radius: 12px; color: #9db0c4; text-align: center; }
@media (max-width: 850px) {
    .intro { align-items: flex-start; flex-direction: column; }
    .toolbar { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .searchbox { grid-column: 1 / -1; }
    .detail { grid-template-columns: 1fr; }
}
@media (max-width: 500px) {
    .intro { padding: 16px; }
    .stats { width: 100%; }
    .stat { flex: 1; min-width: 0; }
    .toolbar { grid-template-columns: 1fr 1fr; }
    .reset { align-self: end; }
    .display-row { align-items: flex-start; flex-direction: column; gap: 9px; }
    .temperature { width: 100%; }
    .temperature input { min-width: 40px; }
    .facts { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .detail { padding: 12px; }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { scroll-behavior: auto !important; transition-duration: .01ms !important; }
}
</style>
</head>
<body>
<main class="atlas">
    <section class="intro">
        <div>
            <div class="eyebrow">THE ATOMIC ATLAS · FIELD GUIDE 01</div>
            <h1>Meet the building blocks.</h1>
            <p>Every tile is a doorway into an element. Search, filter, and select one to explore its place in the story of matter.</p>
        </div>
        <div class="stats" aria-label="Periodic table statistics">
            <div class="stat"><b>118</b><span>elements</span></div>
            <div class="stat"><b>7</b><span>periods</span></div>
            <div class="stat"><b>18</b><span>groups</span></div>
        </div>
    </section>

    <section class="toolbar" aria-label="Element filters">
        <div class="control searchbox">
            <label for="search">Find an element</label>
            <input id="search" type="search" autocomplete="off" placeholder="Name, symbol, or atomic number">
        </div>
        <div class="control">
            <label for="family">Family</label>
            <select id="family"><option value="">All families</option></select>
        </div>
        <div class="control">
            <label for="group">Group</label>
            <select id="group"><option value="">All groups</option></select>
        </div>
        <div class="control">
            <label for="period">Period</label>
            <select id="period"><option value="">All periods</option></select>
        </div>
        <div class="control">
            <label for="block">Block</label>
            <select id="block">
                <option value="">All blocks</option>
                <option value="s">S-block</option><option value="p">P-block</option>
                <option value="d">D-block</option><option value="f">F-block</option>
            </select>
        </div>
        <div class="control">
            <label for="state">Phase</label>
            <select id="state">
                <option value="">Any phase</option>
                <option value="Solid">Solid</option>
                <option value="Liquid">Liquid</option>
                <option value="Gas">Gas</option>
                <option value="Unknown">Unknown</option>
                <option value="Not established for this temperature">Not established</option>
            </select>
        </div>
        <button class="reset" id="clear" type="button">Reset</button>
    </section>
    <section class="display-row" aria-label="Display settings">
        <div class="temperature">
            <label for="temperature">Temperature</label>
            <input id="temperature" type="range" min="0" max="6000" step="1" value="298">
            <output id="temperature-value" for="temperature">298 K · 25 °C</output>
        </div>
        <div class="color-control">
            <label for="color-mode">Tile colors</label>
            <select id="color-mode">
                <option value="family">Element family</option>
                <option value="block">Electron block</option>
            </select>
        </div>
    </section>

    <div class="resultline">
        <div class="resultcount" id="result-count" aria-live="polite"></div>
        <div class="hint">Select a tile to open its element card</div>
    </div>

    <section class="tableframe" aria-label="Interactive periodic table">
        <div class="tablegrid" id="main-table"></div>
        <div class="series">
            <div class="series-title">LANTHANIDES · 57–71</div>
            <div class="seriesrow"><div class="seriesgrid" id="lanthanides"></div></div>
        </div>
        <div class="series">
            <div class="series-title">ACTINIDES · 89–103</div>
            <div class="seriesrow"><div class="seriesgrid" id="actinides"></div></div>
        </div>
        <p class="table-note">The separated rows are connected to the positions marked 57–71 and 89–103. Some family and group-3 labels vary by convention.</p>
        <div class="legend" id="legend" aria-label="Element family colors"></div>
    </section>

    <div id="detail" aria-live="polite"></div>
</main>
<script>
"use strict";
const DATA = __DATA__;
const COLORS = __COLORS__;
const GROUPS = __GROUPS__;
const byNumber = new Map(DATA.map(element => [element.number, element]));
const mainTable = document.getElementById("main-table");
const detailRoot = document.getElementById("detail");
let selected = null;
const BLOCK_COLORS = { s: "#d69b67", p: "#65aaa7", d: "#719dcc", f: "#c184a6" };

function addOption(select, value, label) {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = label;
    select.appendChild(option);
}

Object.keys(COLORS).forEach(family => addOption(document.getElementById("family"), family, family));
for (let group = 1; group <= 18; group++) {
    addOption(document.getElementById("group"), String(group), `Group ${group} · ${GROUPS[group] || ""}`);
}
for (let period = 1; period <= 7; period++) {
    addOption(document.getElementById("period"), String(period), `Period ${period}`);
}

function makeTile(element) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "element";
    button.dataset.number = element.number;
    button.style.setProperty("--tile", tileColor(element));
    button.setAttribute("aria-label", `${element.name}, ${element.symbol}, atomic number ${element.number}`);
    button.setAttribute("aria-pressed", "false");
    button.title = `${element.name} · ${element.symbol} · Atomic number ${element.number}`;

    const number = document.createElement("span");
    number.className = "atomic-no";
    number.textContent = String(element.number);
    const symbol = document.createElement("strong");
    symbol.className = "symbol";
    symbol.textContent = element.symbol;
    const name = document.createElement("span");
    name.className = "element-name";
    name.textContent = element.name;
    const mass = document.createElement("span");
    mass.className = "mass-mini";
    mass.textContent = element.mass_display || String(element.mass);
    button.append(number, symbol, name, mass);
    button.addEventListener("click", () => selectElement(element.number));
    return button;
}

const corner = document.createElement("div");
mainTable.appendChild(corner);
for (let group = 1; group <= 18; group++) {
    const axis = document.createElement("div");
    axis.className = "axis group-axis";
    axis.textContent = String(group);
    axis.title = GROUPS[group] || `Group ${group}`;
    mainTable.appendChild(axis);
}

for (let period = 1; period <= 7; period++) {
    const periodAxis = document.createElement("div");
    periodAxis.className = "axis";
    periodAxis.textContent = String(period);
    mainTable.appendChild(periodAxis);
    for (let group = 1; group <= 18; group++) {
        const element = DATA.find(item =>
            item.period === period &&
            item.group === group &&
            !(item.number >= 58 && item.number <= 71) &&
            !(item.number >= 90 && item.number <= 103)
        );
        if (period === 6 && group === 3 || period === 7 && group === 3) {
            const placeholder = document.createElement("div");
            placeholder.className = "placeholder";
            const label = document.createElement("b");
            label.textContent = period === 6 ? "57–71 ↓" : "89–103 ↓";
            const description = document.createElement("span");
            description.textContent = period === 6 ? "Lanthanides" : "Actinides";
            placeholder.append(label, description);
            mainTable.appendChild(placeholder);
        } else {
            mainTable.appendChild(element ? makeTile(element) : document.createElement("div"));
        }
    }
}

DATA.filter(element => element.number >= 57 && element.number <= 71)
    .forEach(element => document.getElementById("lanthanides").appendChild(makeTile(element)));
DATA.filter(element => element.number >= 89 && element.number <= 103)
    .forEach(element => document.getElementById("actinides").appendChild(makeTile(element)));

function tileColor(element) {
    return document.getElementById("color-mode").value === "block"
        ? BLOCK_COLORS[element.block] || "#7d8994"
        : element.color || "#7d8994";
}

function renderLegend() {
    const legend = document.getElementById("legend");
    legend.replaceChildren();
    const entries = document.getElementById("color-mode").value === "block"
        ? [["S-block", BLOCK_COLORS.s], ["P-block", BLOCK_COLORS.p], ["D-block", BLOCK_COLORS.d], ["F-block", BLOCK_COLORS.f]]
        : Object.entries(COLORS);
    entries.forEach(([labelText, color]) => {
        const item = document.createElement("div");
        item.className = "legend-item";
        const swatch = document.createElement("span");
        swatch.className = "swatch";
        swatch.style.backgroundColor = color;
        const label = document.createElement("span");
        label.textContent = labelText;
        item.append(swatch, label);
        legend.appendChild(item);
    });
}

function stateAt(element, temperature) {
    const melting = element.melting_k;
    const boiling = element.boiling_k;
    if (melting !== null && melting !== undefined && boiling !== null && boiling !== undefined) {
        if (temperature < melting) return "Solid";
        if (temperature < boiling) return "Liquid";
        return "Gas";
    }
    if (Math.abs(temperature - 298.15) < 1) return element.state || "Unknown";
    if (element.state === "Unknown") return "Unknown";
    return "Not established for this temperature";
}

function currentFilters() {
    return {
        query: document.getElementById("search").value.trim().toLocaleLowerCase(),
        family: document.getElementById("family").value,
        group: document.getElementById("group").value,
        period: document.getElementById("period").value,
        block: document.getElementById("block").value,
        state: document.getElementById("state").value,
        temperature: Number(document.getElementById("temperature").value)
    };
}

function matches(element, filter) {
    if (filter.query) {
        const exactNumber = /^\d+$/.test(filter.query) && String(element.number) === filter.query;
        const exactSymbol = element.symbol.toLocaleLowerCase() === filter.query;
        const nameMatch = element.name.toLocaleLowerCase().includes(filter.query);
        if (!exactNumber && !exactSymbol && !nameMatch) return false;
    }
    if (filter.family && element.category !== filter.family) return false;
    if (filter.group && String(element.group) !== filter.group) return false;
    if (filter.period && String(element.period) !== filter.period) return false;
    if (filter.block && element.block !== filter.block) return false;
    if (filter.state && stateAt(element, filter.temperature) !== filter.state) return false;
    return true;
}

function updateTable() {
    const filter = currentFilters();
    const active = Boolean(filter.query || filter.family || filter.group || filter.period || filter.block || filter.state);
    const results = DATA.filter(element => matches(element, filter));
    document.querySelectorAll(".element").forEach(button => {
        const number = Number(button.dataset.number);
        const element = byNumber.get(number);
        const match = matches(element, filter);
        button.classList.toggle("dimmed", active && !match);
        button.classList.toggle("selected", number === selected);
        button.style.setProperty("--tile", tileColor(element));
        button.setAttribute("aria-pressed", String(number === selected));
    });
    const count = document.getElementById("result-count");
    count.replaceChildren();
    const strong = document.createElement("strong");
    strong.textContent = String(results.length);
    count.append(strong, document.createTextNode(` of ${DATA.length} elements match`));
    const temperature = filter.temperature;
    document.getElementById("temperature-value").textContent =
        `${temperature} K · ${(temperature - 273.15).toFixed(1)} °C`;
}

function appendFact(parent, label, value, note = "") {
    const card = document.createElement("div");
    card.className = "fact";
    const title = document.createElement("div");
    title.className = "fact-label";
    title.textContent = label;
    const content = document.createElement("div");
    content.className = "fact-value";
    content.textContent = value === null || value === undefined || value === ""
        ? "Not available in this reference"
        : String(value);
    card.append(title, content);
    if (note) {
        const footnote = document.createElement("div");
        footnote.className = "fact-note";
        footnote.textContent = note;
        card.appendChild(footnote);
    }
    parent.appendChild(card);
}

function appendSection(parent, title, className = "facts") {
    const section = document.createElement("section");
    section.className = "detail-section";
    const heading = document.createElement("div");
    heading.className = "section-title";
    heading.textContent = title;
    const content = document.createElement("div");
    content.className = className;
    section.append(heading, content);
    parent.appendChild(section);
    return content;
}

function renderDetail() {
    detailRoot.replaceChildren();
    if (selected === null) {
        const prompt = document.createElement("div");
        prompt.className = "detail detail-empty";
        prompt.textContent = "Choose an element to open its field card, properties, and place in the periodic table.";
        detailRoot.appendChild(prompt);
        return;
    }
    const element = byNumber.get(selected);
    const detail = document.createElement("section");
    detail.className = "detail";
    detail.style.setProperty("--detail", element.color || "#7d8994");

    const identity = document.createElement("div");
    identity.className = "identity";
    const symbolBox = document.createElement("div");
    symbolBox.className = "big-symbol";
    const atomicNumber = document.createElement("span");
    atomicNumber.textContent = String(element.number);
    const symbol = document.createElement("strong");
    symbol.textContent = element.symbol;
    const mass = document.createElement("span");
    mass.textContent = `${element.mass_display || element.mass} u`;
    symbolBox.append(atomicNumber, symbol, mass);
    const copy = document.createElement("div");
    const title = document.createElement("h2");
    title.textContent = element.name;
    const meta = document.createElement("p");
    meta.textContent = `Group ${element.group} · Period ${element.period} · ${element.block.toUpperCase()}-block`;
    const badges = document.createElement("div");
    badges.className = "badges";
    [element.category, element.group_family, element.state].forEach(text => {
        const badge = document.createElement("span");
        badge.className = "badge";
        badge.textContent = text;
        badges.appendChild(badge);
    });
    copy.append(title, meta, badges);
    identity.append(symbolBox, copy);

    const right = document.createElement("div");
    right.className = "detail-right";
    const overview = appendSection(right, "At a glance");
    appendFact(overview, "Atomic number", element.number);
    appendFact(overview, "Protons", element.protons);
    appendFact(overview, "Electrons in a neutral atom", element.electrons);
    appendFact(overview, "Atomic mass", `${element.mass_display || element.mass} u`, element.mass_basis);
    const temperature = Number(document.getElementById("temperature").value);
    appendFact(overview, `Phase at ${temperature} K`, stateAt(element, temperature), element.state_confidence);
    appendFact(overview, "Group family", element.group_family);
    appendFact(overview, "Occurrence", element.synthetic ? "Synthetic or predominantly synthetic" : "Occurs naturally");
    appendFact(overview, "Isotopes", element.radioactive ? "No stable isotopes" : "At least one stable isotope");

    const structure = appendSection(right, "Atomic & physical properties");
    appendFact(structure, "Electron configuration", element.electron_configuration);
    appendFact(structure, "Density", element.density === null || element.density === undefined
        ? null : `${element.density} ${element.density_unit || "g/cm³"}`);
    appendFact(structure, "First ionisation energy", element.ionisation_energy === null || element.ionisation_energy === undefined
        ? null : `${element.ionisation_energy} kJ/mol`);
    appendFact(structure, "Melting point", element.melting_k === null || element.melting_k === undefined
        ? null : `${element.melting_k} K`);
    appendFact(structure, "Boiling point", element.boiling_k === null || element.boiling_k === undefined
        ? null : `${element.boiling_k} K`);
    appendFact(structure, "Selected isotopes", element.isotopes);

    const uses = appendSection(right, "Uses & applications", "uses");
    uses.textContent = element.uses || "Applications are not available in this reference.";

    const note = document.createElement("div");
    note.className = "data-note";
    note.textContent = "Values absent from the bundled reference are marked unavailable rather than estimated. Bracketed masses are representative isotope mass numbers; other displayed masses are relative atomic masses. Element-family boundaries and some group-3 conventions may vary.";
    right.appendChild(note);
    detail.append(identity, right);
    detailRoot.appendChild(detail);
}

function selectElement(number) {
    selected = number;
    updateTable();
    renderDetail();
}

document.getElementById("search").addEventListener("input", updateTable);
["family", "group", "period", "block", "state"].forEach(id => {
    document.getElementById(id).addEventListener("change", updateTable);
});
document.getElementById("temperature").addEventListener("input", () => {
    updateTable();
    if (selected !== null) renderDetail();
});
document.getElementById("color-mode").addEventListener("change", () => {
    updateTable();
    renderLegend();
});
document.getElementById("clear").addEventListener("click", () => {
    ["search", "family", "group", "period", "block", "state"].forEach(id => {
        document.getElementById(id).value = "";
    });
    document.getElementById("temperature").value = "298";
    document.getElementById("color-mode").value = "family";
    selected = null;
    updateTable();
    renderLegend();
    renderDetail();
});

updateTable();
renderLegend();
renderDetail();
</script>
</body>
</html>
"""

HTML = (
    HTML
    .replace("__DATA__", DATA_JSON)
    .replace("__COLORS__", COLORS_JSON)
    .replace("__GROUPS__", GROUPS_JSON)
)

st.space(100)
components.html(HTML, height=1850, scrolling=True)
