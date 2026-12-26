#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Periodic Table of Elements - the reference page of The Engineer's Hub.

Drop-in view for ``views/periodic_table.py``.  It is written the way the other views of
this site are written: no ``st.set_page_config`` (``app.py`` owns that), no private
sidebar (``core.chrome`` owns that), the shared header band from ``core.ui.setup_page``,
and every style rule scoped to ``.ptx`` so nothing leaks into the site chrome.

It can also be run on its own (``streamlit run views/periodic_table.py``), and it can be
imported: ``render_periodic_table()``, ``periodic_table_css()``, ``legend()`` and
``element_page_rows()`` need no Streamlit running at all.

Two references shaped it
------------------------
* ``core/element_data.py`` - the data of the Royal Society of Chemistry interactive
  periodic table (https://periodic-table.rsc.org/): the fact box, the extra properties
  and the prose of every element page. Nothing here is hardcoded per element; the page
  reads all 118 records from that module.
* the look of the table copies the reference picture (the ThoughtCo "Element Names and
  Atomic Numbers" chart): slate canvas ``#3E4462``, cream hand-lettered heading,
  18 columns x 7 periods, the group-3 series placeholders ("57-71 LANTHANOIDS",
  "89-103 ACTINOIDS") and the two f-block rows of fifteen tiles starting under group 4.
  Each tile carries the atomic number, the symbol and the name, painted in the ten tile
  colours sampled from the picture (see ``element_data.CATEGORIES``).

Clicking a tile puts ``?el=<Z>`` in the address bar and opens that element underneath.
The page also honours ``st.session_state["pt_element"]`` (a symbol, name or atomic
number), so a button elsewhere on the site - the assistant's "Open in Periodic Table"
action, for instance - can send a visitor straight to one element::

    _open_action('periodic_table', state={'pt_element': 'Fe'})

Only Streamlit and the standard library are used: no pandas, no plotting package, no
separate CSS/JS files, no network calls.
"""

from __future__ import annotations

import colorsys
import html
import importlib
import importlib.util
import math
import os
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

import streamlit as st


# ---------------------------------------------------------------------------------------
# Finding element_data.py and the site's shared UI helpers
# ---------------------------------------------------------------------------------------
def _load_element_data():
    """Import the element data module whatever layout this file sits in.

    Tried in order: ``core.element_data`` (this site), a package sibling, a plain
    ``element_data`` on the path, ``../core/element_data.py``, then the file next to this
    one. So the same file works as ``views/periodic_table.py`` inside the Hub, as
    ``core/periodic_table.py``, and standalone next to ``element_data.py``.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    if root not in sys.path:
        sys.path.insert(0, root)          # so `core.*` and `core.ui` import from views/
    for name in ("core.element_data", "element_data"):
        try:
            return importlib.import_module(name)
        except ImportError:
            pass
    if __package__:
        try:
            return importlib.import_module("%s.element_data" % __package__)
        except ImportError:
            pass
    for guess in (os.path.join(root, "core", "element_data.py"),
                  os.path.join(here, "element_data.py")):
        if os.path.exists(guess):
            spec = importlib.util.spec_from_file_location("element_data", guess)
            if spec is not None and spec.loader is not None:
                module = importlib.util.module_from_spec(spec)
                sys.modules["element_data"] = module
                spec.loader.exec_module(module)
                return module
    raise ImportError("periodic_table.py cannot find element_data.py (looked in %r and "
                      "%r)." % (here, os.path.join(root, "core")))


def _load_ui():
    """The site's shared helpers, or None when running outside the site."""
    try:
        from core import ui
        return ui
    except Exception:                     # pragma: no cover - standalone copy
        return None


ed = _load_element_data()
ui = _load_ui()

# ---------------------------------------------------------------------------------------
# Geometry taken from the reference picture
# ---------------------------------------------------------------------------------------
GROUPS = 18
PERIODS = 7
SERIES_PLACEHOLDERS: Tuple[Dict[str, Any], ...] = (
    {"col": 2, "row": 5, "top": "57\u201371", "mid": "La\u2013Lu", "bottom": "LANTHANOIDS",
     "colour": "#92AB7E", "of": "lanthanide", "first": 57},
    {"col": 2, "row": 6, "top": "89\u2013103", "mid": "Ac\u2013Lr", "bottom": "ACTINOIDS",
     "colour": "#8AAD7D", "of": "actinide", "first": 89},
)
SERIES_ROWS = {**{z: (3 + (z - 57), PERIODS) for z in range(57, 72)},
               **{z: (3 + (z - 89), PERIODS + 1) for z in range(89, 104)}}

TITLE = "ELEMENT NAMES AND ATOMIC NUMBERS"
PAGE = "#3E4462"          # sampled page background
CREAM = "#EAE3D2"         # sampled heading cream
INK = "#211C1C"           # sampled tile text
UNKNOWN = "#6E6F79"       # for values the RSC does not publish
HAND = ('"Segoe Print","Bradley Hand","Chalkboard SE","Comic Sans MS","Comic Neue",cursive')
SERIF = 'Georgia,"Times New Roman",serif'
DEFAULT_ELEMENT = 26      # iron, the tile the picture's example points at


def position(element: Dict[str, Any]) -> Tuple[int, int]:
    """(column, row), both 0-based, exactly as the picture lays them out."""
    z = element["number"]
    if z in SERIES_ROWS:
        return SERIES_ROWS[z]
    return element["group"] - 1, element["period"] - 1


def grid() -> List[List[Optional[Dict[str, Any]]]]:
    """Nine rows of eighteen cells: periods 1-7, then the two series rows."""
    table: List[List[Optional[Dict[str, Any]]]] = [[None] * GROUPS for _ in range(PERIODS + 2)]
    for element in ed.ELEMENTS:
        col, row = position(element)
        table[row][col] = element
    return table


# ---------------------------------------------------------------------------------------
# Colouring of the tiles
# ---------------------------------------------------------------------------------------
RAMP = (PAGE, "#5D8FA0", "#70B2B5", "#B2C49B", "#E4D8B4", "#D8858E")
STATE_COLOURS = {"Solid": "#AD9B88", "Liquid": "#7FB0D0", "Gas": "#C7C0D8"}
BLOCK_COLOURS = {"s": "#D8858E", "p": "#ACC3CD", "d": "#70B2B5", "f": "#80B47B"}
SCALES = {
    "Relative atomic mass": ("mass", ""),
    "Melting point (\u00b0C)": ("melting_point_c", "\u00b0C"),
    "Boiling point (\u00b0C)": ("boiling_point_c", "\u00b0C"),
    "Density (g cm\u22123)": ("density", " g cm\u22123"),
    "Electronegativity": ("electronegativity", ""),
    "First ionisation energy (kJ mol\u207b1)": ("first_ionisation_energy", " kJ mol\u207b1"),
    "Atomic radius (\u00c5)": ("atomic_radius", " \u00c5"),
    "Covalent radius (\u00c5)": ("covalent_radius", " \u00c5"),
    "Crustal abundance (mg kg\u207b1)": ("crustal_abundance", " mg kg\u207b\u00b9"),
}
CATEGORICAL = ["Category (reference picture)", "RSC tile family", "State at 20\u00b0C",
               "Block", "Group", "Period"]
TREND_TYPES = {"Category (reference picture)": "category", "RSC tile family": "family",
               "State at 20\u00b0C": "state", "Block": "block", "Group": "group",
               "Period": "period", **{label: field for label, (field, _) in SCALES.items()}}
LOG_FIELDS = {"mass", "density", "crustal_abundance"}


def rgb(hexc: str) -> Tuple[int, int, int]:
    value = hexc.lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def hexs(triple: Sequence[float]) -> str:
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(round(v)))) for v in triple)


def mix(a: str, b: str, t: float) -> str:
    ca, cb = rgb(a), rgb(b)
    return hexs([ca[i] + (cb[i] - ca[i]) * t for i in range(3)])


def ramp_colour(t: float) -> str:
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    segment = t * (len(RAMP) - 1)
    i = min(int(segment), len(RAMP) - 2)
    return mix(RAMP[i], RAMP[i + 1], segment - i)


def _family_colours() -> Dict[str, str]:
    """Twelve muted hues for the RSC tile families - the picture has no per-family paint."""
    out = {}
    for i, code in enumerate(ed.FAMILIES):
        hue = i / len(ed.FAMILIES)
        red, green, blue = colorsys.hsv_to_rgb(hue, 0.34, 0.78)
        out[code] = hexs([red * 255, green * 255, blue * 255])
    return out


FAMILY_COLOURS = _family_colours()


def number(element: Dict[str, Any], field: str) -> Optional[float]:
    raw = str(element.get(field, "")).strip().strip("[]")
    try:
        return float(raw)
    except ValueError:
        return None


def scale_span(field: str) -> Tuple[float, float, bool]:
    values = [number(e, field) for e in ed.ELEMENTS]
    values = [v for v in values if v is not None]
    if field in LOG_FIELDS:
        values = [math.log10(v) if v > 0 else 0 for v in values]
    return min(values), max(values), field in LOG_FIELDS


def tile_colour(element: Dict[str, Any], kind: str) -> str:
    if kind == "category":
        return ed.CATEGORIES[ed.category_key_of(element)]["colour"]
    if kind == "family":
        return FAMILY_COLOURS.get(element["family"], UNKNOWN)
    if kind == "state":
        return STATE_COLOURS.get(element["state"], UNKNOWN)
    if kind == "block":
        return BLOCK_COLOURS.get(element["block"], UNKNOWN)
    if kind == "group":
        return ramp_colour((element["group"] - 1) / (GROUPS - 1)) if element["group"] else UNKNOWN
    if kind == "period":
        return ramp_colour((element["period"] - 1) / (PERIODS - 1))
    value = number(element, kind)
    if value is None:
        return UNKNOWN
    lo, hi, logged = scale_span(kind)
    if logged:
        value = math.log10(value) if value > 0 else 0
    return ramp_colour((value - lo) / (hi - lo)) if hi > lo else RAMP[-1]


def legend_items(kind: str) -> List[Tuple[str, str]]:
    if kind == "category":
        return [(ed.CATEGORIES[c]["colour"], ed.CATEGORIES[c]["label"])
                for c in ed.CATEGORY_ORDER]
    if kind == "family":
        return [(FAMILY_COLOURS[c], ed.FAMILIES[c]) for c in ed.FAMILIES]
    if kind == "state":
        seen = [(STATE_COLOURS[s], s) for s in ("Solid", "Liquid", "Gas")
                if any(e["state"] == s for e in ed.ELEMENTS)]
        if any(not e["state"] for e in ed.ELEMENTS):
            seen.append((UNKNOWN, "Unknown"))
        return seen
    if kind == "block":
        return [(BLOCK_COLOURS[b], ed.BLOCKS[b]) for b in ("s", "p", "d", "f")]
    if kind in ("group", "period"):
        stop = GROUPS if kind == "group" else PERIODS
        return [(ramp_colour(i / (stop - 1)), str(i + 1)) for i in range(stop)]
    lo, hi, logged = scale_span(kind)
    fmt = (lambda v: "%.4g" % (10 ** v)) if logged else (lambda v: "%.4g" % v)
    unit = SCALES[[label for label, (f, _) in SCALES.items() if f == kind][0]][1]
    items = [(ramp_colour(i / 5), "%s%s" % (fmt(lo + (hi - lo) * i / 5), unit if i == 5 else ""))
             for i in range(6)]
    items.append((UNKNOWN, "no value"))
    return items


# ---------------------------------------------------------------------------------------
# Styling - every rule scoped to .ptx / .st-key-ptx so the site chrome is untouched
# ---------------------------------------------------------------------------------------
def page_css() -> str:
    return """
<style>
.ptx-canvas {background:%(page)s; border-radius:14px; padding:20px 22px 24px;
 box-shadow:0 18px 40px rgba(0,0,0,.35);}
.ptx-canvas, .ptx-canvas * {font-family:%(hand)s;}
.ptx-canvas h1 {text-align:center; margin:.05em 0 .15em; font-weight:400; color:%(cream)s;
 letter-spacing:.05em; text-transform:uppercase; font-size:clamp(20px,3vw,38px);}
.ptx-canvas h1 .sm {font-size:.6em; letter-spacing:.16em;}
.ptx-canvas .ptx-sub {text-align:center; margin:0 0 1.1em; font-size:13px; color:%(cream)s;
 opacity:.72; letter-spacing:.06em;}
.ptx-grid {display:grid; grid-template-columns:repeat(%(groups)d,1fr); gap:4px;}
.ptx-gap {grid-column:1/-1; height:14px;}
.ptx-cell {aspect-ratio:35/36; border-radius:3px; padding:2px 4px 3px; overflow:hidden;
 display:flex; flex-direction:column; justify-content:space-between; text-decoration:none;}
a.ptx-cell:hover {transform:translateY(-2px) scale(1.05); box-shadow:0 6px 14px rgba(0,0,0,.45);
 outline:2px solid rgba(255,255,255,.55); z-index:2;}
.ptx-cell.dim {opacity:.18;}
.ptx-num {font-size:clamp(7px,.95vw,15px); line-height:1;}
.ptx-sym {text-align:center; font-size:clamp(11px,1.6vw,26px); line-height:1.05; font-weight:700;}
.ptx-nm {font-size:clamp(5px,.62vw,10px); line-height:1.05; text-transform:uppercase;
 white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}
.ptx-blank {background:transparent;}
.ptx-head {text-align:center; font-size:11px; color:%(cream)s; opacity:.7;
 font-family:%(serif)s;}
.ptx-legend {display:flex; flex-wrap:wrap; gap:6px 16px; font-size:12px; margin-top:18px;
 color:%(cream)s;}
.ptx-legend span {display:inline-flex; align-items:center; gap:6px;}
.ptx-legend i {width:16px; height:12px; border-radius:2px; display:inline-block;}
.ptx-sheet {background:#F4F1E8; color:#22262F; border-radius:10px; padding:14px 18px;
 font-family:%(serif)s;}
.ptx-sheet h2 {margin:0; font-size:30px; letter-spacing:.02em; color:#22262F;}
.ptx-sheet .z {opacity:.7; font-size:13px; margin:2px 0 12px;}
.ptx-sheet h3 {margin:16px 0 4px; font-size:18px; color:#3b4a63;}
.ptx-sheet p {margin:0 0 10px; line-height:1.5; font-size:15px;}
table.ptx-fact {width:100%%; border-collapse:collapse; font-family:%(serif)s; font-size:14px;}
table.ptx-fact td {border-bottom:1px solid #d9d4c5; padding:5px 8px; vertical-align:top;}
table.ptx-fact td:first-child {font-weight:700; width:34%%; color:#3b4a63;}
.ptx-bar {display:flex; align-items:center; gap:8px; margin:2px 0;
 font-family:%(serif)s; font-size:13px;}
.ptx-bar em {width:70px; text-align:right; font-style:normal; opacity:.85;}
.ptx-bar b {flex:0 0 auto; height:14px; border-radius:3px;}
.ptx-chip {display:inline-block; padding:2px 10px; border-radius:999px; font-size:12px;
 font-family:%(serif)s; background:rgba(112,178,181,.16); border:1px solid rgba(112,178,181,.5);}
.ptx-foot {font-size:11px; opacity:.6; margin-top:22px; font-family:%(serif)s; line-height:1.6;}
.st-key-ptx [data-testid="stTabs"] button p {font-family:%(hand)s;}
</style>
""" % {"page": PAGE, "cream": CREAM, "hand": HAND, "serif": SERIF, "groups": GROUPS}


def table_html(kind: str, third_line: str, needle: str = "",
               show_group_numbers: bool = False) -> str:
    """The reference picture as one CSS grid of tiles, links included."""
    placeholders = {(p["col"], p["row"]): p for p in SERIES_PLACEHOLDERS}
    table = grid()
    needle = needle.strip().lower()
    out: List[str] = ['<div class="ptx-grid">']
    if show_group_numbers:
        out += ['<div class="ptx-head">%s</div>' % (i + 1) for i in range(GROUPS)]

    def dimmed(element: Dict[str, Any]) -> bool:
        if not needle:
            return False
        hay = " ".join([element["name"], element["symbol"], str(element["number"]),
                        ed.labels(element["category"]), element["category_key"],
                        ed.FAMILIES[element["family"]],
                        ed.TYPES[element["type"]], element["state"], element["block"]]).lower()
        return needle not in hay

    for index in range(PERIODS + 2):
        if index == PERIODS:
            out.append('<div class="ptx-gap"></div>')
        for col in range(GROUPS):
            element, holder = table[index][col], placeholders.get((col, index))
            if element is None and holder is not None:
                colour = holder["colour"] if kind == "category" else \
                    tile_colour(ed.BY_NUMBER[holder["first"]], kind)
                out.append('<div class="ptx-cell" style="background:%s" title="%s series">'
                           '<div class="ptx-num">%s</div><div class="ptx-sym">&nbsp;</div>'
                           '<div class="ptx-nm">%s</div></div>'
                           % (colour, holder["bottom"].title(), holder["top"],
                              holder["bottom"]))
            elif element is None:
                out.append('<div class="ptx-cell ptx-blank"></div>')
            else:
                colour = tile_colour(element, kind)
                bottom = {"name": element["name"],
                          "mass": element["mass"].strip("[]") or "n/a",
                          "nothing": ""}[third_line]
                note = "%s, %s, Z=%d" % (element["group_label"] and "group %s"
                                         % element["group_label"],
                                         ed.labels(element["category"]), element["number"])
                out.append('<a class="ptx-cell%s" href="?el=%d" style="background:%s;color:%s" '
                           'title="%s - %s"><div class="ptx-num">%d</div>'
                           '<div class="ptx-sym">%s</div><div class="ptx-nm">%s</div></a>'
                           % (" dim" if dimmed(element) else "", element["number"], colour,
                              INK, element["name"], note, element["number"],
                              element["symbol"], bottom))
    out.append("</div>")
    return "".join(out)


def legend_html(kind: str) -> str:
    return '<div class="ptx-legend">' + "".join(
        '<span><i style="background:%s"></i>%s</span>' % (colour, html.escape(str(label)))
        for colour, label in legend_items(kind)) + "</div>"


# ---------------------------------------------------------------------------------------
# Element page content
# ---------------------------------------------------------------------------------------
def site_facts(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    """The fact box worded the way the RSC element page words it."""
    def triple(field: str) -> str:
        parts = []
        for unit, key in (("\u00b0C", field + "_c"), ("\u00b0F", field + "_f"),
                          ("K", field + "_k")):
            value = str(element.get(key, "")).strip()
            if value:
                parts.append("%s %s" % (value, unit) if unit == "K" else value + unit)
        return ", ".join(parts) or "Unknown"

    return [("Group", str(element["group_label"])),
            ("Period", str(element["period"])),
            ("Block", element["block"] or "Unknown"),
            ("Atomic number", str(element["number"])),
            ("State at 20\u00b0C", element["state"] or "Unknown"),
            ("Electron configuration", element["electron_configuration"]),
            ("Melting point", triple("melting_point")),
            ("Boiling point", triple("boiling_point")),
            ("Density (g cm\u22123)", element["density"] or "Unknown"),
            ("Relative atomic mass", element["mass"]),
            ("Key isotopes", element["key_isotopes"]),
            ("CAS number", element["cas_number"]),
            ("ChemSpider ID", str(element["chemspider_id"] or "not assigned"))]


def extra_properties(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    rows = [("Category", ed.labels(element["category"])),
            ("RSC tile family", ed.FAMILIES[element["family"]]),
            ("RSC metal/non-metal", ed.TYPES[element["type"]]),
            ("Common oxidation states", element["oxidation_states"])]
    skip = {"group", "group_label", "group_number", "period", "block", "category",
            "category_key", "family", "type", "state", "electron_configuration", "mass",
            "key_isotopes", "cas_number", "chemspider_id", "density", "oxidation_states",
            "melting_point_c", "melting_point_f", "melting_point_k",
            "boiling_point_c", "boiling_point_f", "boiling_point_k"}
    for field, label, unit in ed.EXTRA_FIELDS:
        if field in skip:
            continue
        value = str(element.get(field, "")).strip()
        if value:
            rows.append((label, value + unit))
    return rows


def facts_table(rows: Sequence[Tuple[str, str]]) -> str:
    """Two label/value pairs per row, like the site's fact box."""
    rows = [r for r in rows if r[1]]
    half = (len(rows) + 1) // 2
    left, right = rows[:half], rows[half:]
    right += [("", "")] * (len(left) - len(right))
    body = "".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                   % (html.escape(str(a)), html.escape(str(b)),
                      html.escape(str(c)), html.escape(str(d)))
                   for (a, b), (c, d) in zip(left, right))
    return '<table class="ptx-fact">%s</table>' % body


def section(title: str, body: str) -> str:
    if not body:
        body = "The RSC page carries no text for this element."
    return "<h3>%s</h3><p>%s</p>" % (html.escape(title), html.escape(body))


def trend_bars(field: str, unit: str) -> str:
    """A data trend without a plotting library: plain HTML bars."""
    pairs = []
    for element in ed.ELEMENTS:
        value = number(element, field)
        if value is not None:
            pairs.append((element["symbol"], value, tile_colour(element, field)))
    if not pairs:
        return "<p>No published values.</p>"
    lo, hi = min(v for _, v, _ in pairs), max(v for _, v, _ in pairs)
    span = (hi - lo) or 1.0
    return "".join('<div class="ptx-bar"><em>%s</em><b style="width:%.0fpx;background:%s"></b>'
                   '<span>%s%s</span></div>'
                   % (symbol, 4 + 116 * (value - lo) / span, colour, "%g" % value, unit)
                   for symbol, value, colour in pairs)


def kind_label_of(field: str) -> str:
    for label, (name, _) in SCALES.items():
        if name == field:
            return label
    return field


def element_page_html(element: Dict[str, Any]) -> str:
    """The element header (name, symbol, key line) as a self-contained panel."""
    colour = tile_colour(element, "category")
    return ('<div class="ptx-sheet" style="border-left:16px solid %s"><h2>%s '
            '<span style="opacity:.5"> %s </span></h2><div class="z">Atomic number %d '
            '&middot; relative atomic mass %s &middot; %s &middot; %s &middot; %s &middot; '
            '%s</div></div>'
            % (colour, html.escape(element["name"]), html.escape(element["symbol"]),
               element["number"], html.escape(element["mass"] or "unknown"),
               html.escape(ed.labels(element["category"])),
               html.escape(ed.FAMILIES[element["family"]]),
               html.escape(ed.TYPES[element["type"]]),
               html.escape(element["state"] or "state unknown")))


def element_detail(element: Dict[str, Any]) -> None:
    """Everything the RSC element page shows, laid out with Streamlit widgets."""
    st.markdown(element_page_html(element), unsafe_allow_html=True)

    if ui is not None:
        cards = st.columns(4, gap="small")
        for card, (label, value, unit) in zip(cards, (
                ("Atomic number", element["number"], ""),
                ("Relative atomic mass", element["mass"], "u"),
                ("Category", ed.labels(element["category"]), ""),
                ("State at 20\u00b0C", element["state"] or "Unknown", ""))):
            with card:
                ui.result_card(label, value, unit,
                               "Group %s" % (element["group_label"] or "f-block"))

    tabs = st.tabs(["Fact box", "Properties", "Uses and properties", "Biological role",
                    "Natural abundance", "History", "Name, picture, links", "Data trend"])
    with tabs[0]:
        st.markdown('<div class="ptx-sheet">%s</div>' % facts_table(site_facts(element)),
                    unsafe_allow_html=True)
        st.caption("RSC glossary: a group is a vertical column, a period a horizontal row, and "
                   "the block names the orbital type of the outer electrons "
                   "(sharp, principal, diffuse, fundamental).")
    with tabs[1]:
        st.markdown('<div class="ptx-sheet">%s</div>'
                    % facts_table(extra_properties(element)), unsafe_allow_html=True)
    with tabs[2]:
        st.markdown('<div class="ptx-sheet">%s%s</div>'
                    % (section("Appearance", element["appearance"]),
                       section("Uses", element["uses"])), unsafe_allow_html=True)
    with tabs[3]:
        st.markdown('<div class="ptx-sheet">%s</div>'
                    % section("Biological role", element["biological_role"]),
                    unsafe_allow_html=True)
    with tabs[4]:
        abundance = ""
        if element["crustal_abundance"]:
            abundance = "Crustal abundance reported by the RSC: %s mg kg\u207b\u00b9." % \
                        element["crustal_abundance"]
        st.markdown('<div class="ptx-sheet">%s%s</div>'
                    % (section("Natural abundance", element["natural_abundance"]),
                       section("Crustal abundance", abundance)), unsafe_allow_html=True)
    with tabs[5]:
        st.markdown('<div class="ptx-sheet">%s</div>' % section("History", element["history"]),
                    unsafe_allow_html=True)
    with tabs[6]:
        body = "".join(section(label, element.get(field, "")) for field, label in
                       (("origin_of_name", "Origin of the name"),
                        ("image_explanation", "Image explanation (Visual Elements)"),
                        ("allotropes", "Allotropes"),
                        ("discovery_year", "Discovery date"),
                        ("discovered_by", "Discovered by")))
        link = "https://periodic-table.rsc.org/element/%d/%s" % (
            element["number"], element["name"].lower())
        st.markdown('<div class="ptx-sheet">%s<p><a href="%s" target="_blank" rel="noopener">'
                    'open this element on periodic-table.rsc.org</a></p></div>' % (body, link),
                    unsafe_allow_html=True)
    with tabs[7]:
        labels = list(SCALES)
        label = st.selectbox("Property to trend", labels,
                             index=labels.index("Relative atomic mass"), key="pt_trend")
        field, unit = SCALES[label]
        st.markdown('<div class="ptx-sheet">%s</div>' % trend_bars(field, unit),
                    unsafe_allow_html=True)
        st.caption("Bars use the same colours as the '%s' tile view of this property."
                   % kind_label_of(field))


# ---------------------------------------------------------------------------------------
# Secondary views
# ---------------------------------------------------------------------------------------
def data_table_view() -> None:
    columns: Dict[str, List[Any]] = {k: [] for k in
                                     ("Z", "Symbol", "Name", "Mass", "Category", "RSC family",
                                      "Metal / non-metal", "Group", "Period", "Block",
                                      "State at 20C", "Electron configuration", "Melting C",
                                      "Boiling C", "Density", "CAS number")}
    for e in ed.ELEMENTS:
        columns["Z"].append(e["number"])
        columns["Symbol"].append(e["symbol"])
        columns["Name"].append(e["name"])
        columns["Mass"].append(e["mass"])
        columns["Category"].append(ed.labels(e["category"]))
        columns["RSC family"].append(ed.FAMILIES[e["family"]])
        columns["Metal / non-metal"].append(ed.TYPES[e["type"]])
        columns["Group"].append(e["group_label"])
        columns["Period"].append(e["period"])
        columns["Block"].append(e["block"])
        columns["State at 20C"].append(e["state"] or "Unknown")
        columns["Electron configuration"].append(e["electron_configuration"])
        columns["Melting C"].append(e["melting_point_c"])
        columns["Boiling C"].append(e["boiling_point_c"])
        columns["Density"].append(e["density"])
        columns["CAS number"].append(e["cas_number"])
    st.dataframe(columns, width="stretch", hide_index=True, height=600)


def categories_view() -> None:
    for cat in ed.CATEGORY_ORDER:
        members = ed.elements_in(cat)
        st.markdown('<div class="ptx-bar"><em style="width:210px">'
                    '<span style="display:inline-block;width:14px;height:14px;border-radius:3px;'
                    'background:%s"></span> %s</em><span>%d elements: %s</span></div>'
                    % (ed.CATEGORIES[cat]["colour"], ed.CATEGORIES[cat]["label"], len(members),
                       ", ".join(e["symbol"] for e in members)), unsafe_allow_html=True)
        st.caption(ed.CATEGORIES[cat]["note"])
    st.markdown("#### Series placeholders in the picture")
    for holder in SERIES_PLACEHOLDERS:
        st.caption("%s = %s (tiles coloured %s in the picture); the RSC site itself puts "
                   "element %d in group 3."
                   % (holder["top"], holder["bottom"], holder["colour"], holder["first"]))


def about_view() -> None:
    st.markdown(
        "<div class='ptx-sheet'><h3>Where the numbers come from</h3><p>%s, captured %s. "
        "<code>element_data.py</code> stores each element's fact box, its extra properties and "
        "the text of the RSC element page, with the British spellings (aluminium, caesium, "
        "sulfur) and the bracketed masses of the radioactive elements kept as published. The "
        "assistant on every page imports <code>ELEMENTS</code>, <code>find_element</code> and "
        "<code>search_elements</code> from the same module.</p>"
        "<h3>Where the colours come from</h3><p>The ten tile colours, the slate canvas and the "
        "cream heading were sampled pixel by pixel from the reference picture - the flat fill of "
        "all 118 cells, median per class. So hydrogen, carbon, nitrogen, oxygen, phosphorus, "
        "sulfur and selenium share one pink; fluorine through tennessine the halogen mauve; "
        "polonium sits with the metalloids, exactly as drawn.</p>"
        "<h3>Layout</h3><p>18 columns, 7 periods, the f-block as two rows of fifteen starting "
        "under group 4, and the group-3 placeholders 57-71 and 89-103. The RSC site itself puts "
        "lanthanum and actinium in group 3 with fourteen tiles below; this table follows the "
        "picture, while <code>group_label</code> still reports the RSC wording.</p>"
        "<h3>Only Streamlit</h3><p>No pandas, no plotting package, no CSS or JS files, no network "
        "calls. Tiles are ordinary links carrying <code>?el=&lt;Z&gt;</code>, read back through "
        "<code>st.query_params</code>, and the data-trend bars are HTML widths. This page never "
        "calls <code>st.set_page_config</code> and styles itself with <code>.ptx</code> classes, "
        "so it sits inside the site without touching the theme.</p></div>"
        % (ed.SOURCE, ed.CAPTURED), unsafe_allow_html=True)


# ---------------------------------------------------------------------------------------
# Library entry points (usable with no Streamlit runtime)
# ---------------------------------------------------------------------------------------
def render_periodic_table(colour_by: str = "category", third_line: str = "name",
                          needle: str = "", show_group_numbers: bool = False) -> str:
    """The table as a self-contained HTML/CSS grid string.

    `colour_by` takes any key of ``TREND_TYPES`` (category, family, state, block, group,
    period) or one of the numeric fields listed in ``SCALES``; a legend label works too.
    """
    kind = colour_by if colour_by in TREND_TYPES.values() else TREND_TYPES.get(
        colour_by, "category")
    return table_html(kind, third_line, needle, show_group_numbers)


def periodic_table_css() -> str:
    """The stylesheet the page injects, so the HTML above looks right anywhere."""
    return page_css()


def legend(colour_by: str = "category") -> List[Tuple[str, str]]:
    """(colour, label) pairs for the legend of a view."""
    return legend_items(colour_by if colour_by in TREND_TYPES.values()
                        else TREND_TYPES.get(colour_by, colour_by))


def element_page_rows(number_or_symbol: Any) -> List[Tuple[str, str]]:
    """The RSC fact box of one element as [(label, value)]."""
    return site_facts(ed.get(number_or_symbol) or {})


def in_streamlit() -> bool:
    try:
        from streamlit.runtime import exists
        return bool(exists())
    except Exception:  # pragma: no cover
        return False


# ---------------------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------------------
def picked_element() -> Dict[str, Any]:
    """The element to show: tile link first, then site state, then iron."""
    params = st.query_params
    if "el" in params:
        st.session_state["pt_element"] = params["el"]
        del params["el"]
    wanted = st.session_state.get("pt_element") or DEFAULT_ELEMENT
    try:
        wanted = int(wanted)
    except (TypeError, ValueError):
        pass
    return ed.find_element(wanted) or ed.get(DEFAULT_ELEMENT)


def _pick_changed() -> None:
    st.session_state["pt_element"] = st.session_state["pt_pick"].split()[0]


def main() -> None:
    """Render the Periodic Table page inside The Engineer's Hub."""
    if ui is not None:
        ui.setup_page(
            "chemistry",
            "Periodic Table of Elements",
            "All 118 chemical elements, their properties and their classification.",
            "\u269b\ufe0f",
            pills=["118 elements", "RSC data", "Search and explore"],
        )
    st.markdown(page_css(), unsafe_allow_html=True)

    with st.container(key="ptx"):
        controls = st.columns([1.35, 1.15, 1.2, 1.5], gap="small")
        with controls[0]:
            labels = CATEGORICAL + list(SCALES)
            kind_label = st.selectbox("Colour the tiles by", labels,
                                      index=labels.index(CATEGORICAL[0]), key="pt_colour_by")
            kind = TREND_TYPES[kind_label]
        with controls[1]:
            third = st.radio("Third line on a tile", ("name", "mass", "nothing"),
                             horizontal=True, key="pt_third")
        with controls[2]:
            needle = st.text_input("Filter (dims the rest)", "", key="pt_filter",
                                   placeholder="iron, O, 8, noble gas, s-block ...")
        with controls[3]:
            current = picked_element()
            options = ["%3d  %-2s %-16s %s" % (e["number"], e["symbol"], e["name"],
                                               ed.labels(e["category"])) for e in ed.ELEMENTS]
            st.selectbox("Jump to an element", options,
                         index=ed.ELEMENTS.index(current) if current in ed.ELEMENTS else 25,
                         key="pt_pick", on_change=_pick_changed)

        toggles = st.columns([1, 1, 1, 2], gap="small")
        with toggles[0]:
            show_title = st.checkbox("Show the heading", True, key="pt_show_title")
        with toggles[1]:
            show_legend = st.checkbox("Show the legend", True, key="pt_show_legend")
        with toggles[2]:
            show_groups = st.checkbox("Show group numbers", False, key="pt_show_groups")
        with toggles[3]:
            st.markdown("<div class='ptx-chip'>%d elements &middot; data: RSC periodic table "
                        "&middot; colours sampled from the reference chart</div>"
                        % ed.N_ELEMENTS, unsafe_allow_html=True)

        canvas = ['<div class="ptx-canvas">']
        if show_title:
            canvas.append('<h1>%s</h1>'
                          % TITLE.replace(" AND ", ' <span class="sm">AND</span> '))
        canvas.append('<p class="ptx-sub">%s</p>' % html.escape(
            "filter: %s" % needle if needle.strip() else
            "click a tile for its element page"))
        canvas.append(table_html(kind, third, needle, show_groups))
        if show_legend:
            canvas.append(legend_html(kind))
        canvas.append("</div>")
        st.markdown("".join(canvas), unsafe_allow_html=True)

        st.divider()
        element = picked_element()
        element_detail(element)

        st.divider()
        more = st.tabs(["All 118 elements", "Categories", "About the data"])
        with more[0]:
            data_table_view()
        with more[1]:
            categories_view()
        with more[2]:
            about_view()
        st.markdown("<div class='ptx-foot'>Data: %s, captured %s. Field names, section order and "
                    "the 'Unknown' wording follow that site; the grid, the two series "
                    "placeholders and the palette follow the reference image.</div>"
                    % (ed.SOURCE, ed.CAPTURED), unsafe_allow_html=True)


if __name__ in ("__main__", "__builtin__"):
    if in_streamlit():
        main()
    else:
        print("periodic_table.py is a Streamlit page. From the site root run:\n"
              "    streamlit run app.py        # the Hub, with this page in the nav\n"
              "    streamlit run views/periodic_table.py   # this page on its own")
