
import json

import streamlit as st
import streamlit.components.v1 aimport json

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
    color: #e2e8f0;
    font: 14px/1.45 Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}
button, input, select { font: inherit; }
.atlas {
    color-scheme: dark;
    --ink: #e2e8f0;
    --muted: #94a3b8;
    --line: #1f2d4d;
    --panel: #111c33;
    --panel-soft: #0f172a;
    --accent: #a78bfa;
    --accent2: #22d3ee;
    --accent-soft: #242044;
    padding: 4px 2px 24px;
}
.intro {
    display: flex; justify-content: space-between; align-items: flex-end; gap: 20px;
    padding: 20px 22px; margin-bottom: 14px; border: 1px solid #a78bfa55; border-radius: 16px;
    background: radial-gradient(ellipse at 88% 0%, #22d3ee20, transparent 42%), linear-gradient(135deg, #111c33, #0f172a);
    box-shadow: 0 8px 25px #02061755;
}
.eyebrow { color: var(--accent2); font-size: 10px; font-weight: 850; letter-spacing: .18em; }
h1 { margin: 5px 0 4px; font-size: clamp(22px, 3vw, 31px); letter-spacing: -.04em; line-height: 1.12; }
.intro p { max-width: 560px; color: #cbd5e1; font-size: 12px; margin: 0; }
.stats { display: flex; gap: 8px; flex-shrink: 0; }
.stat { min-width: 70px; padding: 9px 11px; text-align: center; border: 1px solid #1f2d4d; border-radius: 11px; background: #0f172a; }
.stat b { display: block; color: #f8fafc; font-size: 17px; line-height: 1.1; }
.stat span { color: #94a3b8; font-size: 9px; text-transform: uppercase; letter-spacing: .08em; }
.toolbar {
    display: grid; grid-template-columns: minmax(190px, 1.7fr) repeat(5, minmax(100px, 1fr)) auto;
    align-items: end; gap: 8px; padding: 11px; margin-bottom: 9px;
    border: 1px solid var(--line); border-radius: 13px; background: var(--panel);
    box-shadow: 0 4px 14px #02061730;
}
.control label { display: block; margin: 0 0 5px 2px; color: #94a3b8; font-size: 10px; font-weight: 700; }
.control input, .control select {
    width: 100%; min-height: 37px; padding: 8px 10px; border: 1px solid #334155;
    border-radius: 8px; outline: 0; background: #0f172a; color: var(--ink); font-size: 11px;
}
.control input:focus, .control select:focus { border-color: var(--accent); box-shadow: 0 0 0 2px #a78bfa30; }
.searchbox { position: relative; }
.searchbox input { padding-left: 32px; }
.searchbox:before { content: "⌕"; position: absolute; left: 11px; bottom: 6px; color: #94a3b8; font-size: 20px; }
.reset {
    min-height: 37px; padding: 8px 12px; border: 1px solid var(--accent); border-radius: 8px;
    color: #0f172a; background: linear-gradient(90deg, var(--accent), var(--accent2)); cursor: pointer; font-size: 10px; font-weight: 750;
}
.reset:hover { filter: brightness(1.08); }
.display-row {
    display: flex; align-items: center; justify-content: space-between; gap: 18px;
    padding: 9px 12px; margin-bottom: 8px; border: 1px solid var(--line);
    border-radius: 11px; background: var(--panel);
}
.temperature { display: flex; flex: 1; flex-direction: column; gap: 5px; min-width: 260px; }
.temperature label { color: #94a3b8; font-size: 10px; font-weight: 750; }
.temperature-controls { display: grid; grid-template-columns: 32px 42px minmax(80px, 1fr) 32px 52px; align-items: center; gap: 7px; }
.temperature-controls input { width: 100%; accent-color: var(--accent2); }
.temperature-bound { color: #94a3b8; font-size: 9px; white-space: nowrap; }
.temp-step {
    width: 32px; height: 30px; padding: 0; border: 1px solid #6757a7; border-radius: 6px;
    color: #f5f3ff; background: #37306b; cursor: pointer; font-size: 18px; font-weight: 800; line-height: 1;
}
.temp-step:hover { background: #4a4084; }
.color-control { display: flex; align-items: center; gap: 8px; }
.color-control label { color: #94a3b8; font-size: 10px; white-space: nowrap; }
.color-control select { min-height: 32px; padding: 5px 8px; border: 1px solid #334155; border-radius: 7px; background: #0f172a; color: var(--ink); font-size: 10px; }
.resultline { display: flex; justify-content: space-between; align-items: center; gap: 12px; min-height: 25px; margin: 0 3px 7px; }
.resultcount { color: #94a3b8; font-size: 10px; }
.resultcount strong { color: #f8fafc; }
.hint { color: #64748b; font-size: 9px; text-align: right; }
.tableframe { overflow-x: auto; padding: 12px; border: 1px solid #1f2d4d; border-radius: 14px; background: linear-gradient(145deg, #111c33, #0f172a); box-shadow: 0 8px 22px #02061744; }
.tablegrid { display: grid; grid-template-columns: 31px repeat(18, minmax(48px, 1fr)); gap: 4px; min-width: 960px; }
.axis { display: flex; align-items: center; justify-content: center; color: #94a3b8; font-size: 9px; }
.group-axis { min-height: 20px; }
.element {
    --tile: #7d8994; position: relative; min-width: 0; min-height: 70px; padding: 5px 4px;
    overflow: hidden; text-align: left; color: #253247; cursor: pointer;
    border: 1px solid color-mix(in srgb, var(--tile) 55%, #d7e0ea);
    border-radius: 8px; background: color-mix(in srgb, var(--tile) 25%, #ffffff);
    transition: transform .14s ease, border-color .14s ease, opacity .14s ease, box-shadow .14s ease;
}
.element.phase-colored {
    color: var(--tile-text);
    background: var(--tile);
    border-color: color-mix(in srgb, var(--tile) 78%, #0f172a);
}
.element.family-colored, .element.block-colored {
    color: #0f172a;
    background: var(--tile);
    border-color: color-mix(in srgb, var(--tile) 78%, #0f172a);
}
.element:hover { z-index: 2; transform: translateY(-2px); border-color: color-mix(in srgb, var(--tile) 80%, #526986); background: color-mix(in srgb, var(--tile) 38%, #ffffff); }
.element.phase-colored:hover { background: color-mix(in srgb, var(--tile) 90%, #ffffff); }
.element.family-colored:hover, .element.block-colored:hover { background: var(--tile); }
.element:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
.element.selected { z-index: 1; border-color: #fff; box-shadow: 0 0 0 2px var(--accent), 0 2px 10px #02061766; }
.element.dimmed { opacity: .24; filter: grayscale(.65); }
.atomic-no { color: #596b81; font-size: 8px; line-height: 1; }
.element.phase-colored .atomic-no,
.element.phase-colored .element-name,
.element.phase-colored .mass-mini { color: var(--tile-muted); }
.element.family-colored .atomic-no,
.element.family-colored .element-name,
.element.family-colored .mass-mini { color: #253247; }
.symbol { display: block; margin: 3px 0 1px; font-size: 20px; font-weight: 850; line-height: 1; }
.element-name { display: block; overflow: hidden; color: #43546a; font-size: 8px; text-overflow: ellipsis; white-space: nowrap; }
.mass-mini { display: block; margin-top: 3px; color: #718198; font-size: 7px; }
.placeholder {
    display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 70px;
    border: 1px dashed #334155; border-radius: 8px; color: #94a3b8; background: #0f172a;
    text-align: center; font-size: 8px; line-height: 1.35;
}
.placeholder b { color: #e2e8f0; font-size: 10px; }
.series { margin-top: 12px; }
.series-title { margin: 0 0 6px 2px; color: #a8b8d6; font-size: 9px; font-weight: 850; letter-spacing: .1em; }
.seriesgrid { display: grid; grid-template-columns: repeat(15, minmax(48px, 1fr)); gap: 4px; min-width: 780px; }
.seriesrow { overflow-x: auto; }
.table-note { margin: 10px 2px 0; color: #94a3b8; font-size: 9px; }
.legend { display: flex; flex-wrap: wrap; gap: 7px 13px; margin: 11px 3px 0; }
.legend-item { display: flex; align-items: center; gap: 5px; color: #cbd5e1; font-size: 9px; }
.swatch { width: 9px; height: 9px; border-radius: 3px; }
.phase-panel {
    display: flex; align-items: center; justify-content: space-between; gap: 16px;
    padding: 11px 13px; margin-bottom: 12px; border: 1px solid #1f2d4d;
    border-radius: 10px; background: #0f172a;
}
.phase-panel .legend { flex: 1; gap: 9px 15px; margin: 0; }
.phase-panel .legend-item { color: #cbd5e1; font-size: 11px; }
.phase-panel .swatch { width: 21px; height: 21px; border: 1px solid #ffffff35; border-radius: 2px; }
.phase-summary { display: flex; flex: 0 0 auto; align-items: center; gap: 15px; }
.phase-value { min-width: 105px; text-align: center; }
.phase-value strong { display: block; color: #f8fafc; font-size: clamp(20px, 2.5vw, 29px); line-height: 1.1; }
.phase-value span { color: var(--accent2); font-size: 12px; font-weight: 750; }
.phase-divider { width: 1px; align-self: stretch; background: #334155; }
.phase-note { margin: 0 2px 8px; color: #94a3b8; font-size: 9px; }
.detail {
    --detail: #7d8994; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 2fr);
    gap: 16px; margin-top: 13px; padding: 16px; border: 1px solid #1f2d4d;
    border-radius: 15px; background: radial-gradient(ellipse at 0% 0%, color-mix(in srgb, var(--detail) 16%, transparent), transparent 48%), #111c33;
    box-shadow: 0 8px 22px #02061744;
}
.detail-empty { display: block; padding: 18px; text-align: center; color: #94a3b8; }
.identity { display: flex; gap: 13px; align-items: flex-start; }
.big-symbol {
    display: flex; flex: 0 0 84px; flex-direction: column; align-items: center; justify-content: center;
    min-height: 92px; border: 1px solid color-mix(in srgb, var(--detail) 65%, #1f2d4d); border-radius: 12px;
    color: #0f172a; background: color-mix(in srgb, var(--detail) 28%, #ffffff);
}
.big-symbol strong { font-size: 36px; line-height: 1; }
.big-symbol span { color: #475569; font-size: 9px; }
.identity h2 { margin: 1px 0 3px; font-size: 22px; line-height: 1.2; }
.identity p { margin: 0; color: #a8b8d6; font-size: 10px; }
.badges { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 8px; }
.badge { padding: 4px 7px; border: 1px solid #3b4567; border-radius: 99px; color: #ddd6fe; background: #242044; font-size: 8px; }
.detail-right { min-width: 0; }
.detail-section + .detail-section { margin-top: 12px; }
.section-title { margin-bottom: 6px; color: #c4b5fd; font-size: 9px; font-weight: 850; letter-spacing: .11em; text-transform: uppercase; }
.facts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; }
.fact { min-width: 0; padding: 8px; border: 1px solid #1f2d4d; border-radius: 8px; background: #0f172a; }
.fact-label { color: #94a3b8; font-size: 8px; }
.fact-value { margin-top: 3px; color: #f1f5f9; font-size: 10px; font-weight: 750; overflow-wrap: anywhere; }
.fact-note { margin-top: 3px; color: #7f91ab; font-size: 8px; }
.uses { padding: 9px 10px; border: 1px solid #1f2d4d; border-radius: 8px; color: #cbd5e1; background: #0f172a; font-size: 10px; }
.data-note { margin-top: 11px; padding: 9px 10px; border-left: 2px solid var(--accent2); color: #cbd5e1; background: #111c33; font-size: 9px; }
.empty { margin-top: 12px; padding: 22px; border: 1px dashed #334155; border-radius: 12px; color: #94a3b8; text-align: center; }
@media (max-width: 850px) {
    .intro { align-items: flex-start; flex-direction: column; }
    .toolbar { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .searchbox { grid-column: 1 / -1; }
    .detail { grid-template-columns: 1fr; }
    .phase-panel { align-items: stretch; flex-direction: column; }
    .phase-summary { justify-content: center; padding-top: 9px; border-top: 1px solid #1f2d4d; }
}
@media (max-width: 500px) {
    .intro { padding: 16px; }
    .stats { width: 100%; }
    .stat { flex: 1; min-width: 0; }
    .toolbar { grid-template-columns: 1fr 1fr; }
    .reset { align-self: end; }
    .display-row { align-items: flex-start; flex-direction: column; gap: 9px; }
    .temperature { width: 100%; min-width: 0; }
    .temperature-controls { grid-template-columns: 30px 34px minmax(40px, 1fr) 30px 45px; gap: 4px; }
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
            <div class="temperature-controls">
                <button class="temp-step" id="temperature-down" type="button" aria-label="Decrease temperature by 100 kelvin">−</button>
                <span class="temperature-bound">0 K</span>
                <input id="temperature" type="range" min="0" max="6000" step="1" value="298" aria-label="Temperature in kelvin">
                <button class="temp-step" id="temperature-up" type="button" aria-label="Increase temperature by 100 kelvin">+</button>
                <span class="temperature-bound">6000 K</span>
            </div>
        </div>
        <div class="color-control">
            <label for="color-mode">Tile colors</label>
            <select id="color-mode">
                <option value="family">Element family</option>
                <option value="phase">Phase at temperature</option>
                <option value="block">Electron block</option>
            </select>
        </div>
    </section>

    <div class="resultline">
        <div class="resultcount" id="result-count" aria-live="polite"></div>
        <div class="hint">Select a tile to open its element card</div>
    </div>

    <section class="tableframe" aria-label="Interactive periodic table">
        <div class="phase-panel" aria-label="Temperature and phase legend">
            <div class="legend" id="legend"></div>
            <div class="phase-summary">
                <div class="phase-value"><strong id="kelvin-display">298</strong><span>Kelvin</span></div>
                <div class="phase-divider"></div>
                <div class="phase-value"><strong id="celsius-display">25°</strong><span>Celsius</span></div>
            </div>
        </div>
        <p class="phase-note" id="phase-note"></p>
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
const PHASE_COLORS = {
    Solid: "#78b1c9",
    Liquid: "#24658a",
    Gas: "#7cae36",
    Unknown: "#878e98"
};
const PHASE_TEXT = {
    Solid: ["#173346", "#27495b"],
    Liquid: ["#f8fafc", "#dbeafe"],
    Gas: ["#223416", "#344a20"],
    Unknown: ["#18212b", "#2b3541"]
};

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
    setTileColor(button, element);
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
    const mode = document.getElementById("color-mode").value;
    if (mode === "phase") {
        const temperature = Number(document.getElementById("temperature").value);
        const phase = stateAt(element, temperature);
        return PHASE_COLORS[phase] || PHASE_COLORS.Unknown;
    }
    return mode === "block"
        ? BLOCK_COLORS[element.block] || "#7d8994"
        : element.color || "#7d8994";
}

function setTileColor(button, element) {
    const mode = document.getElementById("color-mode").value;
    const phaseMode = mode === "phase";
    button.classList.toggle("phase-colored", phaseMode);
    button.classList.toggle("family-colored", mode === "family");
    button.classList.toggle("block-colored", mode === "block");
    button.style.setProperty("--tile", tileColor(element));
    if (phaseMode) {
        const temperature = Number(document.getElementById("temperature").value);
        const phase = stateAt(element, temperature);
        const [text, muted] = PHASE_TEXT[phase] || PHASE_TEXT.Unknown;
        button.style.setProperty("--tile-text", text);
        button.style.setProperty("--tile-muted", muted);
    }
}

function renderLegend() {
    const legend = document.getElementById("legend");
    legend.replaceChildren();
    const mode = document.getElementById("color-mode").value;
    const entries = mode === "phase"
        ? [["Solid", PHASE_COLORS.Solid], ["Liquid", PHASE_COLORS.Liquid], ["Gas", PHASE_COLORS.Gas], ["Unknown / not established", PHASE_COLORS.Unknown]]
        : mode === "block"
            ? [["S-block", BLOCK_COLORS.s], ["P-block", BLOCK_COLORS.p], ["D-block", BLOCK_COLORS.d], ["F-block", BLOCK_COLORS.f]]
            : Object.entries(COLORS);
    document.getElementById("phase-note").textContent = mode === "phase"
        ? "Gray tiles indicate phase data that is unknown or not established at the selected temperature."
        : "";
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
        setTileColor(button, element);
        button.setAttribute("aria-pressed", String(number === selected));
    });
    const count = document.getElementById("result-count");
    count.replaceChildren();
    const strong = document.createElement("strong");
    strong.textContent = String(results.length);
    count.append(strong, document.createTextNode(` of ${DATA.length} elements match`));
    const temperature = filter.temperature;
    document.getElementById("kelvin-display").textContent = String(temperature);
    document.getElementById("celsius-display").textContent =
        `${Math.round(temperature - 273.15)}°`;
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
function adjustTemperature(amount) {
    const control = document.getElementById("temperature");
    control.value = String(Math.max(0, Math.min(6000, Number(control.value) + amount)));
    control.dispatchEvent(new Event("input", { bubbles: true }));
}
document.getElementById("temperature-down").addEventListener("click", () => adjustTemperature(-100));
document.getElementById("temperature-up").addEventListener("click", () => adjustTemperature(100));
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

components.html(HTML, height=1850, scrolling=True)
s components

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS, GROUP_FAMILIES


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
html,
body {
    margin: 0 !important;
    padding: 0 !important;
}

body {
    overflow-x: hidden;
}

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
    position: relative;
    top: 0;
    width: 100%;
    padding: 0 2px 20px;
    margin: 0;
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

# Restore vertical space below the existing app navigation
st.space(100)

components.html(
    HTML,
    height=1850,
    scrolling=False
)
