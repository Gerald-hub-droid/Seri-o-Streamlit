#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Interactive periodic table - a Streamlit app.

Run it with:

    streamlit run periodic_table.py

Two references shaped it:

* ``element_data.py`` holds the data of the Royal Society of Chemistry
  interactive periodic table (https://periodic-table.rsc.org/) - fact box,
  extra properties and the prose of every element page. Nothing here is
  hardcoded per element; the app reads all 118 records from that module.
* the look of the table copies the reference picture (the ThoughtCo "Element Names and
  Atomic Numbers" chart): slate page ``#3E4462``,
  cream hand-lettered heading, 18 columns x 7 periods, the group-3 series
  placeholders ("57-71 LANTHANOIDS", "89-103 ACTINOIDS") and the two f-block
  rows of fifteen tiles starting under group 4. Each tile paints the atomic
  number, the symbol and the name, in the ten tile colours sampled from the
  picture (see ``element_data.CATEGORIES``).

Only Streamlit and the Python standard library are used - no pandas, no
plotting libraries, no CSS/JS files, no network access. The tiles are plain
links carrying ``?el=<Z>``, which the app reads back through ``st.query_params``,
so clicking a tile opens its element page inside the app.
"""

from __future__ import annotations

import importlib
import importlib.util
import math
import os
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

import streamlit as st


def _load_element_data():
    """Find element_data.py whatever layout this file sits in.

    Works for `streamlit run periodic_table.py`, as a plain sibling module, and when both
    files are dropped into a package (e.g. ``core/element_data.py`` + ``core/periodic_table.py``
    imported as ``core.periodic_table``).
    """
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        import element_data as module
        return module
    except ImportError:
        pass
    if __package__:
        try:
            return importlib.import_module("%s.element_data" % __package__)
        except ImportError:
            pass
    sys.path.insert(0, here)
    try:
        return importlib.import_module("element_data")
    except ImportError:
        spec = importlib.util.spec_from_file_location(
            "element_data", os.path.join(here, "element_data.py"))
        if spec is None or spec.loader is None:
            raise ImportError("periodic_table.py needs element_data.py next to it "
                              "(nothing found in %r or on sys.path)." % here)
        module = importlib.util.module_from_spec(spec)
        sys.modules["element_data"] = module
        spec.loader.exec_module(module)
        return module


ed = _load_element_data()

# ---------------------------------------------------------------------------------------
# Geometry taken from the reference picture
# ---------------------------------------------------------------------------------------
GROUPS = 18
PERIODS = 7
SERIES_PLACEHOLDERS: Tuple[Dict[str, Any], ...] = (
    {"col": 2, "row": 5, "top": "57\u201371", "mid": "La\u2013Lu", "bottom": "LANTHANOIDS",
     "colour": "#92AB7E", "of": "lanthanide"},
    {"col": 2, "row": 6, "top": "89\u2013103", "mid": "Ac\u2013Lr", "bottom": "ACTINOIDS",
     "colour": "#8AAD7D", "of": "actinide"},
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
        return ed.CATEGORIES[element["category"]]["colour"]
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
    if kind in ("category", "family"):
        return [(ed.CATEGORIES[c]["colour"], ed.CATEGORIES[c]["label"])
                for c in ed.CATEGORY_ORDER]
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
# Styling
# ---------------------------------------------------------------------------------------
def page_css() -> str:
    return """
<style>
html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {background:%(page)s;}
[data-testid="stAppViewContainer"] {color:%(cream)s;}
h1, h2, h3, .stMarkdown, .stCaption, [data-testid="stSidebar"] * {font-family:%(hand)s;}
[data-testid="stSidebar"] {background:#343B56; border-right:1px solid #4c5578;}
h1.pt-title {text-align:center; margin:.1em 0 .2em; font-weight:400; color:#EFE8D8;
 letter-spacing:.05em; text-transform:uppercase; font-size:clamp(22px,3.2vw,42px);}
h1.pt-title .sm {font-size:.6em; letter-spacing:.16em;}
p.pt-sub {text-align:center; margin:0 0 1.1em; font-size:13px; opacity:.72; letter-spacing:.06em;}
.pt-grid {display:grid; grid-template-columns:repeat(%(groups)d,1fr); gap:4px;}
.pt-gap {grid-column:1/-1; height:14px;}
.pt-cell {aspect-ratio:35/36; border-radius:3px; padding:2px 4px 3px; overflow:hidden;
 display:flex; flex-direction:column; justify-content:space-between; text-decoration:none;}
.pt-cell:hover {transform:translateY(-2px) scale(1.05); box-shadow:0 6px 14px rgba(0,0,0,.45);
 outline:2px solid rgba(255,255,255,.55); z-index:2;}
.pt-cell.dim {opacity:.18;}
.pt-num {font-size:clamp(7px,.95vw,15px); line-height:1;}
.pt-sym {text-align:center; font-size:clamp(11px,1.6vw,26px); line-height:1.05; font-weight:700;}
.pt-nm {font-size:clamp(5px,.62vw,10px); line-height:1.05; text-transform:uppercase;
 white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}
.pt-blank {background:transparent;}
.pt-head {text-align:center; font-size:11px; opacity:.7; font-family:%(serif)s;}
.pt-legend {display:flex; flex-wrap:wrap; gap:6px 16px; font-size:12px; margin-top:18px;}
.pt-legend span {display:inline-flex; align-items:center; gap:6px;}
.pt-legend i {width:16px; height:12px; border-radius:2px; display:inline-block;}
table.fact {width:100%%; border-collapse:collapse; font-family:%(serif)s; font-size:14px;}
table.fact td {border-bottom:1px solid #d9d4c5; padding:5px 8px; vertical-align:top;}
table.fact td:first-child {font-weight:700; width:34%%; color:#3b4a63;}
.sheet {background:#F4F1E8; color:#22262F; border-radius:10px; padding:14px 18px;
 font-family:%(serif)s;}
.sheet h2 {margin:0; font-size:30px; letter-spacing:.02em;}
.sheet .z {opacity:.7; font-size:13px; margin:2px 0 12px;}
.sheet h3 {margin:16px 0 4px; font-size:18px; color:#3b4a63;}
.sheet p {margin:0 0 10px; line-height:1.5; font-size:15px;}
.bar {display:flex; align-items:center; gap:8px; margin:2px 0; font-family:%(serif)s; font-size:13px;}
.bar em {width:70px; text-align:right; font-style:normal; opacity:.85;}
.bar b {flex:0 0 auto; height:14px; border-radius:3px;}
[data-testid="stTabs"] button p {font-family:%(hand)s;}
footer.pt-foot {font-size:11px; opacity:.6; margin-top:24px; font-family:%(serif)s; line-height:1.6;}
</style>
""" % {"page": PAGE, "cream": CREAM, "hand": HAND, "serif": SERIF, "groups": GROUPS}


def table_html(kind: str, third_line: str, needle: str = "",
               show_group_numbers: bool = False) -> str:
    """The reference picture as one CSS grid of tiles, links included."""
    placeholders = {(p["col"], p["row"]): p for p in SERIES_PLACEHOLDERS}
    table = grid()
    needle = needle.strip().lower()
    out: List[str] = ['<div class="pt-grid">']
    if show_group_numbers:
        out += ['<div class="pt-head">%s</div>' % (i + 1) for i in range(GROUPS)]

    def dimmed(element: Dict[str, Any]) -> bool:
        if not needle:
            return False
        hay = " ".join([element["name"], element["symbol"], str(element["number"]),
                        ed.labels(element["category"]), ed.FAMILIES[element["family"]],
                        ed.TYPES[element["type"]], element["state"], element["block"]]).lower()
        return needle not in hay

    for index in range(PERIODS + 2):
        if index == PERIODS:
            out.append('<div class="pt-gap"></div>')
        for col in range(GROUPS):
            element, holder = table[index][col], placeholders.get((col, index))
            if element is None and holder is not None:
                colour = holder["colour"] if kind == "category" else \
                    tile_colour(ed.BY_NUMBER[57 if holder["of"] == "lanthanide" else 89], kind)
                out.append('<div class="pt-cell" style="background:%s" title="%s series">'
                           '<div class="pt-num">%s</div><div class="pt-sym">&nbsp;</div>'
                           '<div class="pt-nm">%s</div></div>'
                           % (colour, holder["bottom"].title(), holder["top"],
                              holder["bottom"]))
            elif element is None:
                out.append('<div class="pt-cell pt-blank"></div>')
            else:
                colour = tile_colour(element, kind)
                bottom = {"name": element["name"],
                          "mass": element["mass"].strip("[]") or "n/a",
                          "nothing": ""}[third_line]
                note = "%s, %s, Z=%d" % (element["group_label"] and "group %s"
                                         % element["group_label"],
                                         ed.labels(element["category"]), element["number"])
                out.append('<a class="pt-cell%s" href="?el=%d" style="background:%s;color:%s" '
                           'title="%s - %s"><div class="pt-num">%d</div>'
                           '<div class="pt-sym">%s</div><div class="pt-nm">%s</div></a>'
                           % (" dim" if dimmed(element) else "", element["number"], colour,
                              INK, element["name"], note, element["number"],
                              element["symbol"], bottom))
    out.append("</div>")
    return "".join(out)


def legend_html(kind: str) -> str:
    return '<div class="pt-legend">' + "".join(
        '<span><i style="background:%s"></i>%s</span>' % (colour, label)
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
    skip = {"group", "group_label", "period", "block", "category", "family", "type", "state",
            "electron_configuration", "mass", "key_isotopes", "cas_number", "chemspider_id",
            "density", "oxidation_states", "melting_point_c", "melting_point_f",
            "melting_point_k", "boiling_point_c", "boiling_point_f", "boiling_point_k"}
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
                   % (lk, lv, rk, rv) for (lk, lv), (rk, rv) in zip(left, right))
    return '<table class="fact">%s</table>' % body


def section(title: str, body: str) -> str:
    if not body:
        body = "The RSC page carries no text for this element."
    return "<h3>%s</h3><p>%s</p>" % (title, body)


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
    return "".join('<div class="bar"><em>%s</em><b style="width:%.0fpx;background:%s"></b>'
                   '<span>%s%s</span></div>'
                   % (symbol, 4 + 116 * (value - lo) / span, colour, "%g" % value, unit)
                   for symbol, value, colour in pairs)


def element_detail(element: Dict[str, Any]) -> None:
    """Everything the RSC element page shows, laid out with Streamlit widgets."""
    colour = tile_colour(element, "category")
    st.markdown(
        '<div class="sheet" style="border-left:16px solid %s"><h2>%s '
        '<span style="opacity:.5"> %s </span></h2><div class="z">Atomic number %d '
        '&middot; relative atomic mass %s &middot; %s &middot; %s &middot; %s</div></div>'
        % (colour, element["name"], element["symbol"], element["number"],
           element["mass"] or "unknown", ed.labels(element["category"]),
           ed.FAMILIES[element["family"]], ed.TYPES[element["type"]]),
        unsafe_allow_html=True)

    tabs = st.tabs(["Fact box", "Properties", "Uses and properties", "Biological role",
                    "Natural abundance", "History", "Name, picture, links", "Data trend"])
    with tabs[0]:
        st.markdown('<div class="sheet">%s</div>' % facts_table(site_facts(element)),
                    unsafe_allow_html=True)
        st.caption("RSC glossary: a group is a vertical column, a period a horizontal row, and "
                   "the block names the orbital type of the outer electrons "
                   "(sharp, principal, diffuse, fundamental).")
    with tabs[1]:
        st.markdown('<div class="sheet">%s</div>' % facts_table(extra_properties(element)),
                    unsafe_allow_html=True)
    with tabs[2]:
        st.markdown('<div class="sheet">%s%s</div>'
                    % (section("Appearance", element["appearance"]),
                       section("Uses", element["uses"])), unsafe_allow_html=True)
    with tabs[3]:
        st.markdown('<div class="sheet">%s</div>'
                    % section("Biological role", element["biological_role"]),
                    unsafe_allow_html=True)
    with tabs[4]:
        abundance = ""
        if element["crustal_abundance"]:
            abundance = "Crustal abundance reported by the RSC: %s mg kg\u207b\u00b9." % \
                        element["crustal_abundance"]
        st.markdown('<div class="sheet">%s%s</div>'
                    % (section("Natural abundance", element["natural_abundance"]),
                       section("Crustal abundance", abundance)), unsafe_allow_html=True)
    with tabs[5]:
        st.markdown('<div class="sheet">%s</div>' % section("History", element["history"]),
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
        st.markdown('<div class="sheet">%s<p><a href="%s" target="_blank" rel="noopener">'
                    'open this element on periodic-table.rsc.org</a></p></div>' % (body, link),
                    unsafe_allow_html=True)
    with tabs[7]:
        label = st.selectbox("Property to trend", list(SCALES), key="trend_property",
                             index=list(SCALES).index("Relative atomic mass"))
        field, unit = SCALES[label]
        st.markdown('<div class="sheet">%s</div>' % trend_bars(field, unit),
                    unsafe_allow_html=True)
        st.caption("Bars use the same colours as the '%s' tile view of this property."
                   % kind_label_of(field))


def kind_label_of(field: str) -> str:
    for label, (name, _) in SCALES.items():
        if name == field:
            return label
    return field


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
        st.markdown('<div class="bar"><em style="width:210px">'
                    '<span style="display:inline-block;width:14px;height:14px;border-radius:3px;'
                    'background:%s"></span> %s</em><span>%d elements: %s</span></div>'
                    % (ed.CATEGORIES[cat]["colour"], ed.CATEGORIES[cat]["label"], len(members),
                       ", ".join(e["symbol"] for e in members)), unsafe_allow_html=True)
        st.caption(ed.CATEGORIES[cat]["note"])
    st.markdown("<h3>Series placeholders in the picture</h3>")
    for holder in SERIES_PLACEHOLDERS:
        st.caption("%s = %s (tiles coloured %s in the picture)"
                   % (holder["top"], holder["bottom"], holder["colour"]))


def about_view() -> None:
    st.markdown(
        "<div class='sheet'><h3>Where the numbers come from</h3><p>%s, captured %s. "
        "<code>element_data.py</code> stores each element's fact box, its extra properties and "
        "the text of the RSC element page, with the British spellings (aluminium, caesium, "
        "sulfur) and the bracketed masses of the radioactive elements kept as published.</p>"
        "<h3>Where the colours come from</h3><p>The ten tile colours, the slate page and the "
        "cream heading were sampled pixel by pixel from the reference picture - the flat fill of "
        "all 118 cells, median per class. So hydrogen, carbon, nitrogen, oxygen, phosphorus, "
        "sulfur and selenium share one pink; fluorine through tennessine the halogen mauve; "
        "polonium sits with the metalloids, exactly as drawn.</p>"
        "<h3>Layout</h3><p>18 columns, 7 periods, the f-block as two rows of fifteen starting "
        "under group 4, and the group-3 placeholders 57-71 and 89-103. The RSC site itself puts "
        "lanthanum and actinium in group 3 with fourteen tiles below; this table follows the "
        "picture, while <code>group_label</code> still reports the RSC wording.</p>"
        "<h3>Only Streamlit</h3><p>No pandas, no plotting package, no CSS or JS files, no network "
        "calls. Tiles are ordinary links carrying <code>?el=&lt;Z&gt;</code>; the app reads them "
        "back through <code>st.query_params</code>, so a click opens that element's page. The "
        "data-trend bars are HTML widths, and the tables use Streamlit's own widgets.</p></div>"
        % (ed.SOURCE, ed.CAPTURED), unsafe_allow_html=True)


# ---------------------------------------------------------------------------------------
# App
# ---------------------------------------------------------------------------------------
def render_periodic_table(colour_by: str = "category", third_line: str = "name",
                          needle: str = "", show_group_numbers: bool = False) -> str:
    """The table as a self-contained HTML/CSS grid string (needs no Streamlit context).

    `colour_by` takes any key of ``TREND_TYPES``: category, family, state, block, group,
    period, or one of the numeric fields listed in ``SCALES``.
    """
    kind = TREND_TYPES.get(colour_by, colour_by if colour_by in TREND_TYPES else "category")
    return table_html(kind, third_line, needle, show_group_numbers)


def periodic_table_css() -> str:
    """The stylesheet the app injects, so the HTML above looks right anywhere."""
    return page_css()


def legend(colour_by: str = "category") -> List[Tuple[str, str]]:
    """(colour, label) pairs for the legend of a view."""
    return legend_items(TREND_TYPES.get(colour_by, colour_by))


def element_page_rows(number_or_symbol: Any) -> List[Tuple[str, str]]:
    """The RSC fact box of one element as [(label, value)]."""
    return site_facts(ed.get(number_or_symbol) or {})


def in_streamlit() -> bool:
    try:
        from streamlit.runtime import exists
        return bool(exists())
    except Exception:  # pragma: no cover
        return False


def picked_element() -> Dict[str, Any]:
    """Atomic number from the URL tile link, or from the sidebar pick-list."""
    params = st.query_params
    if "el" in params:
        st.session_state["selected"] = params["el"]
        del params["el"]
    return ed.get(st.session_state.get("selected", "26")) or ed.get("Fe")


def main() -> None:
    st.set_page_config(page_title="Periodic Table - element names and atomic numbers",
                       page_icon="\u269b", layout="wide", initial_sidebar_state="expanded")
    st.markdown(page_css(), unsafe_allow_html=True)

    if "selected" not in st.session_state:
        if "el" in st.query_params:
            st.session_state["selected"] = st.query_params["el"]
            del st.query_params["el"]
        else:
            st.session_state["selected"] = "26"

    with st.sidebar:
        st.markdown("## Periodic table")
        st.caption("%d elements, data from the RSC interactive periodic table, "
                   "colours sampled from the reference picture." % ed.N_ELEMENTS)
        labels = CATEGORICAL + list(SCALES)
        default = labels.index("Category (reference picture)")
        kind_label = st.selectbox("Colour the tiles by", labels, index=default)
        kind = TREND_TYPES[kind_label]
        st.session_state["kind"] = kind
        third = st.radio("Third line of a tile", ("name", "mass", "nothing"), index=0,
                         horizontal=True)
        show_title = st.checkbox("Show the heading", True)
        show_legend = st.checkbox("Show the legend", True)
        show_groups = st.checkbox("Show the group numbers", False)
        needle = st.text_input("Filter (dims the rest)", "",
                               placeholder="iron, O, 8, halogen, metalloid ...")
        st.divider()
        current = picked_element()
        index = ed.ELEMENTS.index(current) if current in ed.ELEMENTS else 25
        choice = st.selectbox("Jump to an element",
                              ["%3d  %-2s %-15s %s" % (e["number"], e["symbol"], e["name"],
                                                       ed.labels(e["category"]))
                               for e in ed.ELEMENTS], index=index)
        st.session_state["selected"] = choice.strip().split()[0]
        element = picked_element()
        st.divider()
        st.caption("Clicking a tile puts ?el=&lt;Z&gt; in the address bar and opens that "
                   "element below.")

    if show_title:
        st.markdown('<h1 class="pt-title">%s</h1>'
                    % TITLE.replace(" AND ", ' <span class="sm">AND</span> '),
                    unsafe_allow_html=True)
    st.markdown('<p class="pt-sub">%s</p>' % (needle and
              "filter: %s" % needle or
              "Click a tile for its element page - colours sampled from the reference picture"),
                unsafe_allow_html=True)

    st.markdown(table_html(kind, third, needle, show_groups), unsafe_allow_html=True)
    if show_legend:
        st.markdown(legend_html(kind), unsafe_allow_html=True)

    st.divider()
    element_detail(element)

    st.divider()
    more = st.tabs(["All 118 elements", "Categories", "About the data"])
    with more[0]:
        data_table_view()
    with more[1]:
        categories_view()
    with more[2]:
        about_view()
    st.markdown("<footer class='pt-foot'>Data: %s, captured %s. Field names, section order and "
                "the 'Unknown' wording follow that site; the grid, the two series placeholders "
                "and the palette follow the reference image.</footer>"
                % (ed.SOURCE, ed.CAPTURED), unsafe_allow_html=True)


if __name__ in ("__main__", "__builtin__"):
    if in_streamlit():
        main()
    else:
        print("periodic_table.py is a Streamlit app. Run it with:\n"
              "    streamlit run periodic_table.py")
