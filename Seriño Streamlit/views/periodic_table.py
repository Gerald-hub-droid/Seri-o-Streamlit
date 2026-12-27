"""Periodic table view for the Seriño Streamlit Hub.

The layout follows https://periodic-table.rsc.org/ as-is — RSC's own grid (lanthanum and
actinium in group 3, two 14-wide series rows), tiles that carry only the symbol and the
atomic number, and an element page in the site's section order. Tile fills come from the
reference chart in ``element_data.CATEGORIES``; everything else — panels, dividers, pills,
tables, links — reads *this app's* theme from ``.streamlit/config.toml`` at runtime, so the
page tracks the Hub's dark blue palette without hard-coding it twice.

Compact by design: a one-line header, one control bar of dropdowns, the grid, then the
element card beside an electron-shell card, then five feature tabs.

Clicking a tile no longer navigates to a URL (which used to reload the whole app). The grid
is an inline ``st.components.v2`` component: the click comes back to Python as a trigger
value and Streamlit re-runs the script in place. If the deployed Streamlit has no
``components.v2``, the same grid is drawn as HTML, tiles stay non-navigating, and the "Jump
to element" dropdown drives the selection instead.

``element_data`` is imported by module name so this file works as ``views/periodic_table.py``
inside the app (``core.element_data``), when Streamlit runs it directly, or on its own.

Public API
----------
``main()``                    page entry point
``render_periodic_table()``   grid + legend only
``periodic_table_css()``      the page CSS, theme-resolved
``theme()``                   this app's resolved colours
``tile_style()``              the three gradients of one tile
``grid_payload()``            JSON-safe payload handed to the grid component
``filter_targets()``          numbers highlighted by the active filters
``shells_svg()``              Bohr-style diagram of one element's shells
``legend()``                  colour keys for the active scheme
"""

from __future__ import annotations

import csv
import importlib
import io
import math
import os
import sys
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


# -----------------------------------------------------------------------------------------
# Import element_data by module name: views/periodic_table.py sits beside core/
# -----------------------------------------------------------------------------------------
def _load_element_data():
    for name in ("core.element_data", "element_data"):
        try:
            return importlib.import_module(name)
        except ImportError:
            continue
    here = os.path.dirname(os.path.abspath(__file__))
    for parent in (os.path.dirname(here), here):
        if parent not in sys.path:
            sys.path.insert(0, parent)
    try:
        return importlib.import_module("core.element_data")
    except ImportError:
        return importlib.import_module("element_data")


ed = _load_element_data()

try:  # normal case: running inside the app, which has already configured the page
    import streamlit as st
except ImportError:  # pragma: no cover
    raise SystemExit("This view needs Streamlit:  pip install streamlit")

#: the app's palette; st.get_option refills these from .streamlit/config.toml at runtime
APP_DEFAULTS = {
    "bg": "#0b1120",
    "panel": "#111c33",
    "card": "#09172b",
    "card2": "#102a49",
    "text": "#e2e8f0",
    "muted": "#94a3b8",
    "accent": "#3b82f6",
    "accent2": "#7dd3fc",
    "line": "rgba(96, 165, 250, .25)",
    "soft": "rgba(59, 130, 246, .12)",
}
FONTS = '-apple-system,"Inter","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif'
NONE = "— none —"

#: the colour modes offered in the control bar -> internal scheme names
COLOUR_MODES = {
    "Element class (chart)": "class",
    "RSC tile classes": "tile",
    "Phase at chosen temperature": "phase",
}
#: tile colours of the three phases: chart hues for solid/liquid, the app's cyan for gas
PHASE_COLOUR = {"Solid": "#6FB1B5", "Liquid": "#B991A2", "Gas": "#7DD3FC", "Unknown": "#94A3B8"}
#: element-page tabs, in the order periodic-table.rsc.org prints its sections
PAGE_TABS = (
    ("fact", "Fact box"),
    ("uses", "Uses & properties"),
    ("history", "History"),
    ("atomic", "Atomic data"),
    ("isotopes", "Oxidation states & isotopes"),
    ("risk", "Supply risk"),
    ("advanced", "Pressure & temperature – advanced"),
)
#: discovery buckets for the timeline tab
ERAS = (
    ("Known since antiquity", -100000, 1400),
    ("1400 – 1700", 1400, 1700),
    ("1700 – 1800", 1700, 1800),
    ("1800 – 1900", 1800, 1900),
    ("1900 – 1950", 1900, 1950),
    ("1950 – 2016 (last new element)", 1950, 2200),
)
#: fields lined up in the compare table
COMPARE_FIELDS = (
    ("number", "Atomic number"),
    ("mass", "Relative atomic mass"),
    ("category", "Element class"),
    ("group", "Group"),
    ("period", "Period"),
    ("block", "Block"),
    ("state", "State at 20 °C"),
    ("melting_point_c", "Melting point (°C)"),
    ("boiling_point_c", "Boiling point (°C)"),
    ("density", "Density (g cm⁻³)"),
    ("electronegativity", "Electronegativity"),
    ("atomic_radius", "Atomic radius (Å)"),
    ("covalent_radius", "Covalent radius (Å)"),
    ("electron_affinity", "Electron affinity"),
    ("oxidation_states", "Oxidation states"),
    ("crustal_abundance", "Crustal abundance (ppm)"),
    ("relative_supply_risk", "Relative supply risk"),
    ("specific_heat_capacity", "Specific heat capacity (J kg⁻¹ K⁻¹)"),
    ("discovery_year", "Discovered"),
)
#: fields listed in the "at a glance" card
GLANCE_FIELDS = (
    ("state", "State at 20 °C"),
    ("density", "Density (g cm⁻³)"),
    ("melting_point_c", "Melting point (°C)"),
    ("boiling_point_c", "Boiling point (°C)"),
    ("electronegativity", "Electronegativity"),
    ("atomic_radius", "Atomic radius (Å)"),
    ("covalent_radius", "Covalent radius (Å)"),
    ("electron_affinity", "Electron affinity"),
    ("oxidation_states", "Oxidation states"),
    ("key_isotopes", "Key isotopes"),
    ("crustal_abundance", "Crustal abundance (ppm)"),
    ("relative_supply_risk", "Relative supply risk"),
    ("discovery_year", "Discovered"),
    ("discovered_by", "Discovery credit"),
    ("cas_number", "CAS number"),
)
ORDERED_ELEMENTS: Tuple[Dict[str, Any], ...] = tuple(
    sorted(ed.ELEMENTS, key=lambda item: item["number"])
)
#: the site's eighteen group buttons, used for the column headers and their tooltips
GROUP_HEADS: Tuple[Dict[str, Any], ...] = tuple(
    {
        "n": entry["group"],
        "tip": "{} — {}".format(entry["title"], entry["description"].split(". ")[0].strip() + "."),
    }
    for entry in ed.GROUP_PANEL
)
#: the nine period buttons (seven periods plus the two series rows) by their label
PERIOD_BY_TITLE: Dict[str, Dict[str, Any]] = {entry["title"]: entry for entry in ed.PERIOD_PANEL}
#: classification / block dropdown values in the site's order
CLASSIFICATION_CHOICES: Tuple[str, ...] = tuple(
    entry["property"] for entry in ed.CLASSIFICATION_PANEL
)
BLOCK_CHOICES: Tuple[str, ...] = tuple(entry["block"] for entry in ed.BLOCK_PANEL)
PERIOD_CHOICES: Tuple[str, ...] = tuple(PERIOD_BY_TITLE)
#: short human labels for the fact box / at-a-glance rows
FIELD_LABELS: Dict[str, str] = {
    "group_label": "Group",
    "period": "Period",
    "block": "Block",
    "number": "Atomic number",
    "mass": "Relative atomic mass",
    "state": "State at 20 °C",
    "key_isotopes": "Key isotopes",
    "electron_configuration": "Electron configuration",
    "cas_number": "CAS number",
    "chemspider_id": "ChemSpider ID",
    "melting_point": "Melting point (°C)",
    "boiling_point": "Boiling point (°C)",
    "density": "Density (g cm⁻³)",
    "discovery_year": "Discovered",
    "discovered_by": "Discovery credit",
    "origin_of_name": "Name origin",
    "appearance": "Appearance",
    "history": "History",
}


def field_label(key: str) -> str:
    """A short label for a record field, as the site words it.

    >>> field_label("group_label"), field_label("crustal_abundance")
    ('Group', 'Crustal abundance')
    """
    if key in FIELD_LABELS:
        return FIELD_LABELS[key]
    return str(key).replace("_", " ").split("(")[0].strip().capitalize()


# -----------------------------------------------------------------------------------------
# theme, colours
# -----------------------------------------------------------------------------------------
def theme() -> Dict[str, str]:
    """This app's colours, read from the live Streamlit theme.

    ``st.get_option`` returns whatever ``.streamlit/config.toml`` sets (the Hub uses
    ``#0b1120`` / ``#111c33`` / ``#3b82f6``); missing values fall back to the same hexes so
    the page still looks right when the view is run on its own.
    """
    out = dict(APP_DEFAULTS)
    lookup = {
        "bg": "theme.backgroundColor",
        "panel": "theme.secondaryBackgroundColor",
        "text": "theme.textColor",
        "accent": "theme.primaryColor",
    }
    for key, option in lookup.items():
        try:
            value = st.get_option(option)
        except Exception:  # bare mode, or an older Streamlit without get_option
            value = None
        if isinstance(value, str) and value.strip().startswith("#"):
            out[key] = value.strip()
    if out["accent"].lower() in ("#000000", "#ffffff"):
        out["accent"] = APP_DEFAULTS["accent"]
    out["line"] = _alpha(out["accent"], 0.25)
    out["soft"] = _alpha(out["accent"], 0.12)
    out["accent2"] = mix(out["accent"], "#ffffff", 0.55)
    return out


def _alpha(colour: str, opacity: float) -> str:
    """`#rrggbb` -> `rgba(...)`; anything unparseable becomes a neutral border."""
    value = str(colour or "").strip().lstrip("#")
    if len(value) == 3:
        value = "".join(character * 2 for character in value)
    if len(value) != 6:
        return f"rgba(148, 163, 184, {opacity})"
    try:
        red, green, blue = (int(value[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError:
        return f"rgba(148, 163, 184, {opacity})"
    return f"rgba({red}, {green}, {blue}, {opacity})"


def mix(colour: str, other: str, weight: float) -> str:
    """Blend two hex colours, keeping `weight` of the first.

    >>> mix("#ffffff", "#000000", 0.5)
    '#808080'
    >>> mix("#6fb1b5", "#ffffff", 0.55)
    '#b0d4d6'
    """

    def triple(value: str) -> Tuple[int, int, int]:
        digits = str(value).lstrip("#")
        if len(digits) == 3:
            digits = "".join(character * 2 for character in digits)
        return (int(digits[0:2], 16), int(digits[2:4], 16), int(digits[4:6], 16))

    first, second = triple(colour), triple(other)
    return "#{:02x}{:02x}{:02x}".format(
        *(round(a * weight + b * (1 - weight)) for a, b in zip(first, second))
    )


def tile_style(element: Dict[str, Any], mode: str = "class", kelvin: float = 298.0) -> Dict[str, str]:
    """The three gradients of one tile, painted the way the site paints them.

    ``mode`` is 'class' (the chart's ten element classes), 'tile' (RSC's twelve tile
    classes, in the chart's colours) or 'phase' (solid / liquid / gas at `kelvin`).

    >>> tile_style(ed.find_element("H"))["--c"]
    '#D8858E'
    >>> tile_style(ed.find_element("Fe"))["--c"]
    '#6FB1B5'
    >>> tile_style(ed.find_element("Fe"), "tile")["--c"]
    '#6FB1B5'
    >>> tile_style(ed.find_element("Fe"), "phase", 1812)["--c"]
    '#B991A2'
    >>> tile_style(ed.find_element("Og"))["--dk"]
    '#5b5465'
    """
    if mode == "phase":
        colour = PHASE_COLOUR.get(ed.phase_at(element, kelvin) or "Unknown", PHASE_COLOUR["Unknown"])
    elif mode == "tile":
        tile = ed.tile_class_of(element)
        colour = str(tile["colour"]) if tile else str(ed.colour_of("Unknown"))
    else:
        colour = str(ed.colour_of(element.get("category_key") or "Unknown"))
    return {
        "--c": colour,
        "--lt": mix(colour, "#ffffff", 0.55),
        "--dk": mix(colour, "#000000", 0.55),
    }


def colour_mode(picks: Dict[str, Any]) -> str:
    return COLOUR_MODES.get(str(picks.get("colour", "Element class (chart)")), "class")


def legend(mode: str) -> List[Tuple[str, str]]:
    """Colour keys for the active scheme.

    >>> len(legend("class")), len(legend("tile")), len(legend("phase"))
    (10, 12, 4)
    >>> legend("phase")[0]
    ('Solid', '#6FB1B5')
    """
    if mode == "phase":
        return [
            ("Solid", PHASE_COLOUR["Solid"]),
            ("Liquid", PHASE_COLOUR["Liquid"]),
            ("Gas", PHASE_COLOUR["Gas"]),
            ("No melting point published", PHASE_COLOUR["Unknown"]),
        ]
    if mode == "tile":
        return [(str(tile["label"]), str(tile["colour"])) for tile in ed.TILE_CLASSES]
    return [(str(info["label"]), str(info["colour"])) for info in ed.CATEGORIES.values()]


# -----------------------------------------------------------------------------------------
# which elements stay bright
# -----------------------------------------------------------------------------------------
def filter_targets(picks: Dict[str, Any]) -> Optional[set]:
    """Atomic numbers kept bright by the active dropdowns; None when nothing is picked.

    >>> sorted(filter_targets({"group": "17"}))
    [9, 17, 35, 53, 85, 117]
    >>> sorted(filter_targets({"classification": "metalloid"}))
    [5, 14, 32, 33, 51, 52]
    >>> sorted(filter_targets({"group": "17", "block": "p"})) == [9, 17, 35, 53, 85, 117]
    True
    >>> sorted(filter_targets({"period": "Lanthanides"})) == list(range(57, 72))
    True
    >>> sorted(filter_targets({"block": "d"}))[:3]
    [21, 22, 23]
    >>> filter_targets({}) is None
    True
    """
    sets: List[List[int]] = []
    choice = str(picks.get("classification", NONE))
    if choice in ed.CLASSIFICATION_PANEL_BY_PROPERTY:
        sets.append(list(ed.CLASSIFICATION_PANEL_BY_PROPERTY[choice]["elements"]))
    choice = str(picks.get("block", NONE))
    if choice in ed.BLOCK_PANEL_BY_BLOCK:
        sets.append(list(ed.BLOCK_PANEL_BY_BLOCK[choice]["elements"]))
    choice = str(picks.get("period", NONE))
    if choice in PERIOD_BY_TITLE:
        sets.append(list(PERIOD_BY_TITLE[choice]["elements"]))
    group = str(picks.get("group", NONE))
    if group.isdigit():
        entry = ed.GROUP_PANEL_BY_GROUP.get(int(group))
        if entry:
            sets.append(list(entry["elements"]))

    numbers: Optional[set] = None
    for picked in sets:
        numbers = set(picked) if numbers is None else numbers & set(picked)

    needle = str(picks.get("search") or "").strip().lower()
    if needle:
        matches = {element["number"] for element in ed.search_elements(needle)}
        matches |= {
            element["number"]
            for element in ed.ELEMENTS
            if needle in str(element["name"]).lower()
            or needle == str(element["symbol"]).lower()
            or needle == str(element["number"])
        }
        numbers = matches if numbers is None else numbers & matches
    return numbers


def grid_payload(picks: Dict[str, Any]) -> Dict[str, Any]:
    """JSON-safe description of the grid, consumed by the component's JavaScript."""
    mode = colour_mode(picks)
    kelvin = float(picks.get("temperature", 298.0))
    bright = filter_targets(picks)
    selected = int(picks.get("selected", 26))
    rows: List[Dict[str, Any]] = []
    for index, layout_row in enumerate(ed.LAYOUT):
        cells: List[Optional[Dict[str, Any]]] = []
        for number in layout_row:
            if number is None:
                cells.append(None)
                continue
            element = ed.BY_NUMBER[number]
            style = tile_style(element, mode, kelvin)
            cells.append(
                {
                    "z": number,
                    "sym": element["symbol"],
                    "name": element["name"],
                    "tip": "{} · {} · {} · {}".format(
                        element["name"],
                        number,
                        element["mass"] or "? u",
                        ed.phase_at(element, kelvin) or element["state"] or "state not stated",
                    ),
                    "c": style["--c"],
                    "lt": style["--lt"],
                    "dk": style["--dk"],
                    "dim": bool(bright is not None and number not in bright),
                    "sel": number == selected,
                }
            )
        rows.append({"gap": bool(index == 7), "cells": cells})
    return {
        "rows": rows,
        "heads": [{"n": head["n"], "tip": head["tip"]} for head in GROUP_HEADS],
        "selected": selected,
    }


# -----------------------------------------------------------------------------------------
# the grid: inline component, so a click re-runs the script instead of reloading the page
# -----------------------------------------------------------------------------------------
_GRID_CSS = """
.ptx-wrap { font-family: @@FONTS@@; color: @@TEXT@@; }
.ptx-head, .ptx-row { display: grid; grid-template-columns: repeat(18, minmax(0, 1fr)); gap: 2px; }
.ptx-head { margin-bottom: 1px; }
.ptx-row + .ptx-row { margin-top: 2px; }
.ptx-gap { height: 7px; }
.ptx-gnum { text-align: center; font-size: 9.5px; color: @@MUTED@@; }
.ptx-cell { aspect-ratio: 50 / 46; border-radius: 2px; position: relative; }
.ptx-cell.blank { background: transparent; }
.ptx-cell.tile { cursor: pointer; overflow: visible; border: 1px solid rgba(2, 6, 23, .55);
  background: linear-gradient(180deg, var(--lt) 0%, var(--c) 60%, var(--c) 82%, var(--dk) 100%);
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  transition: opacity .12s ease, transform .12s ease; }
.ptx-cell.tile:hover { transform: translateY(-1px); z-index: 5; }
.ptx-cell.tile:focus-visible { box-shadow: 0 0 0 2px @@ACCENT@@; z-index: 6; outline: none; }
.ptx-cell.tile.sel { box-shadow: 0 0 0 2px @@ACCENT@@, 0 0 12px rgba(59, 130, 246, .45); z-index: 4; }
.ptx-sym { font-size: 14px; font-weight: 700; line-height: 1.1; color: #0b1120; }
.ptx-no { position: absolute; left: 0; right: 0; bottom: 0; text-align: center;
  font-size: 8.5px; line-height: 1.3; color: #ffffff; }
.ptx-cell.tile.dim { opacity: .17; filter: grayscale(.65); }
.ptx-cell.tile.dim:hover, .ptx-cell.tile.dim.sel { opacity: 1; filter: none; }
.ptx-cell.tile.sel:hover { transform: none; }
.ptx-tipbox { position: fixed; z-index: 90; pointer-events: none; opacity: 0;
  transition: opacity .1s ease; min-width: 150px; max-width: 240px; padding: 5px 9px;
  border-radius: 8px; border: 1px solid @@LINE@@; background: @@PANEL@@; color: @@TEXT@@;
  box-shadow: 0 10px 24px rgba(2, 6, 23, .6); }
.ptx-tipbox.on { opacity: 1; }
.ptx-tipbox b { font-size: 11.5px; letter-spacing: .04em; text-transform: uppercase; }
.ptx-tipbox span { display: block; margin-top: 1px; font-size: 10.5px; color: @@MUTED@@; }
"""

_GRID_JS = """
export default function (component) {
  const { data, setTriggerValue, parentElement } = component;
  const DOT = ' \\u00b7 ';

  const wrap = document.createElement('div');
  wrap.className = 'ptx-wrap';
  const tip = document.createElement('div');
  tip.className = 'ptx-tipbox';
  tip.innerHTML = '<b></b><span></span>';
  wrap.appendChild(tip);

  const header = document.createElement('div');
  header.className = 'ptx-head';
  (data.heads || []).forEach((head) => {
    const cell = document.createElement('div');
    cell.className = 'ptx-gnum';
    cell.textContent = head.n;
    cell.title = head.tip;
    header.appendChild(cell);
  });
  wrap.appendChild(header);

  const pick = (node, z) => {
    wrap.querySelectorAll('.ptx-cell.sel').forEach((old) => old.classList.remove('sel'));
    node.classList.add('sel');
    setTriggerValue('picked', String(z));
  };

  (data.rows || []).forEach((row) => {
    if (row.gap) {
      const spacer = document.createElement('div');
      spacer.className = 'ptx-gap';
      wrap.appendChild(spacer);
    }
    const line = document.createElement('div');
    line.className = 'ptx-row';
    row.cells.forEach((cell) => {
      const node = document.createElement('div');
      if (!cell) {
        node.className = 'ptx-cell blank';
        line.appendChild(node);
        return;
      }
      node.className = 'ptx-cell tile' + (cell.dim ? ' dim' : '') + (cell.sel ? ' sel' : '');
      node.dataset.z = cell.z;
      node.setAttribute('tabindex', '0');
      node.setAttribute('role', 'button');
      node.setAttribute('aria-label', cell.name + ', atomic number ' + cell.z);
      node.style.setProperty('--c', cell.c);
      node.style.setProperty('--lt', cell.lt);
      node.style.setProperty('--dk', cell.dk);
      const sym = document.createElement('span');
      sym.className = 'ptx-sym';
      sym.textContent = cell.sym;
      const num = document.createElement('span');
      num.className = 'ptx-no';
      num.textContent = cell.z;
      node.appendChild(sym);
      node.appendChild(num);
      node.addEventListener('click', () => pick(node, cell.z));
      node.addEventListener('keydown', (event) => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          pick(node, cell.z);
        }
      });
      node.addEventListener('mouseenter', () => {
        const parts = String(cell.tip).split(DOT);
        tip.querySelector('b').textContent = (parts[0] || '').trim();
        tip.querySelector('span').textContent = parts.slice(1).map((p) => p.trim()).join(DOT);
        const box = node.getBoundingClientRect();
        tip.style.left = Math.max(4, box.left + box.width / 2 - 84) + 'px';
        tip.style.top = (box.bottom + 6) + 'px';
        tip.classList.add('on');
      });
      node.addEventListener('mouseleave', () => tip.classList.remove('on'));
      line.appendChild(node);
    });
    wrap.appendChild(line);
  });

  parentElement.appendChild(wrap);
  return () => tip.classList.remove('on');
}
"""

_PAGE_CSS = """
/* ---- my own markup, scoped to .ptx ---- */
.ptx h2 { font-size: 1.02rem; margin: 0; color: @@TEXT@@; }
.ptx h3 { font-size: .74rem; margin: .55rem 0 .3rem; text-transform: uppercase; letter-spacing: .07em;
  color: @@MUTED@@; font-weight: 700; }
.ptx .ptx-strip { display: flex; flex-wrap: wrap; align-items: baseline; gap: 7px; }
.ptx .ptx-badge { font-size: .66rem; padding: 2px 8px; border: 1px solid @@LINE@@; border-radius: 999px;
  color: @@TEXT@@; background: linear-gradient(120deg, @@CARD@@, @@CARD2@@); }
.ptx .ptx-src { color: @@MUTED@@; font-size: .68rem; }
.ptx .ptx-legend { display: flex; flex-wrap: wrap; gap: 3px 11px; }
.ptx .ptx-legend span { display: inline-flex; align-items: center; gap: 5px; font-size: .67rem; color: @@TEXT@@; }
.ptx .ptx-legend i { width: 11px; height: 11px; border-radius: 3px; border: 1px solid rgba(255, 255, 255, .32); }
.ptx .ptx-line { color: @@MUTED@@; font-size: .7rem; margin: .12rem 0; }
.ptx .ptx-facts { font-size: .72rem; border-collapse: collapse; width: 100%; }
.ptx .ptx-facts th, .ptx .ptx-facts td { text-align: left; padding: .16rem .45rem;
  border-bottom: 1px solid rgba(148, 163, 184, .13); vertical-align: top; }
.ptx .ptx-facts th { color: @@MUTED@@; font-weight: 600; }
.ptx .ptx-facts tbody tr:hover td, .ptx .ptx-facts tbody tr:hover th { background: @@SOFT@@; }
.ptx .ptx-hero { display: flex; align-items: center; gap: 12px; }
.ptx .ptx-chip { min-width: 58px; padding: 6px 4px 3px; border-radius: 4px; text-align: center;
  border: 1px solid rgba(2, 6, 23, .55);
  background: linear-gradient(180deg, var(--lt) 0%, var(--c) 60%, var(--c) 82%, var(--dk) 100%); }
.ptx .ptx-chip b { display: block; font-size: 1.15rem; line-height: 1.05; color: #0b1120; }
.ptx .ptx-chip i { display: block; font-style: normal; font-size: .66rem; color: #fff; }
.ptx .ptx-name { color: @@TEXT@@; font-size: .78rem; margin-top: 1px; }
.ptx .ptx-sub { color: @@MUTED@@; font-size: .69rem; }
.ptx .pill { display: inline-block; margin: 1px 3px 1px 0; padding: 1px 8px; border: 1px solid @@LINE@@;
  border-radius: 999px; font-size: .66rem; color: @@TEXT@@; background: @@SOFT@@; }
.ptx .ptx-note { color: @@MUTED@@; font-size: .67rem; font-style: italic; margin: .3rem 0 0; }
.ptx .ptx-missing { color: @@MUTED@@; font-style: italic; }
.ptx .ptx-bar { display: grid; grid-template-columns: minmax(70px, 24%) 1fr minmax(52px, 20%);
  align-items: center; gap: 8px; font-size: .7rem; margin-bottom: 3px; color: @@TEXT@@; }
.ptx .ptx-track { height: 8px; border-radius: 6px; background: rgba(2, 6, 23, .55);
  border: 1px solid @@LINE@@; overflow: hidden; }
.ptx .ptx-fill { height: 100%; background: linear-gradient(90deg, @@ACCENT@@, @@ACCENT2@@); }
.ptx .ptx-prose { font-size: .77rem; line-height: 1.42; color: @@TEXT@@; margin: .25rem 0; }
.ptx .ptx-aside { font-size: .69rem; color: @@MUTED@@; }
.ptx .ptx-fig { background: rgba(2, 6, 23, .4); border: 1px solid @@LINE@@; border-radius: 12px;
  padding: .35rem; margin: .1rem 0 .3rem; text-align: center; }
.ptx blockquote { font-size: .76rem; }
.ptx small { font-size: .68rem; }

/* ---- the app's widgets on this page only, scoped by their pt_ keys ---- */
.st-key-pt_bar label p, .st-key-pt_jump label p, .st-key-pt_bar .stNumberInput label p {
  font-size: .68rem !important; font-weight: 600; letter-spacing: .045em; text-transform: uppercase;
  color: @@MUTED@@; margin-bottom: .05rem; }
.st-key-pt_bar div[data-baseweb="select"] > div, .st-key-pt_jump div[data-baseweb="select"] > div {
  background-color: rgba(2, 6, 23, .55); border-color: @@LINE@@; border-radius: 9px;
  min-height: 30px; font-size: .77rem; padding-top: 0; padding-bottom: 0; }
.st-key-pt_bar .stTextInput div[data-baseweb="input"] > div { background: rgba(2, 6, 23, .55);
  border-color: @@LINE@@; border-radius: 9px; min-height: 30px; }
.st-key-pt_bar .stTextInput input { font-size: .77rem; padding-top: .1rem; padding-bottom: .1rem; }
.st-key-pt_bar .stSlider div[data-baseweb="slider"] > div { background-color: @@ACCENT@@; }
.st-key-pt_bar .stSlider { padding-top: 0; }
.st-key-pt_bar > div { gap: .45rem !important; }
.st-key-pt_bar [data-testid="stVerticalBlockBorderWrapper"] > div { padding: .45rem .7rem .1rem; }
.st-key-pt_card [data-testid="stVerticalBlockBorderWrapper"] > div { padding: .55rem .75rem; }
.st-key-pt_card [data-testid="stTabs"] button { padding: .28rem .62rem; font-size: .74rem; min-height: 0; }
.st-key-pt_card [data-testid="stTabs"] [data-baseweb="tab-list"] { gap: 1px; }
.st-key-pt_card [data-testid="stTabs"] [data-baseweb="tab-highlight"] { background-color: @@ACCENT@@; }
.st-key-pt_card [data-testid="stTabs"] [data-baseweb="tab"] p { font-size: .74rem; }
.st-key-pt_tab [data-testid="stTabs"] button { padding: .26rem .6rem; font-size: .74rem; min-height: 0; }
.st-key-pt_tab [data-testid="stTabs"] [data-baseweb="tab-highlight"] { background-color: @@ACCENT@@; }
.st-key-pt_clear button, .st-key-pt_export button { font-size: .73rem; padding: .18rem .6rem; min-height: 0;
  border-color: @@LINE@@; }
.ptx .stCaption, .ptx [data-testid="stCaptionContainer"] { font-size: .67rem; }
"""


def _resolve(tokens: str) -> str:
    """Fill `@@NAME@@` placeholders from the resolved theme (no f-strings in CSS)."""
    values = theme()
    for key, value in values.items():
        tokens = tokens.replace("@@" + key.upper() + "@@", value)
    return tokens.replace("@@FONTS@@", FONTS).replace("@@CARD@@", values["card"]).replace(
        "@@CARD2@@", values["card2"]
    )


def periodic_table_css() -> str:
    """The page CSS with this app's theme resolved in.

    >>> '.ptx-chip' in periodic_table_css() and '@@' not in periodic_table_css()
    True
    >>> '.ptx-cell.tile.sel' in grid_css() and '@@' not in grid_css()
    True
    """
    return _resolve(_PAGE_CSS)


def grid_css() -> str:
    """CSS for inside the grid component (its own shadow root)."""
    return _resolve(_GRID_CSS)


def supports_grid_component() -> bool:
    """Whether inline ``st.components.v2`` components exist in this Streamlit."""
    version = tuple(int(part) for part in str(st.__version__).split(".")[:2] if part.isdigit())
    return version >= (1, 68) and hasattr(getattr(st, "components", None), "v2") and bool(
        getattr(st.components.v2, "component", None)
    )


@st.cache_resource(show_spinner=False)
def grid_component():
    """Register the grid component once per session (duplicate names warn)."""
    return st.components.v2.component(
        "serino_periodic_grid", html="", css=grid_css(), js=_GRID_JS
    )


def render_grid_component(payload: Dict[str, Any]) -> Optional[int]:
    """Mount the grid; return the atomic number clicked in this run, or None."""
    mounted = grid_component()(
        data=payload,
        key="pt_grid",
        width="stretch",
        height="content",
        on_picked_change=lambda: None,
    )
    picked = getattr(mounted, "picked", None)
    try:
        return int(picked) if picked else None
    except (TypeError, ValueError):
        return None


def render_grid_static(payload: Dict[str, Any]) -> None:
    """Fallback grid: same look, no click channel — and no page reload either."""
    st.markdown(
        "<div class='ptx'><div class='ptx-line'>This Streamlit has no inline components, so the "
        "tiles are not clickable — use “Jump to element”. Nothing here navigates, so the app "
        "never reloads.</div></div>",
        unsafe_allow_html=True,
    )
    head = "".join(
        f"<div style='font-size:9.5px;color:#94a3b8;text-align:center'>{h['n']}</div>"
        for h in payload["heads"]
    )
    rows = []
    for row in payload["rows"]:
        cells = []
        for cell in row["cells"]:
            if cell is None:
                cells.append("<div></div>")
                continue
            ring = "box-shadow:0 0 0 2px #3b82f6;" if cell["sel"] else ""
            cells.append(
                "<div title='"
                + str(cell["tip"]).replace("'", "")
                + "' style='aspect-ratio:50/46;border-radius:2px;border:1px solid rgba(2,6,23,.55);"
                "display:flex;flex-direction:column;align-items:center;justify-content:center;"
                "position:relative;opacity:"
                + ("1" if not cell["dim"] else "0.17")
                + ";font-size:14px;font-weight:700;color:#0b1120;background:linear-gradient(180deg,"
                + cell["lt"]
                + " 0%,"
                + cell["c"]
                + " 60%,"
                + cell["c"]
                + " 82%,"
                + cell["dk"]
                + " 100%);"
                + ring
                + "'>"
                + str(cell["sym"])
                + "<span style='position:absolute;bottom:0;left:0;right:0;text-align:center;"
                + f"font-size:8.5px;font-weight:400;color:#fff'>{cell['z']}</span></div>"
            )
        gap = "margin-top:7px;" if row["gap"] else ""
        rows.append(
            "<div style='display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:2px;"
            + gap
            + "'>"
            + "".join(cells)
            + "</div>"
        )
    grid = "<div style='display:grid;gap:2px'>" + head + "".join(rows) + "</div>"
    st.markdown(f"<div class='ptx'>{grid}</div>", unsafe_allow_html=True)


# -----------------------------------------------------------------------------------------
# small HTML builders
# -----------------------------------------------------------------------------------------
def rows_html(rows: Iterable[Tuple[Any, Any]], labels: Sequence[str]) -> str:
    """A compact two/three-column table of the site's labelled values."""
    header = "".join(f"<th>{label}</th>" for label in labels)
    body = "".join(
        "<tr>"
        + "".join(
            ("<th>{}</th>".format(cell) if index == 0 else "<td>{}</td>".format(_cell(value)))
            for index, cell in enumerate(row)
            for value in [cell]
        )
        + "</tr>"
        for row in rows
    )
    return (
        f"<div class='ptx'><table class='ptx-facts'><thead><tr>{header}</tr></thead>"
        f"<tbody>{body}</tbody></table></div>"
    )


def fact_rows(element: Dict[str, Any], pairs: Sequence[Tuple[str, str]]) -> str:
    """The site's fact box: two label/value pairs per row (``element_data.FACT_BOX_PAIRS``).

    >>> "Electron configuration" in fact_rows(ed.find_element("Fe"), ed.FACT_BOX_PAIRS)
    True
    """
    body = []
    for left_key, right_key in pairs:
        row = f"<tr><th>{field_label(left_key)}</th><td>{_cell(element.get(left_key))}</td>"
        if right_key:
            row += f"<th>{field_label(right_key)}</th><td>{_cell(element.get(right_key))}</td>"
        else:
            row += "<th></th><td></td>"
        body.append(row + "</tr>")
    return (
        "<div class='ptx'><table class='ptx-facts'><thead><tr>"
        "<th>Property</th><th>Value</th><th>Property</th><th>Value</th></tr></thead>"
        "<tbody>" + "".join(body) + "</tbody></table></div>"
    )


def _cell(value: Any) -> str:
    text = "" if value is None else str(value)
    return text if text.strip() else "<span class='ptx-missing'>—</span>"


def oxidation_html(element: Dict[str, Any]) -> str:
    states = str(element.get("oxidation_states", "")).strip()
    if not states:
        return "<div class='ptx'><p class='ptx-missing'>No common oxidation states published.</p></div>"
    chips = "".join(
        f"<span class='pill'>{state.replace(' ', '')}</span>"
        for state in states.split(",")
        if state.strip()
    )
    return f"<div class='ptx'><p class='ptx-prose'>Common oxidation states</p><p>{chips}</p></div>"


def ionisation_html(element: Dict[str, Any]) -> str:
    energies = element.get("ionisation_energies") or []
    if not energies:
        return "<div class='ptx'><p class='ptx-missing'>No successive ionisation energies published.</p></div>"
    order = {1: "1st", 2: "2nd", 3: "3rd"}
    head = "".join(
        f"<th>{order.get(serial, str(serial) + 'th')}</th>" for serial, _kj, _ev in energies
    )
    cells = "".join(f"<td>{kj}</td>" for _serial, kj, _ev in energies)
    return (
        "<div class='ptx'><p class='ptx-prose'>Successive ionisation energies (kJ mol⁻¹)</p>"
        f"<table class='ptx-facts'><thead><tr>{head}</tr></thead><tbody><tr>{cells}</tr></tbody>"
        "</table></div>"
    )


def isotopes_html(element: Dict[str, Any]) -> str:
    isotopes = element.get("isotopes") or []
    if not isotopes:
        return "<div class='ptx'><p class='ptx-missing'>No isotopes published for this element.</p></div>"
    shown = isotopes[:40]
    body = "".join(
        "<tr><th>{}</th><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
            ed.isotope_html(str(symbol)),
            _cell(mass),
            _cell(abundance),
            "stable" if not paths else _cell("; ".join(str(half) for half, _mode in paths)),
            _cell("; ".join(str(mode) for _half, mode in paths)),
        )
        for symbol, mass, abundance, paths, _key in shown
    )
    extra = (
        f"<p class='ptx-note'>Showing {len(shown)} of {len(isotopes)} isotopes listed on "
        "periodic-table.rsc.org.</p>"
        if len(isotopes) > len(shown)
        else ""
    )
    return (
        "<div class='ptx'><table class='ptx-facts'><thead><tr><th>Isotope</th><th>Atomic mass</th>"
        "<th>Natural abundance %</th><th>Half life</th><th>Mode of decay</th></tr></thead>"
        f"<tbody>{body}</tbody></table>{extra}"
        "<p class='ptx-note'>α alpha · β⁻ beta minus · β⁺ beta plus · EC electron capture · "
        "IT isomeric transition · SF spontaneous fission · p proton emission</p></div>"
    )


def risk_bar_html(element: Dict[str, Any]) -> str:
    try:
        risk = float(str(element.get("relative_supply_risk", "")).strip())
    except (TypeError, ValueError):
        return ""
    colour = "#6FB1B5" if risk < 3 else ("#AC9A87" if risk < 6 else "#D8858E")
    return (
        "<div class='ptx'><div class='ptx-bar'><span>Relative supply risk</span>"
        f"<div class='ptx-track'><div class='ptx-fill' style='width:{min(risk / 12 * 100, 100):.0f}%;"
        f"background:linear-gradient(90deg,{colour},{colour})'></div></div>"
        f"<span>{risk:g} of 12</span></div></div>"
    )


def shells_svg(element: Dict[str, Any], radius: int = 92) -> str:
    """Bohr-style diagram of the electron shells, drawn with plain SVG.

    >>> shells_svg(ed.find_element("Fe")).count('<circle')
    31
    >>> '<svg' in shells_svg(ed.find_element("H"))
    True
    """
    filled = ed.shells(element)
    size = radius * 2 + 26
    centre = size / 2
    t = theme()
    parts = [
        f"<svg viewBox='0 0 {size} {size}' width='100%' height='{size}' role='img' "
        "aria-label='Electron shells' style='max-width:210px'>"
    ]
    if not filled:
        return "".join(parts) + "<text x='10' y='20' font-size='10'>configuration not published</text></svg>"
    step = (radius - 20) / (len(filled) - 1) if len(filled) > 1 else 0
    for index, electrons in enumerate(filled):
        ring = 20 + step * index if len(filled) > 1 else radius - 10
        parts.append(
            f"<circle cx='{centre}' cy='{centre}' r='{ring:.1f}' fill='none' "
            f"stroke='{t['line']}' stroke-width='1'/>"
        )
        dots = min(int(electrons), 32)
        for dot in range(dots):
            angle = 2 * math.pi * dot / dots - math.pi / 2
            parts.append(
                f"<circle cx='{centre + ring * math.cos(angle):.1f}' "
                f"cy='{centre + ring * math.sin(angle):.1f}' r='2.3' fill='{t['accent2']}'/>"
            )
        parts.append(
            f"<text x='{centre}' y='{centre - ring - 3:.1f}' font-size='8' fill='{t['muted']}' "
            f"text-anchor='middle'>{electrons}</text>"
        )
    parts.append(
        f"<circle cx='{centre}' cy='{centre}' r='14' fill='{t['accent']}'/>"
        f"<text x='{centre}' y='{centre + 4:.1f}' font-size='10.5' font-weight='700' fill='#ffffff' "
        f"text-anchor='middle'>{element['symbol']}</text>"
    )
    parts.append("</svg>")
    return "".join(parts)


def element_header(element: Dict[str, Any], mode: str, kelvin: float) -> str:
    style = tile_style(element, mode, kelvin)
    phase = ed.phase_at(element, kelvin) or element["state"] or "state not stated"
    return (
        "<div class='ptx'><div class='ptx-hero'>"
        f"<div class='ptx-chip' style='--lt:{style['--lt']};--c:{style['--c']};--dk:{style['--dk']}'>"
        f"<b>{element['symbol']}</b><i>{element['number']}</i></div>"
        "<div>"
        f"<h2>{element['name']}</h2>"
        f"<div class='ptx-name'>{element['category']} · period {element['period']} · "
        f"{element['block']}-block · group {element['group'] or '—'} · "
        f"{element['mass'] or '?'} u</div>"
        f"<div class='ptx-sub'>State at {kelvin:g} K: <b style='color:{style['--c']}'>{phase}</b> "
        f"· {element['type']} · discovered {element['discovery_year'] or '—'}"
        f"{' · radioactive' if element['number'] >= 84 or element['number'] in (43, 61) else ''}</div>"
        "</div></div></div>"
    )


# -----------------------------------------------------------------------------------------
# element card
# -----------------------------------------------------------------------------------------
def render_element_card(element: Dict[str, Any], mode: str, kelvin: float) -> None:
    """The element page: site sections in tabs, with shells and key data alongside."""
    left, right = st.columns([1.45, 0.55], gap="small")
    with left:
        st.markdown(element_header(element, mode, kelvin), unsafe_allow_html=True)
        tabs = st.tabs([label for _key, label in PAGE_TABS])
        for tab, (key, _label) in zip(tabs, PAGE_TABS):
            with tab:
                _render_section(element, key, kelvin)
    with right:
        shells = ", ".join(str(number) for number in ed.shells(element))
        st.markdown(
            "<div class='ptx'><h3>Electron shells</h3><div class='ptx-fig'>"
            + shells_svg(element)
            + "</div>"
            + f"<div class='ptx-line'>{shells} electrons per shell · "
            + f"{ed.valence_electrons(element)} in the outer shell</div>"
            + f"<div class='ptx-aside'>{element['electron_configuration'] or 'configuration not published'}</div>"
            + "</div>",
            unsafe_allow_html=True,
        )
        glance = tuple((label, element.get(key)) for key, label in GLANCE_FIELDS)
        st.markdown("<div class='ptx'><h3>At a glance</h3></div>", unsafe_allow_html=True)
        st.markdown(rows_html(glance, ("Property", "Value")), unsafe_allow_html=True)
        st.markdown(risk_bar_html(element), unsafe_allow_html=True)
        st.markdown(
            "<div class='ptx'><div class='ptx-aside'>Every number above is the site's own; blanks "
            "are blanks on periodic-table.rsc.org too.</div></div>",
            unsafe_allow_html=True,
        )


def _render_section(element: Dict[str, Any], key: str, kelvin: float) -> None:
    if key == "fact":
        st.markdown(fact_rows(element, ed.FACT_BOX_PAIRS), unsafe_allow_html=True)
        blurb = (
            str(element.get("general_information") or "").strip()
            or str(element.get("appearance") or "").strip()
            or str(element.get("biological_role") or "").strip()
        )
        if blurb:
            st.markdown(f"<div class='ptx'><p class='ptx-prose'>{blurb}</p></div>", unsafe_allow_html=True)
        if element.get("podcast_audio"):
            st.markdown(
                f"<div class='ptx'><div class='ptx-aside'>Chemistry in its element podcast: "
                f"{element['podcast_audio']}</div></div>",
                unsafe_allow_html=True,
            )
    elif key == "uses":
        st.markdown(
            rows_html(
                (
                    ("Atomic radius, non-bonded (Å)", element.get("atomic_radius")),
                    ("Covalent radius (Å)", element.get("covalent_radius")),
                    ("Electron affinity", element.get("electron_affinity")),
                    ("Electronegativity (Pauling)", element.get("electronegativity")),
                    ("First ionisation energy (kJ mol⁻¹)", element.get("first_ionisation_energy")),
                    ("Important oxidation states", element.get("important_oxidation_states")),
                    ("Allotropes", element.get("allotropes")),
                ),
                ("Property", "Value"),
            ),
            unsafe_allow_html=True,
        )
        st.markdown(ionisation_html(element), unsafe_allow_html=True)
        st.markdown(
            oxidation_html(element),
            unsafe_allow_html=True,
        )
        for label, value in (
            ("Uses", element["uses"]),
            ("Applications", element.get("application")),
            ("Biological role", element.get("biological_role")),
        ):
            if str(value).strip():
                st.markdown(
                    f"<div class='ptx'><p class='ptx-prose'><b>{label}:</b> {value}</p></div>",
                    unsafe_allow_html=True,
                )
    elif key == "history":
        for field in ("discovery_year", "discovered_by", "origin_of_name"):
            value = str(element.get(field, "")).strip()
            if value:
                label = field_label(field)
                st.markdown(
                    f"<div class='ptx'><div class='ptx-prose'><b>{label}</b> — {value}</div></div>",
                    unsafe_allow_html=True,
                )
        for field in ("appearance", "history"):
            value = str(element.get(field, "")).strip()
            if value:
                label = field_label(field)
                st.markdown(
                    f"<div class='ptx'><div class='ptx-prose'><b>{label}:</b> {value}</div></div>",
                    unsafe_allow_html=True,
                )
        abundance = str(element.get("natural_abundance", "")).strip()
        if abundance:
            st.markdown(
                f"<div class='ptx'><div class='ptx-prose'><b>Where it comes from:</b> {abundance}"
                "</div></div>",
                unsafe_allow_html=True,
            )
    elif key == "atomic":
        st.markdown(
            rows_html(
                (
                    ("Atomic number", element["number"]),
                    ("Electron configuration", element["electron_configuration"]),
                    ("Electrons per shell", ", ".join(str(n) for n in ed.shells(element))),
                    ("Valence electrons", ed.valence_electrons(element)),
                    ("Oxidation states", element["oxidation_states"]),
                    ("First ionisation energy (kJ mol⁻¹)", element["first_ionisation_energy"]),
                    ("Key isotopes", element["key_isotopes"]),
                    ("Number of isotopes listed", len(element.get("isotopes") or [])),
                    ("CAS number", element["cas_number"]),
                    ("ChemSpider ID", element["chemspider_id"]),
                ),
                ("Item", "Value"),
            ),
            unsafe_allow_html=True,
        )
    elif key == "isotopes":
        st.markdown(oxidation_html(element), unsafe_allow_html=True)
        st.markdown(isotopes_html(element), unsafe_allow_html=True)
    elif key == "risk":
        st.markdown(
            rows_html(
                (
                    ("Relative supply risk", element.get("relative_supply_risk")),
                    ("Crustal abundance (ppm)", element.get("crustal_abundance")),
                    ("Recycling rate (%)", element.get("recycling_rate")),
                    ("Substitutability", element.get("substitutability")),
                    ("Production concentration (%)", element.get("production_concentration")),
                    ("Reserve distribution (%)", element.get("reserve_distribution")),
                    ("Top 3 producers", element.get("top_producers")),
                    ("Top 3 reserve holders", element.get("top_reserve_holders")),
                    ("Political stability of top producer", element.get("political_stability_producer")),
                    (
                        "Political stability of top reserve holder",
                        element.get("political_stability_reserve_holder"),
                    ),
                ),
                ("Item", "Value"),
            ),
            unsafe_allow_html=True,
        )
        st.markdown(risk_bar_html(element), unsafe_allow_html=True)
    elif key == "advanced":
        st.markdown(
            rows_html(
                (
                    ("Melting point", element["melting_point_c"] and f"{element['melting_point_c']} °C"),
                    ("Boiling point", element["boiling_point_c"] and f"{element['boiling_point_c']} °C"),
                    ("Melting / boiling in kelvin",
                     f"{element['melting_point_k'] or '—'} / {element['boiling_point_k'] or '—'} K"),
                    ("Fahrenheit", f"{element['melting_point_f'] or '—'} / {element['boiling_point_f'] or '—'} °F"),
                    ("Phase at chosen temperature", ed.phase_at(element, kelvin) or "not published"),
                    ("Specific heat capacity (J kg⁻¹ K⁻¹)", element.get("specific_heat_capacity")),
                    ("Young's modulus (GPa)", element.get("youngs_modulus")),
                    ("Shear modulus (GPa)", element.get("shear_modulus")),
                    ("Bulk modulus (GPa)", element.get("bulk_modulus")),
                    ("Sublimes?", "yes" if element.get("is_sublime") else "no"),
                    ("Density at 20 °C (g cm⁻³)", element.get("density")),
                ),
                ("Property", "Value"),
            ),
            unsafe_allow_html=True,
        )
        st.markdown(
            "<div class='ptx'><p class='ptx-note'>The site's advanced table also prints a vapour "
            "pressure row, but no value for it ships in the data behind the page, so it is not "
            "listed here; the moduli are given only for the physical forms the site names.</p></div>",
            unsafe_allow_html=True,
        )


# -----------------------------------------------------------------------------------------
# feature tabs
# -----------------------------------------------------------------------------------------
def render_trends() -> None:
    st.markdown("<div class='ptx'><h3>Data trends</h3></div>", unsafe_allow_html=True)
    name = st.selectbox("Property", list(ed.TREND_ORDER), key="pt_trend")
    trend = ed.TRENDS[name]
    values: List[Tuple[str, float]] = []
    for symbol, text in trend["values"].items():
        try:
            values.append((symbol, float(text)))
        except (TypeError, ValueError):
            continue
    st.markdown(
        f"<div class='ptx'><p class='ptx-line'>{trend['label']}"
        + (f", {trend['unit']}" if trend.get("unit") else "")
        + " — published for every element that has a value on the site.</p></div>",
        unsafe_allow_html=True,
    )
    if len(values) < 2:
        st.markdown(
            f"<div class='ptx'><p class='ptx-missing'>{len(values)} published value(s) for "
            f"{name} — not enough to chart.</p></div>",
            unsafe_allow_html=True,
        )
        return
    low = min(values, key=lambda item: item[1])
    high = max(values, key=lambda item: item[1])
    mean = sum(value for _symbol, value in values) / len(values)
    st.markdown(
        f"<div class='ptx'><p class='ptx-prose'>Lowest <b>{low[0]}</b> at {low[1]:g} · highest "
        f"<b>{high[0]}</b> at {high[1]:g} · mean {mean:,.4g} across {len(values)} published values"
        "</p></div>",
        unsafe_allow_html=True,
    )
    top_n = st.slider("How many to show", 5, len(values), min(len(values), 25), key="pt_trend_n")
    order = st.radio("Order", ("Highest first", "Lowest first"), horizontal=True, key="pt_trend_order")
    ordered = sorted(values, key=lambda item: item[1], reverse=order == "Highest first")[:top_n]
    st.bar_chart(
        data=[f"{symbol} · {value:g}" for symbol, value in ordered],
        horizontal=True,
        height=min(620, 17 * len(ordered) + 44),
    )
    st.markdown(
        "<div class='ptx'><div class='ptx-line'>"
        + " · ".join(
            f"{symbol} {ed.find_element(symbol)['category']}" for symbol, _value in ordered[:10]
        )
        + (" …" if len(ordered) > 10 else "")
        + f" · units: {trend['unit'] or 'unitless'}</div></div>",
        unsafe_allow_html=True,
    )


def render_compare() -> None:
    st.markdown("<div class='ptx'><h3>Compare two elements</h3></div>", unsafe_allow_html=True)
    symbols = [element["symbol"] for element in ORDERED_ELEMENTS]
    left_col, right_col = st.columns(2)
    with left_col:
        first = ed.find_element(st.selectbox("First element", symbols, index=25, key="pt_cmp_a"))
    with right_col:
        second = ed.find_element(st.selectbox("Second element", symbols, index=7, key="pt_cmp_b"))
    if not first or not second:
        return
    body = "".join(
        "<tr><th>{}</th><td>{}</td><td>{}</td></tr>".format(
            label, _cell(first.get(key)), _cell(second.get(key))
        )
        for key, label in COMPARE_FIELDS
    )
    st.markdown(
        "<div class='ptx'><table class='ptx-facts'><thead><tr><th>Property</th>"
        f"<th>{first['name']}</th><th>{second['name']}</th></tr></thead><tbody>{body}</tbody>"
        "</table></div>",
        unsafe_allow_html=True,
    )
    st.markdown("<div class='ptx'><h3>Shells, side by side</h3></div>", unsafe_allow_html=True)
    one, two = st.columns(2)
    for column, element in ((one, first), (two, second)):
        with column:
            st.markdown(
                "<div class='ptx'><div class='ptx-fig'>"
                + shells_svg(element)
                + f"</div><div class='ptx-line'>{element['electron_configuration'] or '—'}</div></div>",
                unsafe_allow_html=True,
            )


def render_classes() -> None:
    st.markdown("<div class='ptx'><h3>Classes, blocks and states</h3></div>", unsafe_allow_html=True)
    counts: Dict[str, Dict[str, Any]] = {}
    for element in ed.ELEMENTS:
        key = element["category_key"]
        row = counts.setdefault(
            key,
            {"label": ed.CATEGORIES[key]["label"], "colour": ed.CATEGORIES[key]["colour"], "n": 0,
             "melting": [], "mass": []},
        )
        row["n"] += 1
        for field, bucket in (("melting_point_c", "melting"), ("mass", "mass")):
            try:
                row[bucket].append(float(str(element[field]).strip().split()[0]))
            except (ValueError, IndexError):
                pass
    body = "".join(
        "<tr><th><span class='ptx-legend' style='display:inline-flex'><i style='background:{}'></i>"
        "{}</span></th><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
            row["colour"],
            row["label"],
            row["n"],
            f"{min(row['melting']):g}" if row["melting"] else "—",
            f"{max(row['melting']):g}" if row["melting"] else "—",
            f"{sum(row['mass']) / len(row['mass']):.1f}" if row["mass"] else "—",
        )
        for row in sorted(counts.values(), key=lambda item: -item["n"])
    )
    left, right = st.columns([1.35, 0.65])
    with left:
        st.markdown(
            "<div class='ptx'><table class='ptx-facts'><thead><tr><th>Element class</th><th>Count</th>"
            "<th>Lowest m.p. (°C)</th><th>Highest m.p. (°C)</th><th>Mean mass</th></tr></thead>"
            f"<tbody>{body}</tbody></table></div>",
            unsafe_allow_html=True,
        )
    with right:
        states: Dict[str, int] = {}
        blocks: Dict[str, int] = {}
        for element in ed.ELEMENTS:
            states[element["state"] or "Not stated"] = states.get(element["state"] or "Not stated", 0) + 1
            block = (element["block"] or "?").upper() + "-block"
            blocks[block] = blocks.get(block, 0) + 1
        st.markdown(
            rows_html(
                tuple(sorted(states.items())) + tuple(sorted(blocks.items())),
                ("State at 20 °C / block", "Count"),
            ),
            unsafe_allow_html=True,
        )
    st.markdown(
        "<div class='ptx'><p class='ptx-note'>Class names and counts are the site's (118 total). "
        "The chart's palette covers 10 classes and RSC's twelve tile classes reuse nine of them: "
        "hydrogen, pnictogens and chalcogens are all non-metals in the chart, and the boron and "
        "carbon families share the post-transition colour.</p></div>",
        unsafe_allow_html=True,
    )


def render_discoveries() -> None:
    st.markdown("<div class='ptx'><h3>When the elements were found</h3></div>", unsafe_allow_html=True)
    buckets: List[List[str]] = [[] for _ in ERAS]
    undated: List[str] = []
    for element in ed.ELEMENTS:
        year, _label = ed.discovery_year_value(element)
        if year is None:
            undated.append(element["symbol"])
            continue
        for index, (_name, low, high) in enumerate(ERAS):
            if low <= year < high:
                buckets[index].append(element["symbol"])
                break
    rows = [
        (name, len(buckets[index]), " ".join(buckets[index][:26]) + (" …" if len(buckets[index]) > 26 else ""))
        for index, (name, _low, _high) in enumerate(ERAS)
    ]
    rows.append(("No year printed on the site", len(undated), " ".join(undated[:26]) + (" …" if len(undated) > 26 else "")))
    st.markdown(
        rows_html(rows, ("Period", "Count", "Elements")),
        unsafe_allow_html=True,
    )
    spans = [(name, len(bucket)) for name, bucket in zip([era[0] for era in ERAS], buckets)]
    st.markdown(
        "<div class='ptx'>"
        + "".join(
            f"<div class='ptx-bar'><span>{name}</span><div class='ptx-track'>"
            f"<div class='ptx-fill' style='width:{count / 60 * 100:.0f}%'></div></div>"
            f"<span>{count} elements</span></div>"
            for name, count in spans
        )
        + "<p class='ptx-note'>“Known since antiquity” collects the site's prehistoric, ancient and "
        "BC dates; 3500 BC is stored as −3500. Prose entries such as zinc's “identified as an element "
        "in 1746” are read by their year.</p></div>",
        unsafe_allow_html=True,
    )


def render_export() -> None:
    buffer = io.StringIO()
    fields = sorted({key for element in ed.ELEMENTS for key in element})
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    for element in ORDERED_ELEMENTS:  # atomic-number order, not the site's JSON order
        writer.writerow(
            {name: str(element.get(name, "")).replace("\n", " ") for name in fields}
        )
    st.markdown(
        f"<div class='ptx'><p class='ptx-prose'>All {len(ed.ELEMENTS)} elements, {len(fields)} "
        "fields each — exactly what <code>core/element_data.py</code> stores, and the same data "
        "the assistant answers from. Nested values (ionisation energies, isotopes) are written as "
        "their Python repr so nothing is lost.</p></div>",
        unsafe_allow_html=True,
    )
    st.download_button(
        "Download the dataset as CSV",
        data=buffer.getvalue().encode("utf-8"),
        file_name="periodic_table_elements.csv",
        mime="text/csv",
        key="pt_export",
    )
    st.markdown(
        "<div class='ptx'><p class='ptx-note'>The site's element photographs and its "
        "reference/resource link lists are not part of this dataset — the page keeps its "
        "numbers, which is what the app needs.</p></div>",
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------------------
# entry points
# -----------------------------------------------------------------------------------------
def _clear_filters() -> None:
    for key in ("pt_search", "pt_class", "pt_group", "pt_block", "pt_period"):
        st.session_state.pop(key, None)


def render_periodic_table(
    scheme: str = "class",
    filter_keys: Optional[Dict[str, Any]] = None,
    selected: int = 26,
    kelvin: float = 298.0,
) -> Optional[int]:
    """Draw just the grid and its legend. Returns a clicked atomic number.

    *scheme* is 'class', 'tile' or 'phase'; *filter_keys* may carry 'search', 'group',
    'classification', 'block', 'period' (the dropdown values).

    >>> render_periodic_table.__defaults__
    ('class', None, 26, 298.0)
    """
    payload_picks: Dict[str, Any] = dict(filter_keys or {})
    payload_picks.setdefault("colour", scheme)
    payload_picks.setdefault("selected", selected)
    payload_picks.setdefault("temperature", kelvin)
    payload = grid_payload(payload_picks)
    clicked = render_grid_component(payload) if supports_grid_component() else None
    if not supports_grid_component():
        render_grid_static(payload)
    st.markdown(
        "<div class='ptx'><div class='ptx-legend'>"
        + "".join(
            f"<span><i style='background:{colour}'></i>{label}</span>"
            for label, colour in legend(colour_mode(payload_picks))
        )
        + "</div></div>",
        unsafe_allow_html=True,
    )
    _highlight_line(payload_picks)
    return clicked


def _highlight_line(picks: Dict[str, Any]) -> None:
    bright = filter_targets(picks)
    if bright is None:
        st.markdown(
            "<div class='ptx'><div class='ptx-line'>All 118 elements · click any tile — the table "
            "and the card update in place, no page reload.</div></div>",
            unsafe_allow_html=True,
        )
        return
    symbols = " ".join(ed.BY_NUMBER[number]["symbol"] for number in sorted(bright)[:44])
    st.markdown(
        f"<div class='ptx'><div class='ptx-line'>Highlighting <b>{len(bright)}</b> of 118 — "
        + symbols
        + (" …" if len(bright) > 44 else "")
        + "</div></div>",
        unsafe_allow_html=True,
    )


def main() -> None:
    """Draw the periodic-table page."""
    st.markdown(periodic_table_css(), unsafe_allow_html=True)

    head, note = st.columns([0.42, 0.58])
    with head:
        st.markdown("<div class='ptx'><h2>Periodic table</h2></div>", unsafe_allow_html=True)
    with note:
        st.markdown(
            "<div class='ptx' style='text-align:right'><div class='ptx-strip' "
            "style='justify-content:flex-end'>"
            "<span class='ptx-badge'>118 elements</span>"
            "<span class='ptx-badge'>65 fields each</span>"
            "<span class='ptx-badge'>RSC layout</span>"
            "<span class='ptx-src'>data: periodic-table.rsc.org</span></div></div>",
            unsafe_allow_html=True,
        )

    with st.container(border=True, key="pt_bar"):
        bar = st.columns([1.5, 1.35, 1.1, 0.8, 0.75, 0.95, 1.15])
        picks: Dict[str, Any] = {}
        picks["search"] = bar[0].text_input(
            "Search", key="pt_search", placeholder="name, symbol or number…"
        )
        picks["colour"] = bar[1].selectbox(
            "Colour by", list(COLOUR_MODES), index=0, key="pt_scheme"
        )
        picks["classification"] = bar[2].selectbox(
            "Classification",
            [NONE] + list(CLASSIFICATION_CHOICES),
            key="pt_class",
            format_func=lambda value: value if value == NONE else _pretty(value),
        )
        picks["group"] = bar[3].selectbox(
            "Group",
            [NONE] + [str(number) for number in range(1, 19)],
            key="pt_group",
            format_func=lambda value: value if value == NONE else f"Group {value}",
        )
        picks["block"] = bar[4].selectbox(
            "Block", [NONE] + list(BLOCK_CHOICES), key="pt_block"
        )
        picks["period"] = bar[5].selectbox(
            "Period", [NONE] + list(PERIOD_CHOICES), key="pt_period"
        )
        picks["temperature"] = bar[6].slider(
            "Temperature (K)",
            1,
            6000,
            298,
            key="pt_kelvin",
            help="Drives the phase colour mode and the state lines on the element card.",
        )
        # only the on_click callback: popping these keys inside the run, after the
        # widgets above have been created, would orphan their session state
        st.button("Clear filters", key="pt_clear", on_click=_clear_filters)

    picks["temperature"] = float(picks["temperature"])
    picks["selected"] = int(st.session_state.get("pt_element", 26))

    payload = grid_payload(picks)
    clicked = None
    if supports_grid_component():
        clicked = render_grid_component(payload)
    else:
        render_grid_static(payload)
    if clicked:
        # a tile click: remember it, and move the jump dropdown along with it (set before
        # that widget is created below, which is the only legal moment to do so)
        picks["selected"] = int(clicked)
        st.session_state["pt_element"] = picks["selected"]
        st.session_state["pt_pick"] = picks["selected"]

    legend_col, jump_col = st.columns([0.7, 0.3])
    with legend_col:
        st.markdown(
            "<div class='ptx'><div class='ptx-legend'>"
            + "".join(
                f"<span><i style='background:{colour}'></i>{label}</span>"
                for label, colour in legend(colour_mode(picks))
            )
            + "</div></div>",
            unsafe_allow_html=True,
        )
    with jump_col:
        if "pt_pick" not in st.session_state:  # first run: seed from the remembered element
            st.session_state["pt_pick"] = picks["selected"]
        chosen = st.selectbox(
            "Jump to element",
            list(range(1, 119)),
            key="pt_pick",
            format_func=lambda number: "{} · {} ({})".format(
                ed.BY_NUMBER[number]["symbol"], ed.BY_NUMBER[number]["name"], number
            ),
        )
        if int(chosen) != picks["selected"]:
            picks["selected"] = int(chosen)
            st.session_state["pt_element"] = picks["selected"]

    _highlight_line(picks)

    element = ed.BY_NUMBER[picks["selected"]]
    with st.container(border=True, key="pt_card"):
        render_element_card(element, colour_mode(picks), picks["temperature"])

    with st.container(key="pt_tab"):
        tabs = st.tabs(["Trends", "Compare", "Classes & counts", "Discoveries", "All data"])
    with tabs[0]:
        render_trends()
    with tabs[1]:
        render_compare()
    with tabs[2]:
        render_classes()
    with tabs[3]:
        render_discoveries()
    with tabs[4]:
        render_export()


def _pretty(value: str) -> str:
    """'alkaline-earth-metal' -> 'Alkaline earth metal'."""
    return str(value).replace("-", " ").capitalize()


if __name__ in ("__main__", "__builtin__"):
    main()
