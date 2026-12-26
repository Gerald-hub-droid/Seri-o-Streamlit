"""Interactive periodic table — table layout only."""

import json
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page
from core.element_data import ELEMENTS, CATEGORY_COLORS

setup_page(
    "periodic_table",
    "Periodic Table",
    "",
    "⚛️",
    header=False,
)

# The browser receives only the data needed to draw the element cells.
table_data = [
    {
        "number": e["number"],
        "symbol": e["symbol"],
        "name": e["name"],
        "mass": e["mass"],
        "category": e["category"],
        "row": e["table_row"],
        "col": e["table_col"],
        "color": e["color"],
    }
    for e in ELEMENTS
]

DATA = json.dumps(table_data, ensure_ascii=False).replace("</", "<\\/")
COLORS = json.dumps(CATEGORY_COLORS)

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
:root { color-scheme: dark; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; width: 100%; background: transparent; }
body { color: #edf4f8; font-family: Inter, Arial, sans-serif; }
.table-shell { width: 100%; max-width: 1700px; margin: 0 auto; overflow-x: auto; padding: 5px 3px 10px; }
.periodic { min-width: 850px; }
.grid-row {
  display: grid;
  grid-template-columns: 22px repeat(18, minmax(0, 1fr));
  gap: 4px;
  align-items: stretch;
}
.group-row { margin-bottom: 4px; }
.group-number, .period-number {
  display: flex; align-items: center; justify-content: center;
  color: #9aabb7; font-size: 10px; font-weight: 600;
}
.group-number { min-height: 16px; }
.period-number { align-self: center; }
.element {
  --tile: #78909c;
  position: relative; min-width: 0; min-height: 70px;
  padding: 4px 3px 3px; border: 1px solid var(--tile);
  border-radius: 4px; background: color-mix(in srgb, var(--tile) 22%, #14212b);
  color: #f4f8fb; cursor: pointer; text-align: center;
  display: flex; flex-direction: column; align-items: center; justify-content: space-between;
  transition: background .12s ease, transform .12s ease, border-color .12s ease;
}
.element:hover { background: color-mix(in srgb, var(--tile) 43%, #14212b); transform: translateY(-2px); z-index: 2; }
.element.selected { outline: 2px solid #fff; outline-offset: 1px; background: color-mix(in srgb, var(--tile) 48%, #14212b); }
.atomic-number { align-self: flex-start; font-size: clamp(8px, .62vw, 10px); line-height: 1; color: #dbe5eb; }
.symbol { font-size: clamp(15px, 1.35vw, 22px); line-height: 1; font-weight: 800; margin: auto 0 2px; }
.element-name { width: 100%; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; font-size: clamp(6px, .56vw, 9px); color: #dce6eb; }
.atomic-mass { font-size: clamp(6px, .53vw, 8px); color: #aebdc6; white-space: nowrap; }
.empty { min-height: 70px; }
.placeholder {
  min-height: 70px; border: 1px dashed #607583; border-radius: 4px;
  color: #b5c3cb; background: #172630; display: flex; flex-direction: column;
  justify-content: center; align-items: center; text-align: center;
  font-size: 10px; line-height: 1.35; padding: 3px;
}
.placeholder strong { font-size: 12px; color: #e5edf1; }
.f-block { margin-top: 7px; }
.f-label {
  display: flex; align-items: center; justify-content: flex-end;
  color: #aebdc6; font-size: 9px; letter-spacing: .03em;
  padding-right: 5px; white-space: nowrap;
}
@media (max-width: 1000px) {
  .periodic { min-width: 850px; }
  .element, .empty, .placeholder { min-height: 66px; }
}
</style>
</head>
<body>
<div class="table-shell">
  <div class="periodic">
    <div class="grid-row group-row" id="groups"></div>
    <div id="main-table"></div>
    <div class="f-block" id="lanthanides"></div>
    <div class="f-block" id="actinides"></div>
  </div>
</div>
<script>
const ELEMENTS = __DATA__;
const COLORS = __COLORS__;
let selected = 6;
const byPosition = new Map(ELEMENTS.map(e => [`${e.row}-${e.col}`, e]));

function createElement(e) {
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'element' + (e.number === selected ? ' selected' : '');
  button.style.setProperty('--tile', e.color || COLORS[e.category] || '#78909c');
  button.title = `${e.number} · ${e.name} · ${e.mass} u`;
  const mass = Number(e.mass);
  const massText = Number.isFinite(mass) ? mass.toFixed(mass < 10 ? 3 : 2) : e.mass;
  button.innerHTML = `<span class="atomic-number">${e.number}</span><span class="symbol">${e.symbol}</span><span class="element-name">${e.name}</span><span class="atomic-mass">${massText}</span>`;
  button.addEventListener('click', () => {
    selected = e.number;
    document.querySelectorAll('.element.selected').forEach(el => el.classList.remove('selected'));
    button.classList.add('selected');
  });
  return button;
}

function createGroupHeader() {
  const header = document.getElementById('groups');
  header.innerHTML = '<span></span>';
  for (let group = 1; group <= 18; group++) {
    const label = document.createElement('span');
    label.className = 'group-number';
    label.textContent = group;
    header.appendChild(label);
  }
}

function createMainRows() {
  const root = document.getElementById('main-table');
  root.innerHTML = '';
  for (let period = 1; period <= 7; period++) {
    const row = document.createElement('div');
    row.className = 'grid-row';
    const periodLabel = document.createElement('span');
    periodLabel.className = 'period-number';
    periodLabel.textContent = period;
    row.appendChild(periodLabel);

    for (let group = 1; group <= 18; group++) {
      // Ptable-style markers indicate where the detached f-block rows belong.
      if (group === 3 && period === 6) {
        const marker = document.createElement('div');
        marker.className = 'placeholder';
        marker.innerHTML = '<strong>57–71</strong><span>Lanthanoids</span>';
        row.appendChild(marker);
        continue;
      }
      if (group === 3 && period === 7) {
        const marker = document.createElement('div');
        marker.className = 'placeholder';
        marker.innerHTML = '<strong>89–103</strong><span>Actinoids</span>';
        row.appendChild(marker);
        continue;
      }
      const element = ELEMENTS.find(e => e.row === period && e.col === group);
      if (element) row.appendChild(createElement(element));
      else {
        const blank = document.createElement('div');
        blank.className = 'empty';
        row.appendChild(blank);
      }
    }
    root.appendChild(row);
  }
}

function createFBlock(targetId, rowNumber, label) {
  const root = document.getElementById(targetId);
  const row = document.createElement('div');
  row.className = 'grid-row';
  const labelCell = document.createElement('span');
  labelCell.className = 'f-label';
  labelCell.textContent = label;
  row.appendChild(labelCell);
  for (let col = 1; col <= 18; col++) {
    const element = byPosition.get(`${rowNumber}-${col}`);
    if (element) row.appendChild(createElement(element));
    else {
      const blank = document.createElement('div');
      blank.className = 'empty';
      row.appendChild(blank);
    }
  }
  root.appendChild(row);
}

createGroupHeader();
createMainRows();
createFBlock('lanthanides', 8, 'Lanthanides');
createFBlock('actinides', 9, 'Actinides');
</script>
</body>
</html>"""

HTML = HTML.replace("__DATA__", DATA).replace("__COLORS__", COLORS)
components.html(HTML, height=790, scrolling=False)
