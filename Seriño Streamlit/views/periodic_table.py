"""RSC-inspired interactive periodic table page for Streamlit."""

import json
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS

setup_page(
    "periodic_table",
    "Periodic Table",
    "Explore the elements and their place in the periodic table.",
    "⚛️",
)

# Embed only the element fields required by the browser-based table.
table_data = [
    {
        "number": e["number"],
        "symbol": e["symbol"],
        "name": e["name"],
        "mass": e["mass"],
        "category": e["category"],
        "group": e["group"],
        "period": e["period"],
        "block": e["block"],
        "row": e["table_row"],
        "col": e["table_col"],
        "color": e["color"],
        "metal": e["is_metal"],
    }
    for e in ELEMENTS
]

data_json = json.dumps(table_data, ensure_ascii=False).replace("</", "<\\/")
colors_json = json.dumps(CATEGORY_COLORS)

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
:root {
  color-scheme: dark;
  --bg: #101a24;
  --panel: #172632;
  --line: #304452;
  --muted: #a8bac6;
  --text: #eef5f8;
  --accent: #4eb8bd;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 8px 4px 18px;
  background: transparent;
  color: var(--text);
  font-family: Inter, Arial, sans-serif;
}
.shell { width: 100%; max-width: 1600px; margin: 0 auto; }
.intro {
  display:flex; align-items:center; justify-content:space-between;
  gap:12px; flex-wrap:wrap; margin:0 0 12px;
}
.intro h2 { font-size:20px; margin:0; font-weight:750; }
.intro p { color:var(--muted); font-size:12px; margin:4px 0 0; }
.controls {
  display:grid; grid-template-columns: minmax(180px,2fr) repeat(3,minmax(130px,1fr));
  gap:9px; padding:12px; margin-bottom:12px;
  background:var(--panel); border:1px solid var(--line); border-radius:12px;
}
.control label {
  display:block; color:var(--muted); font-size:10px; font-weight:700;
  text-transform:uppercase; letter-spacing:.07em; margin:0 0 5px;
}
.control input, .control select {
  width:100%; height:34px; border:1px solid #405665; border-radius:6px;
  background:#0f1c26; color:var(--text); padding:0 9px; outline:none;
}
.control input:focus, .control select:focus { border-color:var(--accent); }
.filterbar {
  display:flex; align-items:center; gap:6px; flex-wrap:wrap;
  padding:0 2px 10px;
}
.filter-label { color:var(--muted); font-size:10px; margin-right:3px; }
.chip {
  border:1px solid #405665; background:#172632; color:#dce8ed;
  padding:5px 9px; border-radius:5px; font-size:10px; cursor:pointer;
}
.chip.active { background:#1d5960; border-color:#56bdc1; color:white; }
.table-wrap {
  width:100%; overflow-x:auto; padding:8px;
  background:#13212b; border:1px solid var(--line); border-radius:12px;
}
.group-head, .periodic-grid {
  display:grid; grid-template-columns:repeat(18,minmax(0,1fr));
  gap:4px; min-width:700px;
}
.group-head { margin-bottom:4px; }
.group-head span {
  color:#91a6b3; text-align:center; font-size:9px; padding:2px 0 4px;
}
.periodic-grid { grid-template-rows:repeat(9, minmax(0,auto)); }
.cell {
  min-width:0; aspect-ratio: .88 / 1; border:1px solid var(--tile);
  border-radius:5px; background:color-mix(in srgb, var(--tile) 20%, #13212b);
  color:#f4f8fa; padding:3px 4px; position:relative; cursor:pointer;
  text-align:left; display:flex; flex-direction:column; justify-content:space-between;
  transition:background .12s, transform .12s, border-color .12s;
}
.cell:hover { background:color-mix(in srgb, var(--tile) 42%, #13212b); transform:translateY(-2px); }
.cell.selected { outline:2px solid #fff; outline-offset:1px; background:color-mix(in srgb, var(--tile) 48%, #13212b); }
.cell.dimmed { opacity:.16; filter:grayscale(.65); }
.atomic { font-size:clamp(7px,.62vw,10px); line-height:1; opacity:.9; }
.symbol { font-size:clamp(12px,1.25vw,20px); font-weight:800; line-height:1; text-align:center; margin:auto 0; }
.mass { font-size:clamp(6px,.55vw,9px); opacity:.8; text-align:center; white-space:nowrap; overflow:hidden; }
.empty { aspect-ratio:.88 / 1; }
.series-label {
  grid-column:1 / 4; color:#a9bbc5; font-size:9px; font-weight:700;
  letter-spacing:.08em; align-self:center; padding-left:3px;
}
.legend {
  display:flex; flex-wrap:wrap; gap:7px 13px; padding:11px 3px 2px;
}
.legend-item { display:flex; align-items:center; gap:5px; color:#c1cfd6; font-size:10px; }
.swatch { width:9px; height:9px; border-radius:2px; }
.details {
  margin-top:12px; padding:14px; background:var(--panel);
  border:1px solid var(--line); border-radius:12px;
  display:grid; grid-template-columns: minmax(130px,.8fr) 2fr; gap:14px;
}
.element-card {
  border:2px solid var(--tile); background:color-mix(in srgb, var(--tile) 20%, #172632);
  border-radius:9px; min-height:145px; padding:12px; display:flex;
  flex-direction:column; justify-content:space-between;
}
.detail-number { font-size:11px; color:#c4d1d8; }
.detail-symbol { font-size:48px; line-height:1; font-weight:800; text-align:center; }
.detail-name { text-align:center; font-size:16px; font-weight:750; }
.detail-category { text-align:center; font-size:10px; color:#c4d1d8; }
.detail-title { font-size:14px; font-weight:750; margin:1px 0 9px; }
.props { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:7px; }
.prop { background:#101d27; border:1px solid #2e4351; border-radius:7px; padding:9px; min-width:0; }
.prop small { display:block; color:#9fb1bc; font-size:9px; margin-bottom:5px; }
.prop strong { font-size:12px; overflow-wrap:anywhere; }
.note { color:#91a5b1; font-size:10px; margin:9px 2px 0; }
@media (max-width:850px) {
  .controls { grid-template-columns:repeat(2,minmax(0,1fr)); }
  .details { grid-template-columns:1fr; }
  .element-card { min-height:125px; }
  .detail-symbol { font-size:40px; }
}
@media (max-width:520px) {
  .controls { grid-template-columns:1fr 1fr; padding:9px; }
  .intro h2 { font-size:17px; }
  .props { grid-template-columns:repeat(2,minmax(0,1fr)); }
  .table-wrap { padding:5px; }
  .group-head, .periodic-grid { min-width:680px; }
}
</style>
</head>
<body>
<div class="shell">
  <div class="intro">
    <div>
      <h2>Periodic Table of Elements</h2>
      <p>Explore all 118 elements by classification, group, block and period.</p>
    </div>
    <div id="count" style="font-size:11px;color:#a8bac6">118 elements</div>
  </div>

  <div class="controls">
    <div class="control">
      <label for="search">Find an element</label>
      <input id="search" type="search" placeholder="Name, symbol or atomic number">
    </div>
    <div class="control">
      <label for="category">Classification</label>
      <select id="category"><option value="all">All classifications</option></select>
    </div>
    <div class="control">
      <label for="block">Block</label>
      <select id="block">
        <option value="all">All blocks</option><option>s</option><option>p</option><option>d</option><option>f</option>
      </select>
    </div>
    <div class="control">
      <label for="period">Period</label>
      <select id="period">
        <option value="all">All periods</option>
        <option value="1">1</option><option value="2">2</option><option value="3">3</option>
        <option value="4">4</option><option value="5">5</option><option value="6">6</option>
        <option value="7">7</option><option value="lanth">Lanthanides</option><option value="act">Actinides</option>
      </select>
    </div>
  </div>

  <div class="filterbar" id="groups">
    <span class="filter-label">GROUPS</span>
    <button class="chip active" data-group="all">All</button>
    <button class="chip" data-group="1">1</button><button class="chip" data-group="2">2</button>
    <button class="chip" data-group="3">3</button><button class="chip" data-group="4">4</button>
    <button class="chip" data-group="5">5</button><button class="chip" data-group="6">6</button>
    <button class="chip" data-group="7">7</button><button class="chip" data-group="8">8</button>
    <button class="chip" data-group="9">9</button><button class="chip" data-group="10">10</button>
    <button class="chip" data-group="11">11</button><button class="chip" data-group="12">12</button>
    <button class="chip" data-group="13">13</button><button class="chip" data-group="14">14</button>
    <button class="chip" data-group="15">15</button><button class="chip" data-group="16">16</button>
    <button class="chip" data-group="17">17</button><button class="chip" data-group="18">18</button>
    <button class="chip" id="clear">Clear filters</button>
  </div>

  <div class="table-wrap">
    <div class="group-head" id="group-head"></div>
    <div class="periodic-grid" id="table"></div>
    <div class="legend" id="legend"></div>
  </div>

  <div class="details" id="details"></div>
  <p class="note">Select an element to view its reference information. Atomic masses are standard abridged values; bracketed values indicate the mass number of a representative isotope for elements without a standard atomic weight.</p>
</div>

<script>
const ELEMENTS = __DATA__;
const COLORS = __COLORS__;
let selected = 6;
let activeGroup = "all";

const $ = id => document.getElementById(id);
const categories = [...new Set(ELEMENTS.map(e => e.category))];

categories.forEach(name => {
  const option = document.createElement("option");
  option.value = name; option.textContent = name;
  $("category").appendChild(option);
});

for (let group=1; group<=18; group++) {
  const span=document.createElement("span");
  span.textContent=group; $("group-head").appendChild(span);
}

function createLegend() {
  $("legend").innerHTML = categories.map(name =>
    `<span class="legend-item"><i class="swatch" style="background:${COLORS[name]}"></i>${name}</span>`
  ).join("");
}

function matches(e) {
  const q=$("search").value.trim().toLowerCase();
  const category=$("category").value;
  const block=$("block").value;
  const period=$("period").value;
  if (q && !(e.name.toLowerCase().includes(q) || e.symbol.toLowerCase().includes(q) || String(e.number).includes(q))) return false;
  if (category!=="all" && e.category!==category) return false;
  if (block!=="all" && e.block!==block) return false;
  if (activeGroup!=="all" && String(e.group)!==activeGroup) return false;
  if (period==="lanth" && e.row!==8) return false;
  if (period==="act" && e.row!==9) return false;
  if (period!=="all" && period!=="lanth" && period!=="act" && String(e.period)!==period) return false;
  return true;
}

function renderTable() {
  const table=$("table");
  table.innerHTML="";
  const byPosition=new Map(ELEMENTS.map(e=>[`${e.row}-${e.col}`,e]));
  const visible=ELEMENTS.filter(matches);
  $("count").textContent=`${visible.length} of 118 elements`;
  for (let row=1; row<=9; row++) {
    for (let col=1; col<=18; col++) {
      const e=byPosition.get(`${row}-${col}`);
      if (!e) {
        const empty=document.createElement("div");
        empty.className="empty";
        table.appendChild(empty);
        continue;
      }
      const tile=document.createElement("button");
      tile.type="button";
      tile.className="cell";
      tile.style.setProperty("--tile",e.color);
      if (!matches(e)) tile.classList.add("dimmed");
      if (e.number===selected) tile.classList.add("selected");
      tile.title=`${e.name} (${e.symbol}) · Atomic number ${e.number}`;
      tile.innerHTML=`<span class="atomic">${e.number}</span><span class="symbol">${e.symbol}</span><span class="mass">${Number(e.mass).toFixed(e.mass<10?3:2)}</span>`;
      tile.addEventListener("click",()=>{selected=e.number;renderTable();renderDetails();});
      table.appendChild(tile);
    }
  }
}

function renderDetails() {
  const e=ELEMENTS.find(x=>x.number===selected) || ELEMENTS[0];
  $("details").innerHTML=`
    <div class="element-card" style="--tile:${e.color}">
      <div class="detail-number">${e.number}</div>
      <div class="detail-symbol">${e.symbol}</div>
      <div class="detail-name">${e.name}</div>
      <div class="detail-category">${e.category}</div>
    </div>
    <div>
      <div class="detail-title">Element information</div>
      <div class="props">
        <div class="prop"><small>Atomic number</small><strong>${e.number}</strong></div>
        <div class="prop"><small>Relative atomic mass</small><strong>${e.mass} u</strong></div>
        <div class="prop"><small>Group</small><strong>${e.group}</strong></div>
        <div class="prop"><small>Period</small><strong>${e.period}</strong></div>
        <div class="prop"><small>Block</small><strong>${e.block.toUpperCase()}</strong></div>
        <div class="prop"><small>Classification</small><strong>${e.category}</strong></div>
      </div>
    </div>`;
}

["search","category","block","period"].forEach(id => $(id).addEventListener(id==="search"?"input":"change",renderTable));
$("groups").addEventListener("click",event=>{
  const button=event.target.closest("[data-group]");
  if (!button) return;
  activeGroup=button.dataset.group;
  document.querySelectorAll("[data-group]").forEach(b=>b.classList.toggle("active",b===button));
  renderTable();
});
$("clear").addEventListener("click",()=>{
  $("search").value=""; $("category").value="all"; $("block").value="all"; $("period").value="all";
  activeGroup="all";
  document.querySelectorAll("[data-group]").forEach(b=>b.classList.toggle("active",b.dataset.group==="all"));
  renderTable();
});
createLegend();
renderTable();
renderDetails();
</script>
</body>
</html>
"""

HTML = HTML.replace("__DATA__", data_json).replace("__COLORS__", colors_json)
components.html(
    HTML,
    height=1050,
    scrolling=False,
)
