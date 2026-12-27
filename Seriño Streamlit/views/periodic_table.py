"""Periodic table view for the Seriño Streamlit Hub.

Built against https://periodic-table.rsc.org/ :

* **Grid** — the site's own arrangement (``element_data.LAYOUT``): eighteen columns, seven
  periods with lanthanum and actinium sitting in group 3, and two 14-wide series rows below.
  Tiles follow the site's tile CSS: symbol in black, atomic number in white in the darker
  bottom band, 50x48 proportions, 2 px gaps.
* **Colours** — the authentic periodic-table palette, i.e. the twelve class colours of the
  site's own tile sprite (``element_data.TILE_CLASSES[*]["rsc_hue"]``). Two alternates are
  offered: the reference-chart fills, and phase at a chosen temperature.
* **Detail on click, inside the table** — clicking a tile opens the site's compact popup
  card in the grid itself: coloured name strip, the element's tile, four fact rows (Key
  isotopes, Electron configuration, Density, 1st ionisation energy) and a supply-risk strip.
  Nothing navigates, so the app never reloads.
* **Filters** — dropdowns only. Classification, Group, Block, Period, State and Search each
  narrow the table, and the elements belonging to the chosen filter stay bright while the
  rest dim, exactly like the site's highlight behaviour.
* **Element page** — the site's section order in tabs below the table, plus trends, compare,
  class counts, discovery eras and a CSV export.

Everything else in the chrome follows *this app*: colours are read from
``.streamlit/config.toml`` at runtime through ``st.get_option`` (the Hub's dark navy,
blue/cyan accents), and the page stretches to the viewport with even margins using the same
full-bleed technique ``core/ui.py`` uses for its hero band.

``element_data`` is imported by module name, so this file works as ``views/periodic_table.py``
inside the app (``core.element_data``), when Streamlit runs it directly, or on its own.
"""

from __future__ import annotations

import csv
import html as _html
import importlib
import io
import math
import os
import sys
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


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

# -----------------------------------------------------------------------------------------
# palette + static configuration
# -----------------------------------------------------------------------------------------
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
NONE = "All (no filter)"

#: colour schemes offered in the control bar -> internal scheme names
COLOUR_MODES = {
    "Authentic RSC classes": "rsc",
    "Reference-chart classes": "chart",
    "Phase at chosen temperature": "phase",
}
#: phase colours: the site's own green/orange/blue feel, kept readable on dark navy
PHASE_COLOUR = {"Solid": "#3E7CB1", "Liquid": "#E0A32E", "Gas": "#4FB477", "Unknown": "#8A94A6"}
#: element-page tabs, in the order periodic-table.rsc.org prints them
PAGE_TABS = (
    ("fact", "Fact box"),
    ("uses", "Uses & properties"),
    ("history", "History"),
    ("atomic", "Atomic data"),
    ("isotopes", "Oxidation states & isotopes"),
    ("risk", "Supply risk"),
    ("advanced", "Pressure & temperature – advanced"),
)
#: the four rows the site shows in its in-table popup, as (record field, label)
POPUP_ROWS = (
    ("key_isotopes", "Key isotopes"),
    ("electron_configuration", "Electron configuration"),
    ("density", "Density (g cm⁻³)"),
    ("first_ionisation_energy", "1st ionisation energy"),
)
ERAS = (
    ("Known since antiquity", -100000, 1400),
    ("1400 – 1700", 1400, 1700),
    ("1700 – 1800", 1700, 1800),
    ("1800 – 1900", 1800, 1900),
    ("1900 – 1950", 1900, 1950),
    ("1950 – 2016 (last new element)", 1950, 2200),
)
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
GROUP_HEADS: Tuple[Dict[str, Any], ...] = tuple(
    {
        "n": entry["group"],
        "tip": "{} — {}".format(entry["title"], entry["description"].split(". ")[0].strip() + "."),
    }
    for entry in ed.GROUP_PANEL
)
PERIOD_BY_TITLE: Dict[str, Dict[str, Any]] = {entry["title"]: entry for entry in ed.PERIOD_PANEL}
CLASSIFICATION_CHOICES: Tuple[str, ...] = tuple(entry["property"] for entry in ed.CLASSIFICATION_PANEL)
CLASSIFICATION_TITLES: Dict[str, str] = {
    entry["property"]: entry["label"] for entry in ed.CLASSIFICATION_PANEL
}
BLOCK_CHOICES: Tuple[str, ...] = tuple(entry["block"] for entry in ed.BLOCK_PANEL)
PERIOD_CHOICES: Tuple[str, ...] = tuple(PERIOD_BY_TITLE)
STATE_CHOICES: Tuple[str, ...] = tuple(
    sorted({element["state"] for element in ed.ELEMENTS if element["state"]})
)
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
    """A short label for a record field, worded the way the site words it.

    >>> field_label("group_label"), field_label("crustal_abundance")
    ('Group', 'Crustal abundance')
    """
    if key in FIELD_LABELS:
        return FIELD_LABELS[key]
    return str(key).replace("_", " ").split("(")[0].strip().capitalize()


# -----------------------------------------------------------------------------------------
# theme + colour helpers
# -----------------------------------------------------------------------------------------
def theme() -> Dict[str, str]:
    """This app's colours, read from the live Streamlit theme.

    ``st.get_option`` returns what ``.streamlit/config.toml`` sets (the Hub uses
    ``#0b1120`` / ``#111c33`` / ``#3b82f6`` / ``#e2e8f0``); anything missing falls back to
    the same hexes so the page is correct when the view is run on its own.

    >>> theme()["bg"]
    '#0b1120'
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
        except Exception:  # bare mode, or a Streamlit without get_option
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
    >>> mix("#5bc2e7", "#000000", 0.55)
    '#326b7f'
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


def base_colour(element: Dict[str, Any], mode: str, kelvin: float = 298.0) -> str:
    """One hex colour per element for the active scheme.

    >>> base_colour(ed.find_element("Fe"), "rsc")
    '#5BC2E7'
    >>> base_colour(ed.find_element("Fe"), "chart")
    '#6FB1B5'
    >>> base_colour(ed.find_element("Cl"), "phase", 298)  # chlorine is a gas at 298 K
    '#4FB477'
    >>> base_colour(ed.find_element("Cl"), "phase", 100)
    '#3E7CB1'
    """
    if mode == "phase":
        return PHASE_COLOUR.get(ed.phase_at(element, kelvin) or "Unknown", PHASE_COLOUR["Unknown"])
    tile = ed.tile_class_of(element)
    if mode == "chart":
        return str((tile or {}).get("colour") or ed.colour_of(element["category_key"]))
    if tile:  # authentic: the site's own sprite colours
        return str(tile["rsc_hue"]["light"])
    return str(ed.colour_of(element["category_key"]))


def tile_style(element: Dict[str, Any], mode: str = "rsc", kelvin: float = 298.0) -> Dict[str, str]:
    """The three stops of one tile's gradient, as the site paints them.

    ``--c`` is the flat class colour, ``--dk`` the darker band the white number sits on,
    ``--lt`` the lighter top of the tile.

    >>> t = tile_style(ed.find_element("H"))
    >>> t["--c"], t["--dk"]
    ('#A3C7D2', '#3D697C')
    >>> tile_style(ed.find_element("Fe"), "rsc")["--c"]
    '#5BC2E7'
    >>> tile_style(ed.find_element("Fe"), "phase", 1812)["--c"]
    '#E0A32E'
    """
    colour = base_colour(element, mode, kelvin)
    tile = ed.tile_class_of(element) if mode != "phase" else None
    dark = str(tile["rsc_hue"]["dark"]) if tile else mix(colour, "#000000", 0.55)
    return {"--c": colour, "--lt": mix(colour, "#ffffff", 0.82), "--dk": dark}


def colour_mode(picks: Dict[str, Any]) -> str:
    return COLOUR_MODES.get(str(picks.get("colour", "Authentic RSC classes")), "rsc")


def legend(mode: str) -> List[Tuple[str, str]]:
    """Colour keys for the active scheme.

    >>> len(legend("rsc")), len(legend("chart")), len(legend("phase"))
    (12, 10, 4)
    >>> legend("phase")[0]
    ('Solid', '#3E7CB1')
    """
    if mode == "phase":
        return [
            ("Solid", PHASE_COLOUR["Solid"]),
            ("Liquid", PHASE_COLOUR["Liquid"]),
            ("Gas", PHASE_COLOUR["Gas"]),
            ("No melting point published", PHASE_COLOUR["Unknown"]),
        ]
    if mode == "chart":
        return [(str(info["label"]), str(info["colour"])) for info in ed.CATEGORIES.values()]
    return [(str(tile["label"]), str(tile["rsc_hue"]["light"])) for tile in ed.TILE_CLASSES]


# -----------------------------------------------------------------------------------------
# filters
# -----------------------------------------------------------------------------------------
def filter_targets(picks: Dict[str, Any]) -> Optional[set]:
    """Atomic numbers that stay bright; None when no filter is active.

    The sets are the site's own highlight lists, so a filter lights up exactly the elements
    the site lights up.

    >>> sorted(filter_targets({"group": "17"}))
    [9, 17, 35, 53, 85, 117]
    >>> sorted(filter_targets({"classification": "metalloid"}))
    [5, 14, 32, 33, 51, 52]
    >>> sorted(filter_targets({"period": "Lanthanides"})) == list(range(57, 72))
    True
    >>> sorted(filter_targets({"block": "f"})) == sorted(set(range(58, 72)) | set(range(90, 104)))
    True
    >>> sorted(filter_targets({"state": "Gas"}))[:4]
    [1, 2, 7, 8]
    >>> sorted(filter_targets({"group": "17", "block": "p"})) == [9, 17, 35, 53, 85, 117]
    True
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
    state = str(picks.get("state", NONE))
    if state != NONE:
        sets.append([element["number"] for element in ed.ELEMENTS if element["state"] == state])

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


def active_filters(picks: Dict[str, Any]) -> List[str]:
    """Human-readable summary of what is switched on (for the line under the grid)."""
    parts = []
    for key, word in (
        ("classification", "class"),
        ("group", "group"),
        ("block", "block"),
        ("period", "period"),
        ("state", "state"),
    ):
        value = str(picks.get(key, NONE))
        if value != NONE:
            label = CLASSIFICATION_TITLES.get(value, value) if key == "classification" else value
            parts.append(f"{word} {label}")
    needle = str(picks.get("search") or "").strip()
    if needle:
        parts.append(f"search “{needle}”")
    return parts


def popup_facts(element: Dict[str, Any], mode: str, kelvin: float) -> Dict[str, Any]:
    """Everything the in-table popup shows for one element."""
    style = tile_style(element, mode, kelvin)
    try:
        risk = float(str(element["relative_supply_risk"]).strip())
    except (TypeError, ValueError):
        risk = None
    return {
        "z": element["number"],
        "sym": element["symbol"],
        "name": element["name"],
        "mass": element["mass"] or "?",
        "cat": element["category"],
        "phase": ed.phase_at(element, kelvin) or element["state"] or "not stated",
        "c": style["--c"],
        "lt": style["--lt"],
        "dk": style["--dk"],
        "rows": [
            {"label": label, "value": str(element.get(key) or "").strip()}
            for key, label in POPUP_ROWS
        ],
        "risk": risk,
        "risk_label": "Supply risk",
    }


def grid_cells(picks: Dict[str, Any]) -> Dict[str, Any]:
    """The grid as data: one entry per RSC layout row, in the site's DOM order.

    >>> cells = grid_cells({"selected": 26, "temperature": 298.0})
    >>> len(cells["rows"]), len(cells["rows"][0]["cells"]), len(cells["heads"])
    (9, 18, 18)
    >>> [c["z"] for c in cells["rows"][7]["cells"] if c][:1]
    [58]
    >>> [row["gap"] for row in cells["rows"]]
    [False, False, False, False, False, False, False, True, False]
    """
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
                    "tip": "{} · {} · {}".format(
                        element["name"],
                        element["mass"] or "? u",
                        ed.phase_at(element, kelvin) or element["state"] or "not stated",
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


def grid_html(cells: Dict[str, Any], interactive: bool = True) -> str:
    """The grid as markup, in the site's exact table shape.

    ``interactive`` adds the attributes the component's JavaScript clicks on; the static
    fallback renders the same string without them (and with browser tooltips instead).

    >>> cells = grid_cells({"selected": 26, "temperature": 298.0})
    >>> page = grid_html(cells)
    >>> (page.count("<div class='ptx-row'>"), page.count("class='ptx-cell tile"),
    ...  page.count("class='ptx-blank'"), page.count("ptx-gnum"))
    (9, 118, 44, 18)
    >>> "data-z='26'" in page, "data-z" in grid_html(cells, interactive=False)
    (True, False)
    >>> grid_html(grid_cells({"selected": 92, "temperature": 298.0})).count("ptx-cell tile sel")
    1
    >>> "class='ptx-card'" in grid_html(cells), "class='ptx-card'" in grid_html(cells, False)
    (True, False)
    """
    out = ["<div class='ptx-wrap'>"]
    out.append(
        "<div class='ptx-head'>"
        + "".join(
            "<div class='ptx-gnum' title='{}'>{}</div>".format(
                _attr(head["tip"]), head["n"]
            )
            for head in cells["heads"]
        )
        + "</div>"
    )

    for row in cells["rows"]:
        if row["gap"]:
            out.append("<div class='ptx-gap'></div>")
        cells_html = []
        for cell in row["cells"]:
            if cell is None:
                cells_html.append("<div class='ptx-blank'></div>")
                continue
            name = "ptx-cell tile"
            if cell["dim"]:
                name += " dim"
            if cell["sel"]:
                name += " sel"
            handle = " data-z='{}' tabindex='0' role='button'".format(cell["z"]) if interactive else ""
            cells_html.append(
                "<div class='{name}'{handle} title='{tip}'>".format(
                    name=name, handle=handle, tip=_attr(cell["tip"])
                )
                + "<span class='ptx-sym'>{}</span>".format(_attr(cell["sym"]))
                + "<span class='ptx-no'>{}</span>".format(cell["z"])
                + "</div>"
            )
        out.append("<div class='ptx-row'>" + "".join(cells_html) + "</div>")

    out.append("<div class='ptx-hint'></div>")

    if interactive:
        out.append(
            "<div class='ptx-card'>"
            "<div class='ptx-card-head'>"
            "<div class='ptx-card-tile'><b></b><i></i></div>"
            "<div class='ptx-card-words'><b></b><em></em></div>"
            "<span class='ptx-x' title='Close'>&#215;</span>"
            "</div>"
            "<div class='ptx-card-body'>"
            "<table class='ptx-card-facts'><tbody></tbody></table>"
            "<div class='ptx-card-meta'></div>"
            "</div>"
            "<div class='ptx-risk'></div>"
            "</div>"
        )
    out.append("</div>")
    return "".join(out)


def grid_payload(picks: Dict[str, Any]) -> Dict[str, Any]:
    """Everything one grid render needs: the markup plus the popup's data.

    >>> payload = grid_payload({"selected": 26, "temperature": 298.0})
    >>> payload["selected"], len(payload["facts"])
    (26, 118)
    >>> payload["html"].count("class='ptx-cell tile")
    118
    >>> fact = payload["facts"]["26"]
    >>> fact["name"], fact["c"], round(fact["risk"], 1)
    ('Iron', '#5BC2E7', 5.2)
    >>> [row["label"] for row in fact["rows"]]
    ['Key isotopes', 'Electron configuration', 'Density (g cm⁻³)', '1st ionisation energy']
    """
    mode = colour_mode(picks)
    kelvin = float(picks.get("temperature", 298.0))
    cells = grid_cells(picks)
    return {
        "html": grid_html(cells, interactive=True),
        "selected": cells["selected"],
        "risk_max": 12,
        "facts": {
            str(element["number"]): popup_facts(element, mode, kelvin)
            for element in ed.ELEMENTS
        },
    }

def _resolve(text: str) -> str:
    """Fill the ``@@TOKEN@@`` placeholders in a CSS block with this app's theme."""
    values = theme()
    for key, value in values.items():
        text = text.replace("@@" + key.upper() + "@@", value)
    return text.replace("@@FONTS@@", FONTS)


def _attr(text: Any) -> str:
    """Escape a value going into an HTML attribute or text node.

    >>> _attr("Iron <b> & 'quote'")
    'Iron &lt;b&gt; &amp; &#x27;quote&#x27;'
    """
    return _html.escape("" if text is None else str(text), quote=True)


_GRID_CSS = """
.ptx-root { display: block; }
.ptx-wrap { position: relative; font-family: @@FONTS@@; color: @@TEXT@@; }
.ptx-head, .ptx-row { display: grid; grid-template-columns: repeat(18, minmax(0, 1fr)); gap: 3px; }
.ptx-head { margin-bottom: 4px; }
.ptx-gap { height: 13px; }
.ptx-blank { aspect-ratio: 50 / 48; }
.ptx-gnum { text-align: center; font-size: clamp(8px, 0.62vw, 11.5px); color: @@MUTED@@;
  letter-spacing: .02em; padding-bottom: 1px; }
.ptx-cell { aspect-ratio: 50 / 48; border-radius: 3px; position: relative; }
.ptx-cell.tile { cursor: pointer; border: 1px solid rgba(6, 12, 24, .5); user-select: none;
  background: linear-gradient(178deg, var(--lt) 0%, var(--c) 13%, var(--c) 76%, var(--dk) 88%, var(--dk) 100%);
  display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
  transition: opacity .14s ease, transform .14s ease, box-shadow .14s ease, filter .14s ease; }
.ptx-cell.tile:hover { transform: translateY(-2px); z-index: 8; filter: brightness(1.06);
  box-shadow: 0 6px 16px rgba(2, 6, 23, .6), 0 0 0 1px @@ACCENT@@; }
.ptx-cell.tile:focus-visible { outline: 2px solid @@ACCENT@@; outline-offset: 1px; z-index: 8; }
.ptx-cell.tile.sel { box-shadow: 0 0 0 2px @@ACCENT2@@, 0 0 16px rgba(125, 211, 252, .45); z-index: 7; }
.ptx-sym { font-size: clamp(11px, 1.28vw, 22px); font-weight: 700; line-height: 1;
  margin-top: clamp(4px, 0.55vw, 12px); color: #06101e; }
.ptx-no { font-size: clamp(7.5px, 0.72vw, 13px); line-height: 1; color: #ffffff; margin-top: auto;
  margin-bottom: clamp(2px, 0.3vw, 5px); font-weight: 500; text-shadow: 0 1px 1px rgba(2, 6, 23, .4); }
.ptx-cell.tile.dim { opacity: .15; filter: grayscale(.72); }
.ptx-cell.tile.dim:hover, .ptx-cell.tile.dim.sel { opacity: 1; filter: none; }

.ptx-hint { position: fixed; z-index: 95; pointer-events: none; opacity: 0; transition: opacity .1s ease;
  padding: 4px 8px; border-radius: 7px; border: 1px solid @@LINE@@; background: @@PANEL@@; color: @@TEXT@@;
  font-size: 11.5px; white-space: nowrap; box-shadow: 0 8px 20px rgba(2, 6, 23, .6); }
.ptx-hint.on { opacity: 1; }
.ptx-hint b { color: @@ACCENT2@@; }

/* the site's popup, drawn inside the table where the tile was clicked */
.ptx-card { position: absolute; z-index: 40; display: none; width: 486px; max-width: 94%;
  border-radius: 11px; overflow: hidden; border: 1px solid @@LINE@@; background: @@PANEL@@;
  box-shadow: 0 18px 44px rgba(2, 6, 23, .74); font-size: 12px; }
.ptx-card.on { display: block; }
.ptx-card-head { display: flex; align-items: center; gap: 10px; padding: 8px 10px 8px 13px;
  color: #ffffff; }
.ptx-card-words { display: grid; min-width: 0; line-height: 1.25; }
.ptx-card-words b { font-size: clamp(17px, 1.5vw, 25px); font-weight: 700; letter-spacing: .01em;
  text-shadow: 0 1px 2px rgba(2, 6, 23, .4); }
.ptx-card-words em { font-style: normal; font-size: 11px; opacity: .93; }
.ptx-x { margin-left: auto; border: 1px solid rgba(255, 255, 255, .5); background: rgba(2, 6, 23, .2);
  color: #fff; width: 20px; height: 20px; line-height: 18px; text-align: center; border-radius: 50%;
  cursor: pointer; font-size: 12px; flex: 0 0 auto; }
.ptx-x:hover { background: rgba(2, 6, 23, .45); }
.ptx-card-body { display: flex; gap: 12px; padding: 10px 12px 6px; align-items: flex-start; }
.ptx-card-tile { flex: 0 0 58px; aspect-ratio: 50 / 48; border-radius: 4px; text-align: center;
  border: 1px solid rgba(6, 12, 24, .5);
  background: linear-gradient(178deg, var(--lt) 0%, var(--c) 13%, var(--c) 76%, var(--dk) 88%, var(--dk) 100%); }
.ptx-card-tile b { display: block; font-size: 18px; color: #06101e; line-height: 1.1; padding-top: 5px; }
.ptx-card-tile i { display: block; font-style: normal; font-size: 10.5px; color: #fff; padding-top: 2px; }
.ptx-card-facts { flex: 1 1 auto; min-width: 0; border-collapse: collapse; }
.ptx-card-facts td { padding: 3px 4px; border-bottom: 1px solid rgba(148, 163, 184, .13);
  vertical-align: top; }
.ptx-card-facts td.k { color: @@MUTED@@; width: 46%; font-size: 11.5px; }
.ptx-card-facts td.v { color: @@TEXT@@; }
.ptx-card-facts tr:last-child td { border-bottom: none; }
.ptx-card-meta { flex: 0 0 84px; text-align: right; color: @@MUTED@@; font-size: 10.5px; line-height: 1.5; }
.ptx-card-meta b { display: block; color: @@TEXT@@; font-size: 12px; font-weight: 600; }
.ptx-risk { padding: 0 12px 10px; }
.ptx-risk-row { display: grid; grid-template-columns: auto 1fr auto; align-items: center; gap: 9px;
  border-top: 1px solid rgba(148, 163, 184, .13); padding-top: 7px; }
.ptx-risk-row .k { color: @@MUTED@@; font-size: 10px; letter-spacing: .06em; text-transform: uppercase; }
.ptx-risk-row .val { color: @@TEXT@@; font-size: 11px; font-variant-numeric: tabular-nums; }
.ptx-risk-track { flex: 1 1 auto; height: 6px; border-radius: 4px; overflow: hidden;
  background: linear-gradient(90deg, #4FB477, #E0A32E 55%, #E05252); }
.ptx-risk-mark { width: 2px; height: 10px; background: @@TEXT@@; border-radius: 1px; }
"""

_GRID_JS = """
export default function (component) {
  const { data, setTriggerValue, parentElement } = component;

  /* One grid, always.
     Streamlit re-runs this effect on every rerun (a tile click is a rerun), and the host
     element survives, so the grid is drawn into a single child node whose contents are
     REPLACED rather than appended. Two guards, either of which is enough:
       1. reuse the first child of the host, never add a second one;
       2. assign innerHTML, which throws away whatever the previous run drew. */
  let root = parentElement.firstElementChild;
  if (!root) {
    root = document.createElement('div');
    root.className = 'ptx-root';
    parentElement.appendChild(root);
  }
  root.innerHTML = data.html;

  // Belt and braces: if an earlier run left a grid in some other host node (a re-keyed or
  // duplicated element), take it out, so the page can only ever show one table.
  document.querySelectorAll('.ptx-wrap').forEach((stray) => {
    if (!root.contains(stray)) { stray.remove(); }
  });

  const wrap = root.querySelector('.ptx-wrap');
  if (!wrap) { return () => { root.innerHTML = ''; }; }
  const card = root.querySelector('.ptx-card');
  const hint = root.querySelector('.ptx-hint');

  /* ---------- the popup card, filled from the payload ---------- */
  const tile = card.querySelector('.ptx-card-tile');
  const tileSym = tile.querySelector('b');
  const tileNo = tile.querySelector('i');
  const words = card.querySelector('.ptx-card-words');
  const cardName = words.querySelector('b');
  const cardSub = words.querySelector('em');
  const close = card.querySelector('.ptx-x');
  const factsBody = card.querySelector('.ptx-card-facts').querySelector('tbody');
  const metaBox = card.querySelector('.ptx-card-meta');
  const riskBox = card.querySelector('.ptx-risk');

  const hideCard = () => { card.classList.remove('on'); };

  const showCard = (f, node) => {
    if (!f) { hideCard(); return; }
    const style = tile.style;
    style.setProperty('--c', f.c);
    style.setProperty('--lt', f.lt);
    style.setProperty('--dk', f.dk);
    card.querySelector('.ptx-card-head').style.background =
      'linear-gradient(115deg, ' + f.dk + ', ' + f.c + ')';
    tileSym.textContent = f.sym;
    tileNo.textContent = f.z;
    cardName.textContent = f.name;
    cardSub.textContent = 'atomic number ' + f.z + '  ·  ' + f.cat;

    factsBody.textContent = '';
    (f.rows || []).forEach((row) => {
      const tr = document.createElement('tr');
      const k = document.createElement('td');
      k.className = 'k';
      k.textContent = row.label;
      const v = document.createElement('td');
      v.className = 'v';
      v.textContent = row.value || 'not published';
      tr.appendChild(k);
      tr.appendChild(v);
      factsBody.appendChild(tr);
    });

    metaBox.textContent = '';
    [['Mass', f.mass + ' u'], ['State', f.phase]].forEach((pair) => {
      const line = document.createElement('div');
      line.appendChild(document.createTextNode(pair[0]));
      line.appendChild(document.createElement('br'));
      const strong = document.createElement('b');
      strong.textContent = pair[1];
      line.appendChild(strong);
      metaBox.appendChild(line);
    });

    riskBox.textContent = '';
    if (f.risk !== null && f.risk !== undefined) {
      const row = document.createElement('div');
      row.className = 'ptx-risk-row';
      const key = document.createElement('span');
      key.className = 'k';
      key.textContent = 'Supply risk';
      const track = document.createElement('div');
      track.className = 'ptx-risk-track';
      track.style.position = 'relative';
      const mark = document.createElement('div');
      mark.className = 'ptx-risk-mark';
      mark.style.position = 'absolute';
      mark.style.top = '-2px';
      mark.style.left = Math.max(0, Math.min(100, (f.risk / (data.risk_max || 12)) * 100)) + '%';
      track.appendChild(mark);
      const val = document.createElement('span');
      val.className = 'val';
      val.textContent = f.risk + ' / ' + (data.risk_max || 12);
      row.appendChild(key);
      row.appendChild(track);
      row.appendChild(val);
      riskBox.appendChild(row);
    }

    card.classList.add('on');
    const gridWidth = wrap.clientWidth || wrap.getBoundingClientRect().width;
    const cardWidth = Math.min(card.offsetWidth || 486, gridWidth);
    let left = node.offsetLeft + node.offsetWidth + 10;
    if (left + cardWidth > gridWidth - 4) { left = node.offsetLeft - cardWidth - 10; }
    if (left < 4) { left = Math.max(4, (gridWidth - cardWidth) / 2); }
    let top = node.offsetTop - 6;
    const maxTop = Math.max(4, wrap.scrollHeight - card.offsetHeight - 6);
    if (top > maxTop) { top = maxTop; }
    card.style.left = Math.max(4, left) + 'px';
    card.style.top = top + 'px';
  };

  const positionHint = (node) => {
    const box = node.getBoundingClientRect();
    hint.style.left = Math.max(4, box.left + box.width / 2 - 70) + 'px';
    hint.style.top = (box.bottom + 6) + 'px';
  };

  /* ---------- wiring: the markup already exists, so this only attaches behaviour ---------- */
  const tiles = root.querySelectorAll('.ptx-cell.tile');
  const pick = (node) => {
    tiles.forEach((other) => other.classList.remove('sel'));
    node.classList.add('sel');
    showCard(data.facts[node.getAttribute('data-z')], node);
    setTriggerValue('picked', node.getAttribute('data-z'));
  };

  tiles.forEach((node) => {
    node.addEventListener('click', () => pick(node));
    node.addEventListener('keydown', (event) => {
      if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); pick(node); }
    });
    node.addEventListener('mouseenter', () => {
      hint.textContent = node.getAttribute('title') || '';
      positionHint(node);
      hint.classList.add('on');
    });
    node.addEventListener('mouseleave', () => hint.classList.remove('on'));
  });

  close.addEventListener('click', (event) => { event.stopPropagation(); hideCard(); });
  close.addEventListener('keydown', (event) => {
    if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); hideCard(); }
  });
  const onKey = (event) => { if (event.key === 'Escape') { hideCard(); hint.classList.remove('on'); } };
  document.addEventListener('keydown', onKey);

  // re-open the popup for the selected element: it survives filters, colour mode, temperature
  const chosen = root.querySelector("[data-z='" + data.selected + "']");
  if (chosen) { showCard(data.facts[String(data.selected)], chosen); } else { hideCard(); }

  return () => {
    document.removeEventListener('keydown', onKey);
    hint.classList.remove('on');
    root.innerHTML = '';
  };
}
"""

_PAGE_CSS = """
/* ---- full-bleed with even margins, the way core/ui.py does the hero band ---- */
.st-key-pt_shell { margin-left: calc(50% - 50vw + 28px); margin-right: calc(50% - 50vw + 28px);
  max-width: min(1580px, calc(100vw - 56px)); }
@media (max-width: 900px) { .st-key-pt_shell { margin-left: 12px; margin-right: 12px; } }

/* ---- my own markup ---- */
.ptx h2 { font-size: 1.15rem; margin: 0; color: @@TEXT@@; }
.ptx h3 { font-size: .76rem; margin: .5rem 0 .28rem; text-transform: uppercase; letter-spacing: .075em;
  color: @@MUTED@@; font-weight: 700; }
.ptx .ptx-strip { display: flex; flex-wrap: wrap; align-items: baseline; gap: 8px; }
.ptx .ptx-badge { font-size: .68rem; padding: 3px 9px; border: 1px solid @@LINE@@; border-radius: 999px;
  color: @@TEXT@@; background: linear-gradient(120deg, @@CARD@@, @@CARD2@@); }
.ptx .ptx-src { color: @@MUTED@@; font-size: .71rem; line-height: 1.45; max-width: 62ch; }
.ptx .ptx-src b { color: @@TEXT@@; font-weight: 600; }
.ptx .ptx-legend { display: flex; flex-wrap: wrap; gap: 3px 12px; align-items: center; }
.ptx .ptx-legend span { display: inline-flex; align-items: center; gap: 5px; font-size: .68rem;
  color: @@TEXT@@; white-space: nowrap; }
.ptx .ptx-legend i { width: 12px; height: 12px; border-radius: 3px; border: 1px solid rgba(255, 255, 255, .3); }
.ptx .ptx-line { color: @@MUTED@@; font-size: .74rem; margin: .12rem 0; }
.ptx .ptx-facts { font-size: .74rem; border-collapse: collapse; width: 100%; }
.ptx .ptx-facts th, .ptx .ptx-facts td { text-align: left; padding: .18rem .5rem;
  border-bottom: 1px solid rgba(148, 163, 184, .13); vertical-align: top; }
.ptx .ptx-facts th { color: @@MUTED@@; font-weight: 600; }
.ptx .ptx-facts tbody tr:hover td, .ptx .ptx-facts tbody tr:hover th { background: @@SOFT@@; }
.ptx .ptx-hero { display: flex; align-items: center; gap: 14px; }
.ptx .ptx-chip { min-width: 62px; padding: 6px 4px 3px; border-radius: 4px; text-align: center;
  border: 1px solid rgba(8, 14, 26, .5);
  background: linear-gradient(178deg, var(--lt) 0%, var(--c) 13%, var(--c) 76%, var(--dk) 88%, var(--dk) 100%); }
.ptx .ptx-chip b { display: block; font-size: 1.25rem; line-height: 1.05; color: #06101e; }
.ptx .ptx-chip i { display: block; font-style: normal; font-size: .7rem; color: #fff; }
.ptx .ptx-name { color: @@TEXT@@; font-size: .8rem; margin-top: 2px; }
.ptx .ptx-sub { color: @@MUTED@@; font-size: .71rem; }
.ptx .pill { display: inline-block; margin: 1px 4px 1px 0; padding: 2px 9px; border: 1px solid @@LINE@@;
  border-radius: 999px; font-size: .68rem; color: @@TEXT@@; background: @@SOFT@@; }
.ptx .ptx-note { color: @@MUTED@@; font-size: .69rem; font-style: italic; margin: .3rem 0 0; }
.ptx .ptx-missing { color: @@MUTED@@; font-style: italic; }
.ptx .ptx-bar { display: grid; grid-template-columns: minmax(74px, 22%) 1fr minmax(56px, 18%);
  align-items: center; gap: 9px; font-size: .72rem; margin-bottom: 4px; color: @@TEXT@@; }
.ptx .ptx-track { height: 8px; border-radius: 6px; background: rgba(2, 6, 23, .55);
  border: 1px solid @@LINE@@; overflow: hidden; }
.ptx .ptx-fill { height: 100%; background: linear-gradient(90deg, @@ACCENT@@, @@ACCENT2@@); }
.ptx .ptx-prose { font-size: .79rem; line-height: 1.45; color: @@TEXT@@; margin: .26rem 0; }
.ptx .ptx-aside { font-size: .7rem; color: @@MUTED@@; }
.ptx .ptx-fig { background: rgba(2, 6, 23, .4); border: 1px solid @@LINE@@; border-radius: 12px;
  padding: .4rem; margin: .1rem 0 .3rem; text-align: center; }
.ptx blockquote { font-size: .78rem; }
.ptx small { font-size: .7rem; }

.ptx .ptx-flabel { font-size: .69rem; font-weight: 600; letter-spacing: .05em;
  text-transform: uppercase; color: @@MUTED@@; margin: 0 0 .06rem; line-height: 1.15; }

/* ---- the app's widgets on this page only ---- */
.st-key-pt_shell [data-testid="stVerticalBlock"] { gap: .62rem; }
.st-key-pt_bar > div { gap: .5rem !important; }
.st-key-pt_bar label p, .st-key-pt_jump label p { font-size: .69rem !important; font-weight: 600;
  letter-spacing: .05em; text-transform: uppercase; color: @@MUTED@@; margin-bottom: .06rem; }
.st-key-pt_bar div[data-baseweb="select"] > div, .st-key-pt_jump div[data-baseweb="select"] > div {
  background-color: rgba(2, 6, 23, .55); border-color: @@LINE@@; border-radius: 9px; min-height: 32px;
  font-size: .78rem; padding-top: 0; padding-bottom: 0; }
.st-key-pt_bar div[data-baseweb="input"] > div { background: rgba(2, 6, 23, .55); border-color: @@LINE@@;
  border-radius: 9px; min-height: 32px; }
.st-key-pt_bar .stSlider { padding-top: 0; }

.st-key-pt_bar [data-testid="stVerticalBlockBorderWrapper"] > div { padding: .55rem .85rem .15rem; }
.st-key-pt_card [data-testid="stVerticalBlockBorderWrapper"] > div { padding: .6rem .9rem; }
.st-key-pt_card [data-testid="stTabs"] button { padding: .3rem .66rem; font-size: .75rem; min-height: 0; }
.st-key-pt_card [data-testid="stTabs"] [data-baseweb="tab-highlight"] { background-color: @@ACCENT@@; }
.st-key-pt_tab [data-testid="stTabs"] button { padding: .28rem .64rem; font-size: .75rem; min-height: 0; }
.st-key-pt_tab [data-testid="stTabs"] [data-baseweb="tab-highlight"] { background-color: @@ACCENT@@; }
.st-key-pt_reset button { font-size: .74rem; padding: 0 .6rem; min-height: 32px; height: 32px;
  border-color: @@LINE@@; background: rgba(2, 6, 23, .55); }
.st-key-pt_reset button:hover { border-color: @@ACCENT@@; color: @@TEXT@@; }
.st-key-pt_export button { font-size: .74rem; padding: .2rem .65rem; min-height: 0;
  border-color: @@LINE@@; }
"""


def periodic_table_css() -> str:
    """The page CSS, theme-resolved and wrapped in a ``<style>`` block.

    The wrapper matters: ``st.markdown`` shows bare CSS as literal text, which is how the
    stylesheet ends up printed across the top of the page.

    >>> css = periodic_table_css()
    >>> css.startswith('<style>') and css.endswith('</style>')
    True
    >>> '.ptx-hero' in css and '@@' not in css
    True
    """
    return "<style>" + _resolve(_PAGE_CSS) + "</style>"


def grid_css() -> str:
    """CSS for inside the grid component (it lives in its own shadow root).

    >>> '.ptx-card-head' in grid_css() and '@@' not in grid_css()
    True
    """
    return _resolve(_GRID_CSS)


def grid_js() -> str:
    """Component JavaScript, with the theme resolved into the one JS string literal."""
    return _resolve(_GRID_JS)


def supports_grid_component() -> bool:
    """Whether inline ``st.components.v2`` components are available in this Streamlit."""
    version = tuple(int(part) for part in str(st.__version__).split(".")[:2] if part.isdigit())
    return version >= (1, 68) and hasattr(getattr(st, "components", None), "v2") and bool(
        getattr(st.components.v2, "component", None)
    )


@st.cache_resource(show_spinner=False)
def grid_component():
    """Register the grid component once per session (re-registering warns).

    The component's own HTML is a single empty host div. Streamlit owns that node, so the
    table can only ever exist inside it — the JavaScript cannot leave a second copy of the
    grid anywhere else on the page.
    """
    return st.components.v2.component(
        "serino_periodic_grid",
        html="<div class='ptx-root'></div>",
        css=grid_css(),
        js=grid_js(),
    )


def render_grid_component(payload: Dict[str, Any]) -> Optional[int]:
    """Mount the grid; return the atomic number clicked during this run, else None.

    Guarded so that a run which somehow reaches this twice still draws exactly one table.
    """
    if st.session_state.get("_ptx_mounted"):
        return None
    st.session_state["_ptx_mounted"] = True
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


def render_grid_static(picks: Dict[str, Any]) -> None:
    """Fallback grid for Streamlit builds without inline components.

    The exact same markup as the live grid, minus the click attributes, so the geometry and
    colours are identical; the browser supplies the tooltips and the element card is drawn by
    Streamlit underneath. Still no links, so nothing reloads.
    """
    st.markdown(
        "<div class='ptx'>" + grid_html(grid_cells(picks), interactive=False) + "</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        "<div class='ptx'><div class='ptx-line'>This Streamlit build has no inline components, so "
        "the tiles are not clickable — use “Jump to element” instead. The card below is the same "
        "information.</div></div>",
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------------------
def _cell(value: Any) -> str:
    text = "" if value is None else str(value)
    return text if text.strip() else "<span class='ptx-missing'>—</span>"


def rows_html(rows: Iterable[Sequence[Any]], labels: Sequence[str]) -> str:
    """A dense label/value table (three columns when a row has three cells)."""
    header = "".join(f"<th>{label}</th>" for label in labels)
    body = "".join(
        "<tr>"
        + "".join(
            f"<th>{row[0]}</th>" if index == 0 else f"<td>{_cell(value)}</td>"
            for index, value in enumerate(row)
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
        row += (
            f"<th>{field_label(right_key)}</th><td>{_cell(element.get(right_key))}</td>"
            if right_key
            else "<th></th><td></td>"
        )
        body.append(row + "</tr>")
    return (
        "<div class='ptx'><table class='ptx-facts'><thead><tr>"
        "<th>Property</th><th>Value</th><th>Property</th><th>Value</th></tr></thead>"
        "<tbody>" + "".join(body) + "</tbody></table></div>"
    )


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
    head = "".join(f"<th>{order.get(serial, str(serial) + 'th')}</th>" for serial, _kj, _ev in energies)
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
    return (
        "<div class='ptx'><div class='ptx-bar'><span>Relative supply risk</span>"
        "<div class='ptx-track'><div class='ptx-fill' style='width:"
        f"{min(risk / 12 * 100, 100):.0f}%;background:linear-gradient(90deg,#4FB477,#E0A32E 55%,#E05252)'>"
        f"</div></div><span>{risk:g} of 12</span></div></div>"
    )


def shells_svg(element: Dict[str, Any], radius: int = 96) -> str:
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
        "aria-label='Electron shells' style='max-width:218px'>"
    ]
    if not filled:
        return "".join(parts) + "<text x='10' y='20' font-size='10'>not published</text></svg>"
    step = (radius - 22) / (len(filled) - 1) if len(filled) > 1 else 0
    for index, electrons in enumerate(filled):
        ring = 22 + step * index if len(filled) > 1 else radius - 12
        parts.append(
            f"<circle cx='{centre}' cy='{centre}' r='{ring:.1f}' fill='none' "
            f"stroke='{t['line']}' stroke-width='1'/>"
        )
        dots = min(int(electrons), 32)
        for dot in range(dots):
            angle = 2 * math.pi * dot / dots - math.pi / 2
            parts.append(
                f"<circle cx='{centre + ring * math.cos(angle):.1f}' "
                f"cy='{centre + ring * math.sin(angle):.1f}' r='2.4' fill='{t['accent2']}'/>"
            )
        parts.append(
            f"<text x='{centre}' y='{centre - ring - 3:.1f}' font-size='8.5' fill='{t['muted']}' "
            f"text-anchor='middle'>{electrons}</text>"
        )
    parts.append(
        f"<circle cx='{centre}' cy='{centre}' r='15' fill='{t['accent']}'/>"
        f"<text x='{centre}' y='{centre + 4:.1f}' font-size='11' font-weight='700' fill='#ffffff' "
        f"text-anchor='middle'>{element['symbol']}</text>"
    )
    parts.append("</svg>")
    return "".join(parts)


def element_header(element: Dict[str, Any], mode: str, kelvin: float) -> str:
    style = tile_style(element, mode, kelvin)
    phase = ed.phase_at(element, kelvin) or element["state"] or "not stated"
    return (
        "<div class='ptx'><div class='ptx-hero'>"
        f"<div class='ptx-chip' style='--lt:{style['--lt']};--c:{style['--c']};--dk:{style['--dk']}'>"
        f"<b>{element['symbol']}</b><i>{element['number']}</i></div>"
        "<div>"
        f"<h2>{element['name']}</h2>"
        f"<div class='ptx-name'>{element['category']} · period {element['period']} · "
        f"{element['block']}-block · group {element['group'] or '—'} · {element['mass'] or '?'} u</div>"
        f"<div class='ptx-sub'>State at {kelvin:g} K: <b>{phase}</b> · melting "
        f"{element['melting_point_c'] or '—'} °C · boiling {element['boiling_point_c'] or '—'} °C "
        f"· discovered {element['discovery_year'] or '—'}</div>"
        "</div></div></div>"
    )


# -----------------------------------------------------------------------------------------
# element page
# -----------------------------------------------------------------------------------------
def render_element_card(element: Dict[str, Any], mode: str, kelvin: float) -> None:
    """The site's element page: sections in tabs, shells and key numbers alongside."""
    left, right = st.columns([1.5, 0.5], gap="small")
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
            + f"<div class='ptx-aside'>{element['electron_configuration'] or 'not published'}</div>"
            + "</div>",
            unsafe_allow_html=True,
        )
        st.markdown("<div class='ptx'><h3>At a glance</h3></div>", unsafe_allow_html=True)
        st.markdown(
            rows_html(tuple((label, element.get(key)) for key, label in GLANCE_FIELDS),
                      ("Property", "Value")),
            unsafe_allow_html=True,
        )
        st.markdown(risk_bar_html(element), unsafe_allow_html=True)
        if element.get("podcast_audio"):
            st.markdown(
                f"<div class='ptx'><div class='ptx-aside'>Chemistry in its element podcast: "
                f"{element['podcast_audio']}</div></div>",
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
        st.markdown(oxidation_html(element), unsafe_allow_html=True)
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
                st.markdown(
                    f"<div class='ptx'><div class='ptx-prose'><b>{field_label(field)}</b> — {value}"
                    "</div></div>",
                    unsafe_allow_html=True,
                )
        for field in ("appearance", "history"):
            value = str(element.get(field, "")).strip()
            if value:
                st.markdown(
                    f"<div class='ptx'><div class='ptx-prose'><b>{field_label(field)}:</b> {value}"
                    "</div></div>",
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
                    ("Isotopes listed on the site", len(element.get("isotopes") or [])),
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
                    ("In kelvin", f"{element['melting_point_k'] or '—'} / {element['boiling_point_k'] or '—'} K"),
                    ("In fahrenheit", f"{element['melting_point_f'] or '—'} / {element['boiling_point_f'] or '—'} °F"),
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
            "<div class='ptx'><p class='ptx-note'>The site's advanced table also lists a vapour "
            "pressure row; no value for it ships in the data behind the page, so it is not "
            "repeated here, and the moduli are given only for the physical forms the site names."
            "</p></div>",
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
        + (f" — {trend['unit'].strip()}" if trend.get("unit") else "")
        + " · every element the site publishes a value for.</p></div>",
        unsafe_allow_html=True,
    )
    if len(values) < 2:
        st.markdown(
            f"<div class='ptx'><p class='ptx-missing'>{len(values)} published value(s) — "
            "not enough to chart.</p></div>",
            unsafe_allow_html=True,
        )
        return
    low = min(values, key=lambda item: item[1])
    high = max(values, key=lambda item: item[1])
    mean = sum(value for _symbol, value in values) / len(values)
    st.markdown(
        f"<div class='ptx'><p class='ptx-prose'>Lowest <b>{low[0]}</b> at {low[1]:g} · highest "
        f"<b>{high[0]}</b> at {high[1]:g} · mean {mean:,.4g} across {len(values)} values</p></div>",
        unsafe_allow_html=True,
    )
    top_n = st.slider("How many to show", 5, len(values), min(len(values), 25), key="pt_trend_n")
    order = st.radio("Order", ("Highest first", "Lowest first"), horizontal=True, key="pt_trend_order")
    ordered = sorted(values, key=lambda item: item[1], reverse=order == "Highest first")[:top_n]
    st.bar_chart(
        data=[f"{symbol} · {value:g}" for symbol, value in ordered],
        horizontal=True,
        height=min(660, 18 * len(ordered) + 48),
    )
    st.markdown(
        "<div class='ptx'><div class='ptx-line'>"
        + " · ".join(f"{symbol} {ed.find_element(symbol)['category']}" for symbol, _v in ordered[:10])
        + (" …" if len(ordered) > 10 else "")
        + f" · unit {trend['unit'] or 'unitless'}</div></div>",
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
            {
                "label": ed.CATEGORIES[key]["label"],
                "colour": str(ed.tile_class_of(element)["rsc_hue"]["light"])
                if ed.tile_class_of(element)
                else "#888888",
                "n": 0,
                "melting": [],
                "mass": [],
            },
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
    left, right = st.columns([1.4, 0.6])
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
        (
            name,
            len(buckets[index]),
            " ".join(buckets[index][:26]) + (" …" if len(buckets[index]) > 26 else ""),
        )
        for index, (name, _low, _high) in enumerate(ERAS)
    ]
    rows.append(
        (
            "No year printed on the site",
            len(undated),
            " ".join(undated[:26]) + (" …" if len(undated) > 26 else ""),
        )
    )
    st.markdown(rows_html(rows, ("Period", "Count", "Elements")), unsafe_allow_html=True)
    st.markdown(
        "<div class='ptx'>"
        + "".join(
            f"<div class='ptx-bar'><span>{name}</span><div class='ptx-track'>"
            f"<div class='ptx-fill' style='width:{min(len(bucket) / 45 * 100, 100):.0f}%'></div></div>"
            f"<span>{len(bucket)} elements</span></div>"
            for name, bucket in zip([era[0] for era in ERAS], buckets)
        )
        + "<p class='ptx-note'>“Known since antiquity” gathers the site's prehistoric, ancient and "
        "BC dates (3500 BC is stored as −3500); prose entries such as zinc's “identified as an "
        "element in 1746” are read by their year.</p></div>",
        unsafe_allow_html=True,
    )


def csv_bytes() -> bytes:
    """The whole dataset as CSV text, ordered by atomic number."""
    buffer = io.StringIO()
    fields = sorted({key for element in ed.ELEMENTS for key in element})
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    for element in ORDERED_ELEMENTS:
        writer.writerow({name: str(element.get(name, "")).replace("\n", " ") for name in fields})
    return buffer.getvalue().encode("utf-8")


def render_export() -> None:
    data = csv_bytes()
    fields = data.split(b"\n", 1)[0].count(b",") + 1
    st.markdown(
        f"<div class='ptx'><p class='ptx-prose'>All {len(ed.ELEMENTS)} elements, {fields} fields "
        "each — exactly what <code>core/element_data.py</code> stores, in atomic-number order. "
        "Nested values (ionisation energies, isotopes) keep their Python repr so nothing is lost."
        "</p></div>",
        unsafe_allow_html=True,
    )
    st.download_button(
        "Download the dataset as CSV",
        data=data,
        file_name="periodic_table_elements.csv",
        mime="text/csv",
        key="pt_export",
    )
    st.markdown(
        "<div class='ptx'><p class='ptx-note'>The site's element photographs and its "
        "reference/resource lists are not part of this dataset; every number the page shows is.</p>"
        "</div>",
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------------------
# entry points
# -----------------------------------------------------------------------------------------
def _reset_filters() -> None:
    for key in ("pt_search", "pt_class", "pt_group", "pt_block", "pt_period", "pt_state"):
        st.session_state.pop(key, None)


def _legend_html(mode: str) -> str:
    return (
        "<div class='ptx'><div class='ptx-legend'>"
        + "".join(
            f"<span><i style='background:{colour}'></i>{label}</span>"
            for label, colour in legend(mode)
        )
        + "</div></div>"
    )


def _highlight_line(picks: Dict[str, Any]) -> None:
    bright = filter_targets(picks)
    labels = active_filters(picks)
    scope = " · filtering by " + ", ".join(labels) if labels else ""
    if bright is None:
        st.markdown(
            "<div class='ptx'><div class='ptx-line'>All 118 elements shown" + scope
            + " · click any tile to open its card in the table — nothing reloads.</div></div>",
            unsafe_allow_html=True,
        )
        return
    symbols = " ".join(ed.BY_NUMBER[number]["symbol"] for number in sorted(bright)[:46])
    st.markdown(
        f"<div class='ptx'><div class='ptx-line'>Highlighting <b>{len(bright)}</b> of 118 — {scope}"
        + "<br>"
        + symbols
        + (" …" if len(bright) > 46 else "")
        + "</div></div>",
        unsafe_allow_html=True,
    )


def render_periodic_table(
    scheme: str = "rsc",
    filter_keys: Optional[Dict[str, Any]] = None,
    selected: int = 26,
    kelvin: float = 298.0,
) -> Optional[int]:
    """Draw the grid only (with legend and highlight line). Returns a clicked atomic number.

    *scheme* is 'rsc', 'chart' or 'phase'; *filter_keys* may carry 'search', 'group',
    'classification', 'block', 'period', 'state'.
    """
    picks: Dict[str, Any] = dict(filter_keys or {})
    picks.setdefault("colour", scheme)
    picks.setdefault("selected", selected)
    picks.setdefault("temperature", kelvin)
    st.session_state.pop("_ptx_mounted", None)  # one grid per script run
    payload = grid_payload(picks)
    clicked = render_grid_component(payload) if supports_grid_component() else None
    if not supports_grid_component():
        render_grid_static(picks)
    st.markdown(_legend_html(colour_mode(picks)), unsafe_allow_html=True)
    _highlight_line(picks)
    return clicked


def main() -> None:
    """Draw the periodic-table page."""
    st.session_state.pop("_ptx_mounted", None)  # one grid per script run
    st.markdown(periodic_table_css(), unsafe_allow_html=True)

    with st.container(key="pt_shell"):
        head, note = st.columns([0.44, 0.56])
        with head:
            st.markdown("<div class='ptx'><h2>Periodic table</h2></div>", unsafe_allow_html=True)
        with note:
            st.markdown(
                "<div class='ptx'><div class='ptx-strip' style='justify-content:flex-end'>"
                "<span class='ptx-src'>Layout, class colours, tiles and popup of "
                "<b>periodic-table.rsc.org</b> — 118 elements, 65 fields each. Click a tile: "
                "its card opens inside the table, the page never reloads.</span></div></div>",
                unsafe_allow_html=True,
            )

        with st.container(border=True, key="pt_bar"):
            bar = st.columns([1.45, 1.35, 1.05, 0.8, 0.68, 0.9, 0.88, 1.15, 0.72])
            picks: Dict[str, Any] = {}
            picks["search"] = bar[0].text_input(
                "Search", key="pt_search", placeholder="name, symbol, number or property…"
            )
            picks["colour"] = bar[1].selectbox("Colour by", list(COLOUR_MODES), index=0, key="pt_scheme")
            picks["classification"] = bar[2].selectbox(
                "Classification",
                [NONE] + list(CLASSIFICATION_CHOICES),
                key="pt_class",
                format_func=lambda value: value if value == NONE else CLASSIFICATION_TITLES.get(value, value),
            )
            picks["group"] = bar[3].selectbox(
                "Group",
                [NONE] + [str(number) for number in range(1, 19)],
                key="pt_group",
                format_func=lambda value: value if value == NONE else f"Group {value}",
            )
            picks["block"] = bar[4].selectbox("Block", [NONE] + list(BLOCK_CHOICES), key="pt_block")
            picks["period"] = bar[5].selectbox("Period", [NONE] + list(PERIOD_CHOICES), key="pt_period")
            picks["state"] = bar[6].selectbox("State at 20 °C", [NONE] + list(STATE_CHOICES), key="pt_state")
            picks["temperature"] = bar[7].slider(
                "Temperature (K)",
                1,
                6000,
                298,
                key="pt_kelvin",
                help="Drives the phase colour mode, the card's state line and the popup.",
            )
            # the reset control shares the bar row; the label keeps its top edge in line with
            # the dropdowns above it
            bar[8].markdown("<div class='ptx-flabel'>Clear</div>", unsafe_allow_html=True)
            bar[8].button("Reset filters", key="pt_reset", on_click=_reset_filters)

        picks["temperature"] = float(picks["temperature"])
        picks["selected"] = int(st.session_state.get("pt_element", 26))

        payload = grid_payload(picks)
        clicked = None
        if supports_grid_component():
            clicked = render_grid_component(payload)
        else:
            render_grid_static(picks)
        if clicked:
            # a tile click: no navigation, just an in-place re-run. The popup is already open
            # client-side; mirror the choice into state and onto the jump dropdown.
            picks["selected"] = int(clicked)
            st.session_state["pt_element"] = picks["selected"]
            st.session_state["pt_jump"] = picks["selected"]

        legend_col, jump_col = st.columns([0.74, 0.26])
        with legend_col:
            st.markdown(_legend_html(colour_mode(picks)), unsafe_allow_html=True)
        with jump_col:
            if "pt_jump" not in st.session_state:
                st.session_state["pt_jump"] = picks["selected"]
            chosen = st.selectbox(
                "Jump to element",
                list(range(1, 119)),
                key="pt_jump",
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


if __name__ in ("__main__", "__builtin__"):
    main()

