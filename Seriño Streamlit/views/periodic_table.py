#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Periodic Table - a Streamlit rendering of periodic-table.rsc.org.

The page follows https://periodic-table.rsc.org/ as it actually is:

* the site's own grid, read out of its markup: nine rows of eighteen cells, hydrogen at
  group 1 with helium across at group 18, **lanthanum at group 3 of period 6 and actinium
  at group 3 of period 7**, and the two series rows underneath holding the fourteen tiles
  58-71 and 90-103 starting under group 3 (``element_data.LAYOUT``);
* the site's tiles: the symbol centred in black with the atomic number below it in white,
  a colour gradient from a light tint at the top to a dark edge at the bottom, no name and
  no mass printed on the tile - the name, mass and state appear in a card on hover, as the
  site's pop-up does;
* the site's filter panels below the table - Classification (metal, non-metal, metalloid,
  unknown), the eighteen Groups with the family name and tooltip text each button carries,
  Blocks (s, p, d, f) and Periods (seven plus the lanthanide and actinide rows) - each of
  which highlights exactly the elements the site highlights;
* the element page in the site's section order: Fact box, Uses and properties, History,
  Atomic data (successive ionisation energies), Oxidation states and isotopes (with the
  isotope table and its decay key), Supply risk, Pressure and temperature data - advanced,
  Podcasts, and the Data trends the site graphs.

Only the colours come from somewhere else: they are the ones sampled from the reference
picture (the ThoughtCo "Element Names and Atomic Numbers" chart), per element in
``element_data.CATEGORIES`` and per RSC tile class in ``element_data.TILE_CLASSES``. The
site paints the same twelve classes with its own sprite hues; those are kept in
``rsc_hue`` for comparison, and the scheme is switchable on the page.

Only Streamlit and the standard library are used. Tiles are plain links carrying
``?el=<Z>``; the page also honours ``st.session_state["pt_element"]`` so a button elsewhere
on the site can deep-link to one element. Written as a view for The Engineer's Hub
(``views/periodic_table.py``): no ``st.set_page_config``, no private sidebar, all CSS scoped
to ``.ptx``. It also works on its own (``streamlit run views/periodic_table.py``) and can be
imported (``render_periodic_table()``, ``periodic_table_css()``, ``legend()``,
``element_page_rows()``, ``tile_class_of()``, ``filter_targets()``).
"""

from __future__ import annotations

import html
import importlib
import importlib.util
import os
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

import streamlit as st


def _load_element_data():
    """Import the element data module whatever layout this file sits in."""
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    if root not in sys.path:
        sys.path.insert(0, root)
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
    raise ImportError("periodic_table.py cannot find element_data.py (looked in %r and %r)."
                      % (here, os.path.join(root, "core")))


def _load_ui():
    """The site's shared helpers, or None when running outside the Hub."""
    try:
        from core import ui
        return ui
    except Exception:                     # pragma: no cover
        return None


ed = _load_element_data()
ui = _load_ui()

# ---------------------------------------------------------------------------------------
# Geometry and colours of the site's tiles
# ---------------------------------------------------------------------------------------
GROUPS = 18
ROWS = len(ed.LAYOUT)                       # 7 periods + 2 series rows
TILE_W, TILE_H = 50, 48                     # the site's .element box
SANS = 'Arial,Helvetica,sans-serif'

STATE_COLOURS = {"Solid": "#AD9B88", "Liquid": "#7FB0D0", "Gas": "#C7C0D8"}
DECAY_KEY: Tuple[Tuple[str, str], ...] = (
    ("y", "years"), ("d", "days"), ("h", "hours"), ("m", "minutes"), ("s", "seconds"),
    ("\u03b1", "alpha particle emission"), ("\u03b2", "negative beta (electron) emission"),
    ("\u03b2+", "positron emission"), ("EC", "orbital electron capture"),
    ("sf", "spontaneous fission"), ("\u03b2\u03b2", "double beta emission"),
    ("EC-EC", "double orbital electron capture"),
)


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


def tile_class_of(element_or_key: Any) -> Dict[str, Any]:
    """The site's tile class record (e_1..e_12) for an element, family or symbol."""
    element = element_or_key if isinstance(element_or_key, dict) else ed.get(element_or_key)
    family = element["family"] if element else str(element_or_key)
    return ed.TILE_CLASS_BY_FAMILY.get(family, ed.TILE_CLASSES[0])


def tile_colour(element: Dict[str, Any], scheme: str) -> str:
    """The tile colour: the picture's own class, or the picture colour of the RSC tile class."""
    if scheme == "picture":
        return ed.CATEGORIES[ed.category_key_of(element)]["colour"]
    return tile_class_of(element)["colour"]


def tile_shade(colour: str) -> Tuple[str, str]:
    """(light top, dark edge) to rebuild the gradient the site's sprite paints around a hue."""
    return mix(colour, "#FFFFFF", 0.55), mix(colour, "#000000", 0.45)


def legend_items(scheme: str) -> List[Tuple[str, str]]:
    if scheme == "picture":
        return [(ed.CATEGORIES[c]["colour"], ed.CATEGORIES[c]["label"]) for c in ed.CATEGORY_ORDER]
    return [(t["colour"], t["label"]) for t in ed.TILE_CLASSES]


# ---------------------------------------------------------------------------------------
# The filters, exactly as the site's panels define them
# ---------------------------------------------------------------------------------------
FILTERS: Dict[str, List[Dict[str, Any]]] = {
    "Classification": [{"label": c["label"], "key": "property:%s" % c["property"],
                        "numbers": c["elements"], "tip": c["description"]}
                       for c in ed.CLASSIFICATION_PANEL],
    "Groups": [{"label": str(g["group"]), "key": "group:%d" % g["group"],
                "numbers": g["elements"],
                "tip": ("%s. %s" % (g["title"], g["description"])) if g["title"] else g["description"]}
               for g in ed.GROUP_PANEL],
    "Blocks": [{"label": b["label"], "key": "block:%s" % b["block"],
                "numbers": b["elements"], "tip": b["description"]}
               for b in ed.BLOCK_PANEL],
    "Periods": [{"label": p["title"], "key": "period:%d" % p["group"],
                 "numbers": p["elements"], "tip": p["description"]}
                for p in ed.PERIOD_PANEL],
}
ALL_TARGETS: Dict[str, Dict[str, Any]] = {item["key"]: item
                                          for panel in FILTERS.values() for item in panel}


def filter_targets(keys: Sequence[str]) -> Optional[set]:
    """The atomic numbers the chosen filter buttons highlight, or None for no filter."""
    if not keys:
        return None
    wanted: set = set()
    for key in keys:
        wanted.update(ALL_TARGETS[key]["numbers"])
    return wanted


# ---------------------------------------------------------------------------------------
# Styling - scoped to .ptx / .st-key-ptx so nothing leaks into the rest of the site
# ---------------------------------------------------------------------------------------
def page_css() -> str:
    return """
<style>
.ptx-sitebar{display:flex;align-items:flex-end;justify-content:space-between;gap:16px;
 border-bottom:3px solid #b5121b;padding-bottom:6px;margin:2px 0 14px;font-family:%(sans)s;}
.ptx-sitebar .brand{font-size:26px;font-weight:700;color:#b5121b;letter-spacing:-.01em;}
.ptx-sitebar .brand small{display:block;font-size:11px;font-weight:400;color:#5b6470;
 letter-spacing:.14em;text-transform:uppercase;margin-top:2px;}
.ptx-sitebar .src{font-size:11px;color:#7a8394;text-align:right;line-height:1.5;}
.ptx-shell{max-width:1010px;}
.ptx-grid{display:grid;grid-template-columns:repeat(%(groups)d,1fr);gap:2px;}
.ptx-gap{grid-column:1/-1;height:12px;}
.ptx-gnum{text-align:center;font:bold 11px/1.6 %(sans)s;color:#4a5364;}
.ptx-cell{position:relative;aspect-ratio:%(w)d/%(h)d;border:1px solid rgba(0,0,0,.30);
 border-radius:2px;display:flex;flex-direction:column;align-items:center;justify-content:center;
 text-decoration:none;padding:0;overflow:visible;background:linear-gradient(180deg,var(--lt) 0%%,
 var(--c) 50%%,var(--dk) 64%%,var(--dk) 100%%);}
.ptx-sym{font:bold clamp(10px,1.45vw,18px)/1.1 %(sans)s;color:#000000;padding-top:6%%;}
.ptx-no{font:clamp(7px,.95vw,11px)/1.2 %(sans)s;color:#ffffff;margin-top:auto;
 padding-bottom:4%%;}
a.ptx-cell:hover,a.ptx-cell:focus{outline:2px solid #2f3a4b;outline-offset:0;z-index:6;}
.ptx-cell.dim{filter:grayscale(.9);opacity:.30;}
.ptx-cell.blank{background:none;border:none;}
.ptx-card{display:none;position:absolute;left:50%%;bottom:104%%;transform:translateX(-50%%);
 width:232px;background:#ffffff;color:#22262f;border:1px solid #8b93a1;border-radius:4px;
 box-shadow:0 12px 26px rgba(0,0,0,.35);padding:9px 11px;font:12px/1.5 %(sans)s;text-align:left;
 z-index:20;}
.ptx-card b{font-size:15px;}
.ptx-card .r{display:flex;justify-content:space-between;gap:10px;border-top:1px solid #e6e8ec;
 margin-top:5px;padding-top:4px;}
.ptx-card .r span{color:#68707c;}
.ptx-cell:hover .ptx-card,.ptx-cell:focus .ptx-card{display:block;}
.ptx-legend{display:flex;flex-wrap:wrap;gap:5px 15px;font:12px/1.6 %(sans)s;margin:14px 0 4px;}
.ptx-legend span{display:inline-flex;align-items:center;gap:6px;}
.ptx-legend i{width:16px;height:12px;border:1px solid rgba(0,0,0,.35);display:inline-block;}
.ptx-note{font:12px/1.6 %(sans)s;color:#68707c;}
.ptx-sheet{background:#ffffff;color:#22262f;border:1px solid #d7dbe2;border-radius:6px;
 padding:14px 16px;font:13px/1.5 %(sans)s;}
.ptx-sheet h2{margin:0 0 2px;font-size:26px;color:#1d232d;}
.ptx-sheet h3{margin:16px 0 5px;font-size:15px;color:#b5121b;text-transform:none;}
.ptx-sheet p{margin:0 0 9px;}
.ptx-tile{display:inline-flex;flex-direction:column;align-items:center;justify-content:center;
 width:74px;height:72px;border:1px solid rgba(0,0,0,.3);border-radius:3px;float:left;
 margin:0 14px 6px 0;background:linear-gradient(180deg,var(--lt) 0%%,var(--c) 50%%,var(--dk) 64%%,
 var(--dk) 100%%);}
.ptx-tile .s{font:bold 24px/1.1 %(sans)s;color:#000;}
.ptx-tile .n{font:11px/1.2 %(sans)s;color:#fff;}
table.ptx-fact{width:100%%;border-collapse:collapse;font:13px/1.45 %(sans)s;}
table.ptx-fact td{border:1px solid #dde1e7;padding:5px 7px;vertical-align:top;}
table.ptx-fact td.k{background:#f3f5f8;font-weight:700;width:25%%;color:#39404c;}
table.ptx-fact td.k2{background:#f3f5f8;font-weight:700;width:25%%;color:#39404c;}
.ptx-clear{display:inline-block;font:12px/1.4 %(sans)s;color:#b5121b;cursor:pointer;}
.ptx-bar{display:flex;align-items:center;gap:8px;margin:3px 0;font:13px %(sans)s;}
.ptx-bar em{width:96px;text-align:right;font-style:normal;color:#5b6470;}
.ptx-bar b{display:block;height:14px;border-radius:2px;background:#b5121b;}
.ptx-foot{font:11px/1.7 %(sans)s;color:#7a8394;margin-top:22px;border-top:1px solid #dfe3ea;
 padding-top:10px;}
.ptx-key{font:12px/1.6 %(sans)s;color:#5b6470;}
</style>
""" % {"groups": GROUPS, "w": TILE_W, "h": TILE_H, "sans": SANS}


def table_html(scheme: str = "picture", wanted: Optional[set] = None,
               selected: Optional[int] = None) -> str:
    """The site's table: nine rows of eighteen cells, tiles carrying symbol + number."""
    out: List[str] = ['<div class="ptx-grid">']
    out += ['<div class="ptx-gnum"%s>%s</div>' % (
        (' title="%s. %s"' % (html.escape(g["title"]), html.escape(g["description"]))
         if g["title"] else ' title="%s"' % html.escape(g["description"][:180])), g["group"])
        for g in ed.GROUP_PANEL]
    for index, row in enumerate(ed.LAYOUT):
        if index == 7:
            out.append('<div class="ptx-gap"></div>')
        for col in range(GROUPS):
            z = row[col]
            if z is None:
                out.append('<div class="ptx-cell blank"></div>')
                continue
            element = ed.BY_NUMBER[z]
            colour = tile_colour(element, scheme)
            light, dark = tile_shade(colour)
            dim = "" if (wanted is None or z in wanted) else " dim"
            if selected == z:
                dim += " sel"
            card = ('<span class="ptx-card"><b>%s</b> &nbsp;%s<div class="r"><span>Atomic '
                    'number</span>%d</div><div class="r"><span>Relative atomic mass</span>%s'
                    '</div><div class="r"><span>State at 20\u00b0C</span>%s</div>'
                    '<div class="r"><span>%s</span>%s</div></span>') % (
                html.escape(element["name"]), html.escape(element["symbol"]), z,
                html.escape(element["mass"] or "-"), html.escape(element["state"] or "Unknown"),
                html.escape(ed.FAMILIES[element["family"]]),
                html.escape(element["group_label"] or ""))
            out.append('<a class="ptx-cell%s" href="?el=%d" style="--c:%s;--lt:%s;--dk:%s" '
                       'title="%s"><span class="ptx-sym">%s</span>'
                       '<span class="ptx-no">%d</span>%s</a>'
                       % (dim, z, colour, light, dark, html.escape(element["name"]),
                          element["symbol"], z, card))
    out.append("</div>")
    return "".join(out)


def legend_html(scheme: str) -> str:
    title = ("The reference picture's ten classes, per element" if scheme == "picture"
             else "The site's twelve tile classes (e_1..e_12), painted with the picture's colours")
    return ('<div class="ptx-legend">' + "".join(
        '<span><i style="background:%s"></i>%s</span>' % (colour, html.escape(label))
        for colour, label in legend_items(scheme)) + '</div><div class="ptx-note">%s</div>'
        % html.escape(title))


# ---------------------------------------------------------------------------------------
# Element page
# ---------------------------------------------------------------------------------------
def _fmt_value(field: str, element: Dict[str, Any], unit: str = "") -> str:
    raw = element.get(field, "")
    if field == "chemspider_id":
        return str(raw) if raw else "not assigned"
    if raw in (None, ""):
        return "Unknown"
    if isinstance(raw, bool):
        return "Yes" if raw else "No"
    return "%s%s" % (raw, unit)


def fact_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    """The site's fact box, in the order its table prints it."""
    def triple(field: str) -> str:
        parts = []
        for unit, key in (("\u00b0C", field + "_c"), ("\u00b0F", field + "_f"), ("K", field + "_k")):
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


def properties_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    """The "Uses and properties" table: the site's four radius/affinity cells plus extras."""
    return [("Atomic radius, non-bonded (\u00c5)", _fmt_value("atomic_radius", element)),
            ("Covalent radius (\u00c5)", _fmt_value("covalent_radius", element)),
            ("Electron affinity (kJ mol\u22121)", _fmt_value("electron_affinity", element)),
            ("Electronegativity (Pauling scale)", _fmt_value("electronegativity", element)),
            ("Ionisation energies (kJ mol\u22121)",
             ed.ionisation_string(element["symbol"], 3) or "Unknown"),
            ("Common oxidation states", element["oxidation_states"] or "Unknown")]


def history_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    return [("Discovery date", element["discovery_year"] or element.get("discovery", "") or "Unknown"),
            ("Discovered by", element["discovered_by"] or "-"),
            ("Origin of the name", element["origin_of_name"] or "-"),
            ("Allotropes", element["allotropes"] or "-")]


def oxidation_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    return [("Common oxidation states", element["oxidation_states"] or "Unknown"),
            ("Important oxidation states", element.get("important_oxidation_states") or "-"),
            ("Key isotopes", element["key_isotopes"] or "-")]


def supply_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    return [("Relative supply risk", _fmt_value("relative_supply_risk", element)),
            ("Crustal abundance (ppm)", _fmt_value("crustal_abundance", element)),
            ("Recycling rate (%)", _fmt_value("recycling_rate", element)),
            ("Substitutability", _fmt_value("substitutability", element)),
            ("Production concentration (%)", _fmt_value("production_concentration", element)),
            ("Reserve distribution (%)", _fmt_value("reserve_distribution", element)),
            ("Top 3 producers", _fmt_value("top_producers", element)),
            ("Top 3 reserve holders", _fmt_value("top_reserve_holders", element)),
            ("Political stability of top producer", _fmt_value("political_stability_producer", element)),
            ("Political stability of top reserve holder",
             _fmt_value("political_stability_reserve_holder", element))]


def advanced_rows(element: Dict[str, Any]) -> List[Tuple[str, str]]:
    return [("Specific heat capacity (J kg\u22121 K\u22121)",
             _fmt_value("specific_heat_capacity", element)),
            ("Young's modulus (GPa)", _fmt_value("youngs_modulus", element)),
            ("Shear modulus (GPa)", _fmt_value("shear_modulus", element)),
            ("Bulk modulus (GPa)", _fmt_value("bulk_modulus", element)),
            ("Is sublime", "Yes" if element.get("is_sublime") else "No")]


def facts_table(rows: Sequence[Tuple[str, str]]) -> str:
    """Label/value pairs, two per row, the way the site's fact box prints them."""
    rows = list(rows)
    half = (len(rows) + 1) // 2
    left, right = rows[:half], rows[half:]
    right += [("", "")] * (len(left) - len(right))
    body = "".join(
        "<tr><td class=\"k\">%s</td><td>%s</td><td class=\"k2\">%s</td><td>%s</td></tr>"
        % (html.escape(str(a)), html.escape(str(b)), html.escape(str(c)), html.escape(str(d)))
        for (a, b), (c, d) in zip(left, right))
    return '<table class="ptx-fact">%s</table>' % body


def rows_table(rows: Sequence[Tuple[str, str]]) -> str:
    """One pair per row, for the panels the site sets out as a list."""
    body = "".join('<tr><td class="k">%s</td><td>%s</td></tr>'
                   % (html.escape(str(k)), html.escape(str(v))) for k, v in rows)
    return '<table class="ptx-fact">%s</table>' % body


def isotopes_table(element: Dict[str, Any]) -> str:
    """The site's isotope table: superscript mass number, abundance, half life, decay mode."""
    head = ('<tr><td class="k">Isotope</td><td class="k">Atomic mass</td>'
            '<td class="k">Natural abundance (%)</td><td class="k">Half life</td>'
            '<td class="k">Mode of decay</td></tr>')
    body = ""
    for iso in element.get("isotopes", ()):
        name, mass, abundance, decays, key = iso
        pretty = ed.isotope_html(name)
        paths = decays or [["-", "-"]]
        first = True
        for half_life, mode in paths:
            body += ("<tr><td>%s%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                     % (pretty, ' <span class="ptx-note">(key isotope)</span>' if key and first else "",
                        html.escape(mass or "-"), html.escape(abundance or "-"),
                        html.escape(half_life or "-"), html.escape(mode or "-")))
            first = False
    if not body:
        body = '<tr><td colspan="5">No isotopes are tabulated on the RSC page for this element.</td></tr>'
    key_html = ('<div class="ptx-key"><b>Key to modes of decay:</b> ' + "; ".join(
        "<b>%s</b> = %s" % (html.escape(a), html.escape(b)) for a, b in DECAY_KEY) + "</div>")
    return '<table class="ptx-fact">%s%s</table>%s' % (head, body, key_html)


def trend_bars(prop: str) -> str:
    """A data trend the way the site graphs it: one bar per element, in atomic number order."""
    values = ed.TRENDS[prop]["values"]
    unit = ed.TRENDS[prop]["unit"]
    pairs = []
    for e in ed.ELEMENTS:
        raw = str(values.get(e["symbol"], "")).strip()
        try:
            pairs.append((e["symbol"], float(raw), tile_colour(e, "picture")))
        except ValueError:
            continue
    if not pairs:
        return '<p class="ptx-note">The site publishes no values for this property.</p>'
    lo = min(v for _, v, _ in pairs)
    hi = max(v for _, v, _ in pairs)
    span = (hi - lo) or 1.0
    return "".join('<div class="ptx-bar"><em>%s</em><b style="width:%.0fpx;background:%s"></b>'
                   '<span>%g%s</span></div>'
                   % (symbol, 6 + 150 * (value - lo) / span, colour, value, unit)
                   for symbol, value, colour in pairs)


def prose(title: str, body: str) -> str:
    if not str(body).strip():
        body = "The RSC page carries no text here for this element."
    return "<h3>%s</h3><p>%s</p>" % (html.escape(title), html.escape(body).replace("\n", "<br>"))


def element_header(element: Dict[str, Any], scheme: str) -> str:
    colour = tile_colour(element, scheme)
    light, dark = tile_shade(colour)
    return ('<div class="ptx-sheet"><div class="ptx-tile" style="--c:%s;--lt:%s;--dk:%s">'
            '<span class="s">%s</span><span class="n">%d</span></div>'
            '<h2>%s</h2><p class="ptx-note">%s &middot; atomic number %d &middot; relative '
            'atomic mass %s &middot; %s &middot; group %s &middot; period %d &middot; %s block'
            '</p></div>'
            % (light, colour, dark, html.escape(element["symbol"]), element["number"],
               html.escape(element["name"]), html.escape(ed.FAMILIES[element["family"]]),
               element["number"], html.escape(element["mass"] or "unknown"),
               html.escape(ed.labels(element["category"])),
               html.escape(str(element["group_label"])), element["period"],
               html.escape(element["block"] or "?")))


def element_page(element: Dict[str, Any], scheme: str) -> None:
    """An element page, in the site's own section order."""
    st.markdown(element_header(element, scheme), unsafe_allow_html=True)
    tabs = st.tabs(list(ed.PAGE_SECTIONS[:7]) + ["Data trends"])
    with tabs[0]:
        st.markdown('<div class="ptx-sheet">%s<p class="ptx-note">ChemSpider is a free chemical '
                    'structure database.</p></div>' % facts_table(fact_rows(element)),
                    unsafe_allow_html=True)
    with tabs[1]:
        st.markdown('<div class="ptx-sheet">%s%s%s</div>'
                    % (prose("Appearance", element["appearance"]),
                       facts_table(properties_rows(element)),
                       prose("Uses", element["uses"]) + prose("Uses highlights",
                                                              element.get("uses_highlights", ""))),
                    unsafe_allow_html=True)
    with tabs[2]:
        st.markdown('<div class="ptx-sheet">%s%s</div>'
                    % (facts_table(history_rows(element)), prose("History", element["history"])),
                    unsafe_allow_html=True)
    with tabs[3]:
        rows = [("%d ionisation energy" % serial, "%s kJ mol\u22121%s" % (
            kj, " (%s eV)" % ev if ev else ""))
            for serial, kj, ev in element.get("ionisation_energies", ())]
        st.markdown('<div class="ptx-sheet">%s<p class="ptx-note">Values as published by the RSC '
                    'for the successive ionisation energies of %s.</p></div>'
                    % (rows_table(rows) if rows else '<p class="ptx-note">The RSC page lists no '
                       'ionisation energies for this element.</p>',
                       html.escape(element["name"])), unsafe_allow_html=True)
    with tabs[4]:
        st.markdown('<div class="ptx-sheet">%s<h3>Isotopes</h3>%s</div>'
                    % (facts_table(oxidation_rows(element)), isotopes_table(element)),
                    unsafe_allow_html=True)
    with tabs[5]:
        risk = element.get("relative_supply_risk")
        bar = ""
        try:
            bar = ('<div class="ptx-bar"><em>supply risk</em><b style="width:%.0fpx"></b>'
                   '<span>%s / 10</span></div>' % (14 * float(risk), risk))
        except (TypeError, ValueError):
            bar = ""
        st.markdown('<div class="ptx-sheet">%s%s<p class="ptx-note">The supply-risk figures are '
                    'the ones the site plots in its Supply risk panel; a blank means the page '
                    'publishes no value for it.</p></div>'
                    % (rows_table(supply_rows(element)), bar), unsafe_allow_html=True)
    with tabs[6]:
        st.markdown('<div class="ptx-sheet">%s%s<p class="ptx-note">Vapour pressure: the site '
                    'prints this row for every element and leaves it blank, so no value is '
                    'stored here.</p></div>'
                    % (rows_table(advanced_rows(element)),
                       prose("Applications", element.get("application", ""))),
                    unsafe_allow_html=True)
    with tabs[7]:
        labels = list(ed.TREND_ORDER)
        prop = st.selectbox("Property", labels, index=labels.index("MeltingPointC"),
                            key="pt_trend", format_func=lambda p: "%s%s" % (
                                ed.TRENDS[p]["label"], ed.TRENDS[p]["unit"]))
        st.markdown('<div class="ptx-sheet"><h3>%s%s</h3>%s</div>'
                    % (html.escape(ed.TRENDS[prop]["label"]), html.escape(ed.TRENDS[prop]["unit"]),
                       trend_bars(prop)), unsafe_allow_html=True)


# ---------------------------------------------------------------------------------------
# Library entry points (no Streamlit runtime needed)
# ---------------------------------------------------------------------------------------
def render_periodic_table(scheme: str = "picture", filter_keys: Sequence[str] = (),
                          selected: Optional[int] = None) -> str:
    """The site's table as one HTML string: `scheme` 'picture' or 'rsc', `filter_keys` the
    panel buttons to highlight (e.g. ['group:17'], ['block:p'])."""
    return table_html(scheme, filter_targets(list(filter_keys)), selected)


def periodic_table_css() -> str:
    """The stylesheet the page injects."""
    return page_css()


def legend(scheme: str = "picture") -> List[Tuple[str, str]]:
    return legend_items(scheme)


def element_page_rows(number_or_symbol: Any) -> List[Tuple[str, str]]:
    """The site's fact box for one element as [(label, value)]."""
    return fact_rows(ed.get(number_or_symbol) or {})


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
    wanted = st.session_state.get("pt_element") or 26
    try:
        wanted = int(wanted)
    except (TypeError, ValueError):
        pass
    return ed.find_element(wanted) or ed.get(26)


def _pick_changed() -> None:
    st.session_state["pt_element"] = st.session_state["pt_pick"].split()[0]


def main() -> None:
    if ui is not None:
        ui.setup_page("chemistry", "Periodic Table", "", "", header=False)
    st.markdown(page_css(), unsafe_allow_html=True)

    with st.container(key="ptx"):
        st.markdown(
            '<div class="ptx-sitebar"><div class="brand">Periodic Table'
            '<small>Element information, properties and uses</small></div>'
            '<div class="src">Data, layout and wording: %s<br>Tile colours: the reference '
            'picture, captured %s</div></div>' % (html.escape(ed.SOURCE), ed.CAPTURED),
            unsafe_allow_html=True)

        controls = st.columns([1.1, 1.5, 1.4], gap="small")
        with controls[0]:
            scheme_label = st.selectbox("Colour the tiles by",
                                        ["Reference picture classes", "RSC tile classes (e_1-e_12)"],
                                        index=0, key="pt_scheme")
            scheme = "picture" if scheme_label.startswith("Reference") else "rsc"
        with controls[1]:
            current = picked_element()
            options = ["%3d  %-2s %-16s %s" % (e["number"], e["symbol"], e["name"],
                                               ed.labels(e["category"])) for e in ed.ELEMENTS]
            st.selectbox("Open an element", options,
                         index=ed.ELEMENTS.index(current) if current in ed.ELEMENTS else 25,
                         key="pt_pick", on_change=_pick_changed)
        with controls[2]:
            st.markdown("<div class='ptx-note'>Clicking a tile opens its element page below and "
                        "puts <code>?el=&lt;Z&gt;</code> in the address bar. Hovering a tile "
                        "shows the card the site's pop-up shows.</div>", unsafe_allow_html=True)

        wanted: Optional[set] = None
        picked_keys: List[str] = []
        st.markdown("#### Filters")
        for panel_name in ("Classification", "Blocks", "Periods", "Groups"):
            items = FILTERS[panel_name]
            chosen = st.pills(panel_name, [i["label"] for i in items],
                              key="pt_pills_%s" % panel_name, selection_mode="single",
                              default=None,
                              help="Highlights the tiles the RSC page highlights for this button.")
            if chosen:
                item = next(i for i in items if i["label"] == chosen)
                picked_keys.append(item["key"])
                st.caption("%s \u2014 %s" % (chosen, item["tip"][:420]))
        if picked_keys:
            wanted = filter_targets(picked_keys)
            if st.button("Clear filters", key="pt_clear"):
                for panel_name in ("Classification", "Blocks", "Periods", "Groups"):
                    st.session_state.pop("pt_pills_%s" % panel_name, None)
                st.rerun()

        st.markdown(table_html(scheme, wanted, current["number"]), unsafe_allow_html=True)
        st.markdown(legend_html(scheme), unsafe_allow_html=True)
        st.markdown(
            "<div class='ptx-note'>The site paints its twelve tile classes from a sprite; this "
            "page paints the same twelve classes with the reference picture's ten colours, so "
            "nine tints cover them: hydrogen, pnictogens and chalcogens all take the non-metal "
            "pink, and boron family and carbon family both take the post-transition pale blue. "
            "The site's own hues are kept in <code>element_data.TILE_CLASSES[rsc_hue]</code> for "
            "comparison. Filter buttons from different panels combine.</div>",
            unsafe_allow_html=True)

        st.divider()
        element_page(current, scheme)

        st.divider()
        st.markdown("<div class='ptx-foot'>Data, field wording and layout: %s, captured %s. "
                    "Ionisation energies, isotope tables, supply-risk figures and the "
                    "trend values are the ones that page publishes. Tile colours were sampled "
                    "pixel by pixel from the reference chart, which is also where the ten-class "
                    "grouping comes from. <a href='https://periodic-table.rsc.org/'>periodic-table."
                    "rsc.org</a> is the source and remains the authority.</div>"
                    % (html.escape(ed.SOURCE), ed.CAPTURED), unsafe_allow_html=True)


if __name__ in ("__main__", "__builtin__"):
    if in_streamlit():
        main()
    else:
        print("periodic_table.py is a Streamlit page. From the site root run:\n"
              "    streamlit run app.py        # the Hub, with this page in the nav\n"
              "    streamlit run views/periodic_table.py   # this page on its own")
