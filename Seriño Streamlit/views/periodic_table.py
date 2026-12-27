"""Periodic table page for the Seriño Streamlit Hub — modelled on periodic-table.rsc.org.

Plain Streamlit and CSS only: no custom components, no JavaScript, no third-party charting. Every
node on the page is created by Streamlit, so a re-run replaces its own output and one render can
never leave a second table on the page.

What is copied from the site
---------------------------
* **Layout** — ``element_data.GRID``: eighteen columns, periods 1-7 with lanthanum and actinium
  sitting in group 3, and the two series rows separated underneath.
* **Tiles** — the site's proportions (50x48, black symbol over an atomic number in the darker
  foot) and its twelve class colours, sampled from the site's sprite ``Button_bdg.png``.
* **Detail inside the table** — clicking a tile opens the site's compact popup *inside the grid*:
  the element's symbol and number, four fact rows (key isotopes, electron configuration, density,
  first ionisation energy) and the supply-risk strip. A click is an in-place Streamlit re-run, so
  the page never reloads.
* **Filters** — dropdowns only. Colour mode, Classification, Group, Block, Period, State and
  Search; the chosen subset stays bright and everything else dims, using the site's own membership
  lists (so the f block is 58-71 plus 90-103, exactly as the site highlights it).

Extras the data supports
------------------------
The element page in the site's section order with a Bohr shell diagram, property trends, a
two-element compare, class counts, discovery eras and a CSV export.

``element_data`` is imported by module name, so this file works as ``views/periodic_table.py``
inside the app (``core.element_data``), when Streamlit runs it directly, or standalone.
"""

from __future__ import annotations

import html as _html
import importlib
import math
import os
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

try:  # normal case: running inside the app, which has already configured the page
    import streamlit as st
except ImportError:  # pragma: no cover
    raise SystemExit("This view needs Streamlit:  pip install streamlit")


#: every name this view reads off the data module.  An ``element_data.py`` from before the rewrite
#: lacks most of them, which is why a new view paired with an old data file used to die with a
#: bare ``AttributeError`` on line 1 of the page.
ED_REQUIRED = (
    "ELEMENTS", "BY_NUMBER", "GRID", "POSITIONS", "CLASSES", "CLASS_BY_CODE", "CLASSIFICATIONS",
    "CLASSIFICATION_BY_PROPERTY", "GROUPS", "GROUP_BY_NUMBER", "PERIODS", "BLOCKS",
    "BLOCK_BY_NAME", "CATEGORIES", "CATEGORY_LABEL_TO_KEY", "FACT_PAIRS", "TRENDS", "TREND_ORDER",
    "SERIES_START_ROW", "PHASE_COLOURS", "FIELDS", "get", "shells", "valence", "phase_at",
    "class_of", "members", "colour", "isotopes", "isotope_text", "discovery", "summary", "trend",
    "csv_rows", "ionisation_string",
)

#: columns the CSV export leads with, and the four state-of-matter colours
LEGACY_LEAD_FIELDS = (
    "number", "symbol", "name", "mass", "group_label", "period", "block", "state", "category",
    "electron_configuration", "density", "melting_point_c", "boiling_point_c",
    "first_ionisation_energy", "electronegativity", "relative_supply_risk",
)
LEGACY_PHASE_COLOURS = {
    "Solid": "#3E7CB1", "Liquid": "#E0A32E", "Gas": "#4FB477", "Unknown": "#8A94A6",
}


def _legacy_mix(base: str, other: str, weight: float) -> str:
    """Blend ``weight`` of ``base`` with the rest of ``other``; unparseable comes back unchanged.

    >>> _legacy_mix("#6FB1B5", "#000000", 0.65)
    '#487376'
    >>> _legacy_mix("x", "#000000", 0.5)
    'x'
    """
    try:
        a = [int(str(base).lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
        b = [int(str(other).lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
    except (ValueError, IndexError):
        return base
    return "#%02X%02X%02X" % tuple(round(x * weight + y * (1 - weight)) for x, y in zip(a, b))


def _adapt_legacy(mod) -> List[str]:
    """Teach a pre-rewrite ``core/element_data.py`` the names this view reads.

    The 118 records are byte-for-byte the same in both builds — only container names and a few
    helpers moved (``LAYOUT``→``GRID``, ``TILE_CLASSES``→``CLASSES``, ``colour_of``→``colour`` …),
    so everything missing can be rebuilt from data the old module already publishes.  Nothing is
    overwritten, so a current module passes through untouched.  Returns the names still missing.

    >>> import types
    >>> _adapt_legacy(types.SimpleNamespace(ELEMENTS=[]))  # a stub: reports, never crashes
    ['ELEMENTS (0 usable records, expected 118)']
    >>> class _Stub:  # an element record and the old panel names, nothing else
    ...     ELEMENTS = [{"number": 26, "symbol": "Fe", "name": "Iron", "mass": "55.845",
    ...                  "group": 8, "group_label": "8", "period": 4, "block": "d",
    ...                  "state": "Solid", "category": "Transition metal",
    ...                  "category_key": "transition-metal", "isotopes": [["^56Fe", "55.935",
    ...                  "91.754", [], True]], "discovery_year": "approx 3500BC"}]
    ...     @staticmethod
    ...     def get(key):
    ...         return key if isinstance(key, dict) else {"number": 26, "symbol": "Fe",
    ...             "name": "Iron", "state": "Solid", "category_key": "transition-metal",
    ...             "isotopes": [], "discovery_year": ""}
    ...     @staticmethod
    ...     def shells(key): return (2, 8, 14, 2)
    ...     @staticmethod
    ...     def valence_electrons(key): return 2
    ...     @staticmethod
    ...     def phase_at(key, kelvin): return "Liquid" if kelvin > 1000 else "Solid"
    ...     @staticmethod
    ...     def ionisation_string(key): return "1st 762.466"
    ...     TILE_CLASSES = [{"code": "e_4", "family": "transition-metal", "label": "Transition metals",
    ...                     "numbers": [26], "colour": "#6FB1B5",
    ...                     "rsc_hue": {"light": "#5BC2E7", "base": "#5BC2E7", "dark": "#166FB9"}}]
    ...     CATEGORIES = {"transition-metal": {"label": "Transition metal", "colour": "#6FB1B5"}}
    ...     CATEGORY_KEYS_BY_LABEL = {"Transition metal": "transition-metal"}
    >>> stub = _Stub()
    >>> missing = _adapt_legacy(stub)
    >>> [n for n in ("GRID", "CLASSES", "colour", "summary", "isotopes", "csv_rows") if n in missing]
    []
    >>> stub.summary(stub.ELEMENTS[0])["symbol"], stub.isotope_text("^56Fe")
    ('Fe', '<sup>56</sup>Fe')
    >>> stub.colour(stub.ELEMENTS[0])["light"], stub.colour(stub.ELEMENTS[0], "phase", 2000)["base"]
    ('#5BC2E7', '#E0A32E')
    >>> stub.members("class", "e_4"), stub.discovery(stub.ELEMENTS[0])
    ([26], (-3500, 'approx 3500BC'))
    """
    elements = list(getattr(mod, "ELEMENTS", []) or [])
    first = elements[0] if elements else {}
    # a current build already publishes every name the view reads; never write to it
    if hasattr(mod, "GRID") and hasattr(mod, "CLASSIFICATIONS"):
        return [name for name in ED_REQUIRED if not hasattr(mod, name)]

    # snapshot the old callables first: the wrappers below delegate to them, and they are about to
    # be replaced on the module, so reading them back off `mod` at call time would recurse
    raw_get = getattr(mod, "get", None)
    raw_shells = getattr(mod, "shells", None)
    raw_valence = getattr(mod, "valence_electrons", None)
    raw_phase = getattr(mod, "phase_at", None)
    raw_ionisation = getattr(mod, "ionisation_string", None)

    grid = list(getattr(mod, "LAYOUT", ()) or [])
    classes = list(getattr(mod, "TILE_CLASSES", ()) or [])
    panels = {
        "GRID": grid,
        "POSITIONS": getattr(mod, "POSITIONS", {}),
        "ELEMENTS": tuple(elements),
        "BY_NUMBER": {row.get("number"): row for row in elements},
        # the old BY_SYMBOL/BY_NAME are keyed differently (lower-case symbols), so rebuild them
        "BY_SYMBOL": {row.get("symbol"): row for row in elements},
        "BY_NAME": {str(row.get("name", "")).lower(): row for row in elements},
        "CLASSES": tuple(classes),
        "CLASS_BY_CODE": {entry.get("code"): entry for entry in classes},
        "CLASS_BY_FAMILY": getattr(mod, "TILE_CLASS_BY_FAMILY", None) or {
            entry.get("family"): entry for entry in classes
        },
        "CLASS_OF": {
            number: entry.get("code") for entry in classes for number in entry.get("numbers", ())
        },
        "CLASSIFICATIONS": getattr(mod, "CLASSIFICATION_PANEL", ()),
        "CLASSIFICATION_BY_PROPERTY": getattr(mod, "CLASSIFICATION_PANEL_BY_PROPERTY", {}),
        # GROUPS/PERIODS/BLOCKS exist in the old build with other meanings (18, 7, a dict), so these
        # come from the *_PANEL tuples, which are identical to the new containers
        "GROUPS": tuple(getattr(mod, "GROUP_PANEL", ()) or ()),
        "GROUP_BY_NUMBER": getattr(mod, "GROUP_PANEL_BY_GROUP", {}),
        "PERIODS": tuple(getattr(mod, "PERIOD_PANEL", ()) or ()),
        "BLOCKS": tuple(getattr(mod, "BLOCK_PANEL", ()) or ()),
        "BLOCK_BY_NAME": getattr(mod, "BLOCK_PANEL_BY_BLOCK", {}),
        "CATEGORIES": getattr(mod, "CATEGORIES", {}),
        "CATEGORY_LABEL_TO_KEY": getattr(mod, "CATEGORY_KEYS_BY_LABEL", None) or {
            label: key for key, label in (getattr(mod, "CATEGORY_LABELS", {}) or {}).items()
        },
        "FACT_PAIRS": tuple(getattr(mod, "FACT_BOX_PAIRS", ()) or ()),
        "TRENDS": getattr(mod, "TRENDS", {}),
        "TREND_ORDER": tuple(getattr(mod, "TREND_ORDER", ()) or ()),
        "PHASE_COLOURS": dict(LEGACY_PHASE_COLOURS),
        "SERIES_START_ROW": next(
            (index for index, row in enumerate(grid) if 58 in list(row or ())), 7
        ),
        "FIELDS": tuple(sorted(first)),
        "CSV_FIELDS": tuple(
            list(LEGACY_LEAD_FIELDS)
            + [key for key in sorted(first) if key not in LEGACY_LEAD_FIELDS]
        ),
    }

    def record(key: Any) -> Dict[str, Any]:
        if isinstance(key, dict):
            return key
        if callable(raw_get):
            return raw_get(key) or {}
        return panels["BY_NUMBER"].get(key) or panels["BY_SYMBOL"].get(str(key)) or {}

    def get(key: Any) -> Optional[Dict[str, Any]]:
        return record(key) or None

    def class_of(key: Any) -> Optional[Dict[str, Any]]:
        return panels["CLASS_BY_CODE"].get(panels["CLASS_OF"].get(record(key).get("number")))

    def members(field: str, value: Any = None) -> List[int]:
        if field == "block":
            entry = panels["BLOCK_BY_NAME"].get(str(value))
            return list(entry["elements"]) if entry else []
        if field == "group":
            entry = panels["GROUP_BY_NUMBER"].get(value) or panels["GROUP_BY_NUMBER"].get(_int(value))
            if entry and entry.get("elements"):
                return list(entry["elements"])
            return [row["number"] for row in elements if str(row.get("group")) == str(value)]
        if field == "period":
            entry = next(
                (row for row in panels["PERIODS"] if str(row.get("period")) == str(value)), None
            )
            return list(entry["elements"]) if entry else [
                row["number"] for row in elements if str(row.get("period")) == str(value)
            ]
        if field == "classification":
            entry = panels["CLASSIFICATION_BY_PROPERTY"].get(str(value))
            return list(entry["elements"]) if entry else []
        if field in ("class", "code"):
            entry = panels["CLASS_BY_CODE"].get(str(value)) or panels["CLASS_BY_FAMILY"].get(
                str(value)
            )
            return list(entry["numbers"]) if entry else []
        if field == "category":
            key = panels["CATEGORY_LABEL_TO_KEY"].get(str(value), str(value))
            return [row["number"] for row in elements if row.get("category_key") == key]
        if field == "state":
            return [row["number"] for row in elements if str(row.get("state")) == str(value)]
        return []

    def colour(key: Any, mode: str = "rsc", kelvin: float = 298.0) -> Dict[str, str]:
        entry = record(key)
        if not entry:
            return {"light": "#8A94A6", "base": "#8A94A6", "text": "#06101e", "dark": "#4A5361"}
        if mode == "phase":
            state = (raw_phase(entry, kelvin) if callable(raw_phase) else None) or "Unknown"
            base = panels["PHASE_COLOURS"].get(state, "#8A94A6")
            return {"light": base, "base": base, "text": "#ffffff", "dark": base}
        if mode == "chart":
            base = (panels["CATEGORIES"].get(entry.get("category_key")) or {}).get(
                "colour", "#8A94A6"
            )
            return {
                "light": base,
                "base": base,
                "text": "#06101e",
                "dark": _legacy_mix(base, "#000000", 0.65),
            }
        hue = (class_of(entry) or {}).get("rsc_hue") or {}
        return {
            "light": hue.get("light", "#8A94A6"),
            "base": hue.get("base", hue.get("light", "#8A94A6")),
            "text": "#06101e",
            "dark": hue.get("dark", "#4A5361"),
        }

    def shells(key: Any) -> Any:
        return raw_shells(record(key)) if callable(raw_shells) else ()

    def valence(key: Any) -> Any:
        return raw_valence(record(key)) if callable(raw_valence) else None

    def phase_at(key: Any, kelvin: float) -> Any:
        return raw_phase(record(key), kelvin) if callable(raw_phase) else None

    def ionisation_string(key: Any, upto: int = 3) -> str:
        # the old helper is keyed by symbol only; a record would raise "unhashable type: 'dict'"
        return (
            raw_ionisation(record(key).get("symbol", "")) if callable(raw_ionisation) else ""
        )

    def isotope_text(isotope: Any) -> str:
        text = str(isotope)
        if text.startswith("^"):
            index = 1
            while index < len(text) and text[index].isdigit():
                index += 1
            return "<sup>%s</sup>%s" % (text[1:index], text[index:])
        return text

    def isotopes(key: Any) -> List[List[Any]]:
        return [list(row) for row in (record(key).get("isotopes") or [])]

    def discovery(key: Any) -> Tuple[Optional[int], str]:
        raw = str(record(key).get("discovery_year", "")).strip()
        match = re.search(r"(\d{3,4})\s*(?:BC|BCE)", raw, re.I)
        if match:
            return -int(match.group(1)), raw
        match = re.search(r"(?<!\d)(1[5-9]\d{2}|20[0-2]\d)(?!\d)", raw)
        if match:
            return int(match.group(1)), raw
        return None, raw

    def trend(prop: str) -> Dict[str, Any]:
        entry = panels["TRENDS"].get(prop) or {}
        values = []
        for symbol, value in (entry.get("values") or {}).items():
            found = record(symbol)
            if found:
                values.append((symbol, found["number"], value))
        values.sort(key=lambda row: row[1])
        return {"label": entry.get("label", prop), "unit": entry.get("unit", ""), "values": values}

    def summary(key: Any) -> Dict[str, str]:
        entry = record(key)
        found = class_of(entry) or {}
        return {
            "name": str(entry.get("name", "")),
            "symbol": str(entry.get("symbol", "")),
            "number": str(entry.get("number", "")),
            "mass": str(entry.get("mass", "")),
            "class": str(found.get("label", "")),
            "category": str(entry.get("category", "")),
            "phase": str(entry.get("state", "")),
            "group": str(entry.get("group_label", "")),
            "period": str(entry.get("period", "")),
            "block": str(entry.get("block", "")),
            "configuration": str(entry.get("electron_configuration", "")),
            "shells": ", ".join(str(part) for part in shells(entry)),
            "valence": str(valence(entry)),
            "ionisation": ionisation_string(entry),
            "density": str(entry.get("density", "")),
            "risk": str(entry.get("relative_supply_risk", "")),
        }

    def csv_rows() -> str:
        import csv as _csv
        import io as _io

        buffer = _io.StringIO()
        writer = _csv.DictWriter(buffer, fieldnames=list(panels["CSV_FIELDS"]))
        writer.writeheader()
        for row in elements:
            writer.writerow(
                {key: str(row.get(key, "")).replace("\n", " ") for key in panels["CSV_FIELDS"]}
            )
        return buffer.getvalue()

    helpers = {
        "get": get, "class_of": class_of, "members": members, "colour": colour, "shells": shells,
        "valence": valence, "phase_at": phase_at, "ionisation_string": ionisation_string,
        "isotope_text": isotope_text, "isotopes": isotopes, "discovery": discovery,
        "trend": trend, "summary": summary, "csv_rows": csv_rows,
    }
    for name, value in list(panels.items()) + list(helpers.items()):
        setattr(mod, name, value)
    problems = [name for name in ED_REQUIRED if not hasattr(mod, name)]
    complete = all(row.get("symbol") and row.get("number") and row.get("name") for row in elements)
    if len(elements) != 118 or not complete:
        problems.insert(0, "ELEMENTS (%d usable records, expected 118)" % len(elements))
    return problems


def _int(value: Any) -> Optional[int]:
    try:
        return int(str(value))
    except (TypeError, ValueError):
        return None


def _load_element_data():
    """Import the data module, whatever it is called, and make sure the view can read it.

    A stale ``core/element_data.py`` (the pre-rewrite build) is adapted where the old module can
    supply the name, and reported by name where it cannot — far more useful than the bare
    ``AttributeError`` Streamlit Cloud hides behind a redacted error page.
    """
    module = None
    for name in ("core.element_data", "element_data"):
        try:
            module = importlib.import_module(name)
            break
        except ImportError:
            continue
    if module is None:
        here = os.path.dirname(os.path.abspath(__file__))
        for parent in (os.path.dirname(here), here):
            if parent not in sys.path:
                sys.path.insert(0, parent)
        try:
            module = importlib.import_module("core.element_data")
        except ImportError:
            module = importlib.import_module("element_data")
    missing = _adapt_legacy(module)
    if missing:
        raise RuntimeError(
            "views/periodic_table.py needs names that core/element_data.py does not publish: %s. "
            "The two files must come from the same build — upload the new element_data.py next to "
            "this view (it is about 1,400 lines and defines FIELDS with 65 entries) and redeploy."
            % ", ".join(missing)
        )
    return module


ed = _load_element_data()

# -----------------------------------------------------------------------------------------
# configuration
# -----------------------------------------------------------------------------------------
#: fallbacks equal to the Hub's .streamlit/config.toml, so the page is right when run alone
APP_DEFAULTS = {
    "bg": "#0b1120",
    "panel": "#111c33",
    "text": "#e2e8f0",
    "muted": "#94a3b8",
    "accent": "#3b82f6",
    "accent2": "#7dd3fc",
}
FONTS = '-apple-system,"Inter","Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif'
NONE = "All (no filter)"

#: the colour dropdown, mapped onto the scheme names ``ed.colour`` accepts
COLOUR_MODES = {
    "Authentic RSC classes": "rsc",
    "Reference-chart classes": "chart",
    "Phase at chosen temperature": "phase",
}
#: the element page's tabs, in the order the site prints its sections
PAGE_TABS = (
    ("fact", "Fact box"),
    ("uses", "Uses & properties"),
    ("history", "History"),
    ("atomic", "Atomic data"),
    ("isotopes", "Oxidation states & isotopes"),
    ("risk", "Supply risk"),
    ("advanced", "Pressure & temperature – advanced"),
)
#: the four rows the site shows in its popup, as (record field, label)
POPUP_ROWS = (
    ("key_isotopes", "Key isotopes"),
    ("electron_configuration", "Electron configuration"),
    ("density", "Density (g cm⁻³)"),
    ("first_ionisation_energy", "1st ionisation energy"),
)
DETAIL_SECTIONS = (
    ("uses", "Uses"),
    ("appearance", "Appearance"),
    ("image_explanation", "About the image"),
    ("biological_role", "Biological role"),
    ("natural_abundance", "Natural abundance"),
)
ATOMIC_FIELDS = (
    ("number", "Atomic number"),
    ("mass", "Relative atomic mass"),
    ("cas_number", "CAS number"),
    ("chemspider_id", "ChemSpider ID"),
    ("electron_configuration", "Electron configuration"),
    ("electronegativity", "Pauling electronegativity"),
    ("atomic_radius", "Atomic radius (Å)"),
    ("covalent_radius", "Covalent radius (Å)"),
    ("electron_affinity", "Electron affinity (kJ mol⁻¹)"),
    ("melting_point_k", "Melting point (K)"),
    ("boiling_point_k", "Boiling point (K)"),
    ("density", "Density (g cm⁻³)"),
)
RISK_FIELDS = (
    ("relative_supply_risk", "Relative supply risk (0–12)"),
    ("political_stability_producer", "Political stability of producers"),
    ("political_stability_reserve_holder", "Political stability of reserve holders"),
    ("production_concentration", "Production concentration"),
    ("reserve_distribution", "Reserve distribution"),
    ("top_producers", "Top producers"),
    ("top_reserve_holders", "Top reserve holders"),
    ("recycling_rate", "Recycling rate"),
    ("substitutability", "Substitutability"),
    ("crustal_abundance", "Crustal abundance (ppm)"),
)
ADVANCED_FIELDS = (
    ("specific_heat_capacity", "Specific heat capacity (J kg⁻¹ K⁻¹)"),
    ("molar_heat_capacity", "Molar heat capacity (J mol⁻¹ K⁻¹)"),
    ("youngs_modulus", "Young's modulus (GPa)"),
    ("shear_modulus", "Shear modulus (GPa)"),
    ("bulk_modulus", "Bulk modulus (GPa)"),
    ("oxidation_states", "Oxidation states"),
    ("important_oxidation_states", "Important oxidation states"),
    ("allotropes", "Allotropes"),
    ("application", "Main applications"),
    ("general_information", "General information"),
    ("melting_point_c", "Melting point (°C)"),
    ("melting_point_f", "Melting point (°F)"),
    ("boiling_point_c", "Boiling point (°C)"),
    ("boiling_point_f", "Boiling point (°F)"),
    ("source", "Source cited by the site"),
)
COMPARE_FIELDS = (
    ("mass", "Relative atomic mass"),
    ("group_label", "Group"),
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
    ("first_ionisation_energy", "1st ionisation energy"),
    ("oxidation_states", "Oxidation states"),
    ("relative_supply_risk", "Relative supply risk"),
    ("discovery_year", "Discovered"),
    ("discovered_by", "Discovery credit"),
)
ERAS = (
    ("Known since antiquity", -100000, 1400),
    ("1400 – 1700", 1400, 1700),
    ("1700 – 1800", 1700, 1800),
    ("1800 – 1900", 1800, 1900),
    ("1900 – 1950", 1900, 1950),
    ("1950 – 2016 (last new element)", 1950, 2200),
)
#: how many of the eighteen columns the popup spans, used to flip it left when needed
CARD_COLUMNS = 8
#: pixels between tiles, which the CSS repeats and the popup offsets compensate for
TILE_GAP = 3


# -----------------------------------------------------------------------------------------
# theme and colours
# -----------------------------------------------------------------------------------------
def theme() -> Dict[str, str]:
    """The Hub's colours, read from the live Streamlit theme.

    >>> theme()["bg"]
    '#0b1120'
    >>> theme()["accent"]
    '#3b82f6'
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
    out["accent2"] = mix(out["accent"], "#ffffff", 0.55)
    return out


def mix(colour: str, other: str, weight: float) -> str:
    """Blend two ``#rrggbb`` colours, ``weight`` of ``other``.

    >>> mix("#000000", "#ffffff", 0.5)
    '#808080'
    >>> mix("#5BC2E7", "#ffffff", 0.82)
    '#E1F4FB'
    >>> mix("nope", "#ffffff", 0.5)
    'nope'
    """
    try:
        a = [int(str(colour).lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
        b = [int(str(other).lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
    except (ValueError, IndexError):
        return colour
    return "#%02X%02X%02X" % tuple(round(x + (y - x) * weight) for x, y in zip(a, b))


def tile_colours(element: Dict[str, Any], mode: str = "rsc", kelvin: float = 298.0) -> Dict[str, str]:
    """An element's tile colours: ``light`` top, ``base`` fill, ``dark`` foot, ``text``.

    The stops follow the sprite, which is a flat class colour with a hard darker band along the
    bottom edge — not a smooth blend.

    >>> tile_colours(ed.BY_NUMBER[26])
    {'light': '#E1F4FB', 'base': '#5BC2E7', 'dark': '#166FB9', 'text': '#06101e'}
    >>> tile_colours(ed.BY_NUMBER[26], "phase", 2000)["base"]
    '#E0A32E'
    >>> tile_colours(ed.BY_NUMBER[104], "phase", 298)["base"]
    '#8A94A6'
    >>> tile_colours(ed.BY_NUMBER[3], "chart")["base"]
    '#AC9A87'
    """
    hue = ed.colour(element, mode, kelvin)
    if mode == "phase":
        base = hue["base"]
        return {
            "light": mix(base, "#ffffff", 0.3),
            "base": base,
            "dark": mix(base, "#000000", 0.28),
            "text": "#ffffff",
        }
    return {
        "light": mix(hue["light"], "#ffffff", 0.82),
        "base": hue["base"],
        "dark": hue["dark"],
        "text": "#06101e",
    }


def legend(mode: str) -> List[Tuple[str, str]]:
    """(label, colour) pairs for the key under the table.

    >>> len(legend("rsc")), len(legend("chart")), len(legend("phase"))
    (12, 10, 4)
    >>> legend("rsc")[0]
    ('Hydrogen', '#A3C7D2')
    >>> legend("phase")[0]
    ('Solid', '#3E7CB1')
    """
    if mode == "phase":
        return list(ed.PHASE_COLOURS.items())
    if mode == "chart":
        return [(entry["label"], entry["colour"]) for entry in ed.CATEGORIES.values()]
    return [(entry["label"], entry["rsc_hue"]["light"]) for entry in ed.CLASSES]


# -----------------------------------------------------------------------------------------
# filters
# -----------------------------------------------------------------------------------------
#: classification dropdown values, worded the way the site words them
CLASS_LABELS: Dict[str, str] = {entry["property"]: entry["label"] for entry in ed.CLASSIFICATIONS}

#: every filter key that narrows the table
FILTER_KEYS = ("search", "classification", "group", "block", "period", "state", "class_code")


def filter_numbers(picks: Dict[str, Any]) -> Optional[Set[int]]:
    """Which elements the filters select (intersected); ``None`` when nothing is filtered on.

    Membership comes from the site's own panel lists, not from a rule I invented: the f block is
    58-71 plus 90-103, and group 17 at gas is fluorine and chlorine only.

    >>> sorted(filter_numbers({"group": "17"}))
    [9, 17, 35, 53, 85, 117]
    >>> sorted(filter_numbers({"group": "17", "state": "Gas"}))
    [9, 17]
    >>> sorted(filter_numbers({"block": "f"}))[:2], len(filter_numbers({"block": "f"}))
    ([58, 59], 28)
    >>> sorted(filter_numbers({"period": "1"}))
    [1, 2]
    >>> len(filter_numbers({"classification": "non-metal"}))
    18
    >>> filter_numbers({}) is None, filter_numbers({"search": "   "}) is None, filter_numbers({"group": NONE}) is None
    (True, True, True)
    >>> sorted(filter_numbers({"search": "helium"}))
    [2]
    """
    numbers: Optional[Set[int]] = None

    def narrow(values: Sequence[int]) -> None:
        nonlocal numbers
        picked = set(int(value) for value in values)
        numbers = picked if numbers is None else numbers & picked

    if str(picks.get("group", NONE)) != NONE:
        narrow([row["number"] for row in ed.ELEMENTS if str(row["group"]) == str(picks["group"])])
    if str(picks.get("classification", NONE)) != NONE:
        narrow(ed.members("classification", picks["classification"]))
    if str(picks.get("block", NONE)) != NONE:
        narrow(ed.members("block", picks["block"]))
    if str(picks.get("period", NONE)) != NONE:
        narrow(ed.members("period", picks["period"]))
    if str(picks.get("class_code", NONE)) != NONE:
        narrow(ed.members("class", picks["class_code"]))
    if str(picks.get("state", NONE)) != NONE:
        narrow([row["number"] for row in ed.ELEMENTS if str(row["state"]) == str(picks["state"])])
    query = str(picks.get("search") or "").strip()
    if query:
        narrow([row["number"] for row in ed.search(query)])
    return numbers


def active_filters(picks: Dict[str, Any]) -> List[str]:
    """Words for the filters that are on, for the line under the table.

    >>> active_filters({"group": "17", "state": NONE})
    ['group 17']
    >>> active_filters({"classification": "non-metal"})
    ['class Non-metal']
    >>> active_filters({"search": "lead", "period": "3"})
    ['period 3', 'search "lead"']
    """
    words = []
    for key, label in (
        ("classification", "class"),
        ("group", "group"),
        ("block", "block"),
        ("period", "period"),
        ("state", "state"),
        ("class_code", "tile"),
    ):
        value = str(picks.get(key, NONE))
        if value != NONE:
            words.append("%s %s" % (label, CLASS_LABELS.get(value, value)))
    query = str(picks.get("search") or "").strip()
    if query:
        words.append('search "%s"' % query)
    return words


def colour_mode(picks: Dict[str, Any]) -> str:
    """The internal scheme name for whatever the Colour dropdown holds.

    >>> colour_mode({"colour": "Authentic RSC classes"}), colour_mode({"colour": "phase"})
    ('rsc', 'phase')
    >>> colour_mode({})
    'rsc'
    """
    value = picks.get("colour", "rsc")
    return COLOUR_MODES.get(str(value), str(value))


# -----------------------------------------------------------------------------------------
# the popup, placed inside the table
# -----------------------------------------------------------------------------------------
def popup_position(number: int, columns: int = 18, rows: int = 9, gap: int = TILE_GAP) -> str:
    """Where the popup opens, as a CSS ``calc()`` inside the table box.

    Percentages alone would drift, because the eighteen columns and nine rows are separated by
    ``gap`` pixels; the ``calc`` subtracts those gaps so the card lands exactly beside its tile.
    The card sits to the right of the tile, flips to the left near the edge, and lifts by three
    rows for the series rows so it stays inside the table.

    >>> popup_position(26)
    'left:calc(8*((100% - 51px)/18) + 24px);top:calc(3*((100% - 24px)/9) + 9px)'
    >>> popup_position(118)
    'left:calc(9*((100% - 51px)/18) + 27px);top:calc(3*((100% - 24px)/9) + 9px)'
    >>> popup_position(58)
    'left:calc(3*((100% - 51px)/18) + 9px);top:calc(4*((100% - 24px)/9) + 12px)'
    >>> popup_position(1)
    'left:calc(1*((100% - 51px)/18) + 3px);top:calc(0*((100% - 24px)/9) + 0px)'
    """
    column, row = ed.POSITIONS[number]
    left = column + 1 if column + CARD_COLUMNS + 1 <= columns else max(0, column - CARD_COLUMNS)
    top = max(0, row - 3) if row >= rows - 3 else row
    return (
        "left:calc(%d*((100%% - %dpx)/%d) + %dpx);top:calc(%d*((100%% - %dpx)/%d) + %dpx)"
        % (left, gap * (columns - 1), columns, gap * left, top, gap * (rows - 1), rows, gap * top)
    )


def popup_html(element: Dict[str, Any], mode: str = "rsc", kelvin: float = 298.0) -> str:
    """The site's in-table popup as markup: symbol, four fact rows, supply risk.

    >>> card = popup_html(ed.BY_NUMBER[26])
    >>> card.count("<tr>")
    4
    >>> "762.466" in card and "7.87" in card and "5.2" in card
    True
    >>> "55.845 u" in card
    True
    >>> "not published" in popup_html(ed.BY_NUMBER[104])
    True
    >>> "ptx-risk" in popup_html(ed.BY_NUMBER[92])
    True
    >>> "ptx-risk" in popup_html(ed.BY_NUMBER[1])
    False
    """
    rows = "".join(
        "<tr><th>%s</th><td>%s</td></tr>"
        % (
            _esc(label),
            _esc(value) if (value := str(element.get(field, "")).strip()) else "<i>not published</i>",
        )
        for field, label in POPUP_ROWS
    )
    risk = element.get("relative_supply_risk")
    value = _number(risk)
    risk_html = ""
    if value is not None:
        share = max(0.0, min(100.0, value / 12 * 100))
        risk_html = (
            "<div class='ptx-risk'><span>Supply risk</span>"
            "<div class='ptx-risk-bar'><i style='left:%.1f%%'></i></div>"
            "<b>%s / 12</b></div>" % (share, _esc(risk))
        )
    phase = ed.phase_at(element, kelvin) or str(element.get("state") or "phase not stated")
    return (
        "<div class='ptx-popup' style='%s'>"
        "<div class='ptx-popup-head'><b>%s <em>%s</em></b>"
        "<span>%s &middot; %s u &middot; %s at %.0f K</span></div>"
        "<table class='ptx-popup-rows'>%s</table>%s</div>"
        % (
            popup_position(element["number"]),
            _esc(element["symbol"]),
            element["number"],
            _esc(element["name"]),
            _esc(element.get("mass") or "—"),
            _esc(phase.lower()),
            kelvin,
            rows,
            risk_html,
        )
    )


def _number(value: Any) -> Optional[float]:
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return None


# -----------------------------------------------------------------------------------------
# CSS
# -----------------------------------------------------------------------------------------
def tiles_css(picks: Dict[str, Any]) -> str:
    """One rule per tile: sprite colours, number, name, mass, and dimming when filtered out.

    Tiles are ``st.button`` widgets keyed ``pt_tile_<number>``; Streamlit puts that key on the
    widget's own container as ``.st-key-pt_tile_<number>``, which is what these rules target.

    >>> css = tiles_css({"selected": 26, "temperature": 298.0})
    >>> css.count("button::after{content:")
    118
    >>> ".st-key-pt_tile_26 button::after{content:'26'}" in css
    True
    >>> ".st-key-pt_tile_26 button::before{content:'Iron\\A 55.845'}" in css
    True
    >>> css.count("button::before{content:")
    118
    >>> "opacity:.16" in css
    False
    >>> "opacity:.16" in tiles_css({"group": "17", "temperature": 298.0})
    True
    >>> tiles_css({"group": "17", "temperature": 298.0}).count("opacity:.16")
    112
    >>> "@@" in css
    False
    """
    t = theme()
    mode = colour_mode(picks)
    kelvin = float(picks.get("temperature", 298.0))
    bright = filter_numbers(picks)
    selected = int(picks.get("selected", 26))
    parts = []
    for element in ed.ELEMENTS:
        number = element["number"]
        colours = tile_colours(element, mode, kelvin)
        rule = ".st-key-pt_tile_%d button{background:linear-gradient(178deg,%s 0%%,%s 13%%,%s 76%%,%s 88%%,%s 100%%);color:%s;" % (
            number,
            colours["light"],
            colours["base"],
            colours["base"],
            colours["dark"],
            colours["dark"],
            colours["text"],
        )
        if bright is not None and number not in bright:
            rule += "opacity:.16;filter:grayscale(.72);"
        if number == selected:
            rule += "box-shadow:0 0 0 2px %s,0 0 0 4px %s;" % (t["bg"], t["accent2"])
        rule += "}"
        rule += ".st-key-pt_tile_%d button::after{content:'%d'}" % (number, number)
        rule += ".st-key-pt_tile_%d button::before{content:'%s\\A %s'}" % (
            number,
            element["name"],
            element.get("mass") or "—",
        )
        parts.append(rule)
    return "".join(parts)


_PAGE_CSS = """
/* ---- full-bleed with even margins, the way core/ui.py does its hero band ---- */
.st-key-pt_shell{margin-left:calc(50% - 50vw + 26px);margin-right:calc(50% - 50vw + 26px);
  max-width:min(1580px,calc(100vw - 52px))}
@media (max-width:900px){.st-key-pt_shell{margin-left:10px;margin-right:10px}}
.st-key-pt_shell [data-testid="stVerticalBlock"]{gap:.55rem}

/* ---- tiles: 18 columns, 50x48, no widget chrome ---- */
.st-key-pt_table [data-testid="stHorizontalBlock"]{gap:3px!important;margin:0}
.st-key-pt_table [data-testid="stVerticalBlock"]{gap:3px;position:relative}
.st-key-pt_table [data-testid="stElementContainer"]{margin:0;padding:0}
.st-key-pt_heads [data-testid="stElementContainer"]{margin-bottom:3px}
[class*="st-key-pt_tile_"],[data-testid="stColumn"]{padding:0}
[class*="st-key-pt_tile_"]{margin:0!important}
[class*="st-key-pt_tile_"] button{width:100%;aspect-ratio:50/48;height:auto;min-height:0;
  border:none;border-radius:3px;padding:0;margin:0;position:relative;display:block;
  font-weight:700;line-height:1;font-size:clamp(11px,1.25vw,22px);box-shadow:none;
  text-align:center;transition:transform .12s ease,filter .12s ease}
[class*="st-key-pt_tile_"] button p{font-size:inherit;font-weight:inherit;color:inherit;margin:0;
  padding-top:clamp(9px,1vw,20px)}
[class*="st-key-pt_tile_"] button:hover{transform:translateY(-2px);filter:brightness(1.07);z-index:3}
[class*="st-key-pt_tile_"] button:active{transform:translateY(0)}
/* the site prints four things on a tile: atomic number, symbol, name, relative atomic mass.  The
   symbol is the Streamlit button label, the other three are drawn by CSS, so there is no
   JavaScript and nothing that could be appended twice. */
[class*="st-key-pt_tile_"] button::after{position:absolute;left:7%;top:5%;text-align:left;
  font-size:clamp(6.5px,.6vw,11px);font-weight:500;color:#fff;letter-spacing:.02em;
  text-shadow:0 1px 1px rgba(2,6,23,.45)}
[class*="st-key-pt_tile_"] button::before{position:absolute;left:1px;right:1px;bottom:4%;
  text-align:center;white-space:pre;line-height:1.25;font-weight:500;overflow:hidden;
  font-size:clamp(5px,.5vw,9.5px);color:#fff;text-shadow:0 1px 1px rgba(2,6,23,.4)}
.ptx .ptx-gap{height:12px}
.st-key-pt_heads [data-testid="stColumn"] > div{text-align:center;font-size:clamp(8px,.62vw,11.5px);
  color:@@MUTED@@;letter-spacing:.02em}

/* ---- the popup, absolutely placed inside the table box ---- */
.ptx-popup{position:absolute;z-index:20;width:min(430px,44%);background:@@PANEL@@;
  border:1px solid rgba(96,165,250,.34);border-radius:11px;padding:9px 11px 10px;color:@@TEXT@@;
  box-shadow:0 16px 40px rgba(2,6,23,.75);font-family:@@FONTS@@}
.ptx-popup-head{display:grid;gap:2px;padding-bottom:7px;border-bottom:1px solid rgba(148,163,184,.16)}
.ptx-popup-head b{font-size:clamp(17px,1.45vw,24px);line-height:1.1;font-weight:700}
.ptx-popup-head b em{font-size:.62em;font-weight:500;opacity:.8;font-style:normal;margin-left:6px}
.ptx-popup-head span{font-size:.7rem;color:@@MUTED@@}
.ptx-popup-rows{width:100%;border-collapse:collapse;font-size:.74rem;margin-top:4px}
.ptx-popup-rows th{text-align:left;font-weight:500;color:@@MUTED@@;width:44%;padding:3px 8px 3px 0;
  vertical-align:top;border-bottom:1px solid rgba(148,163,184,.1)}
.ptx-popup-rows td{padding:3px 0;vertical-align:top;border-bottom:1px solid rgba(148,163,184,.1)}
.ptx-popup-rows tr:last-child th,.ptx-popup-rows tr:last-child td{border-bottom:none}
.ptx-risk{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:8px;margin-top:7px;
  font-size:.62rem;letter-spacing:.06em;text-transform:uppercase;color:@@MUTED@@}
.ptx-risk-bar{position:relative;height:6px;border-radius:4px;
  background:linear-gradient(90deg,#4FB477,#E0A32E 55%,#E05252)}
.ptx-risk-bar i{position:absolute;top:-2px;width:2px;height:10px;background:@@TEXT@@;border-radius:1px}
.ptx-risk b{font-size:.7rem;letter-spacing:0;text-transform:none;color:@@TEXT@@}

/* ---- page chrome ---- */
.ptx h2{font-size:1.15rem;margin:0;color:@@TEXT@@;font-weight:650}
.ptx h3{font-size:.76rem;margin:.5rem 0 .28rem;text-transform:uppercase;letter-spacing:.075em;
  color:@@MUTED@@;font-weight:700}
.ptx .ptx-cap{color:@@MUTED@@;font-size:.71rem;line-height:1.5;max-width:78ch}
.ptx .ptx-cap b{color:@@TEXT@@;font-weight:600}
.ptx .ptx-line{color:@@MUTED@@;font-size:.74rem;margin:.1rem 0}
.ptx .ptx-line b{color:@@TEXT@@}
.ptx .ptx-legend{display:flex;flex-wrap:wrap;gap:3px 12px;align-items:center}
.ptx .ptx-legend span{display:inline-flex;align-items:center;gap:5px;font-size:.68rem;color:@@TEXT@@;
  white-space:nowrap}
.ptx .ptx-legend i{width:12px;height:12px;border-radius:3px;border:1px solid rgba(255,255,255,.3)}
.ptx .ptx-hero{display:flex;align-items:center;gap:14px}
.ptx .ptx-chip{min-width:62px;padding:6px 4px 3px;border-radius:4px;text-align:center;
  border:1px solid rgba(6,12,24,.5);
  background:linear-gradient(178deg,var(--lt) 0%,var(--c) 13%,var(--c) 76%,var(--dk) 88%,var(--dk) 100%)}
.ptx .ptx-chip b{display:block;font-size:1.25rem;line-height:1.05;color:#06101e}
.ptx .ptx-chip i{display:block;font-style:normal;font-size:.7rem;color:#fff}
.ptx .ptx-name{color:@@TEXT@@}
.ptx .ptx-sub{color:@@MUTED@@;font-size:.71rem}
.ptx .ptx-rows{font-size:.74rem;border-collapse:collapse;width:100%}
.ptx .ptx-rows th,.ptx .ptx-rows td{text-align:left;padding:.18rem .5rem;vertical-align:top;
  border-bottom:1px solid rgba(148,163,184,.13)}
.ptx .ptx-rows th{color:@@MUTED@@;font-weight:600}
.ptx .ptx-rows tbody tr:hover td,.ptx .ptx-rows tbody tr:hover th{background:rgba(59,130,246,.12)}
.ptx .ptx-prose{font-size:.79rem;line-height:1.5;color:@@TEXT@@;margin:.26rem 0}
.ptx .pill{display:inline-block;margin:1px 4px 1px 0;padding:2px 9px;border:1px solid rgba(96,165,250,.32);
  border-radius:999px;font-size:.68rem;color:@@TEXT@@;background:rgba(59,130,246,.12)}
.ptx .ptx-note{color:@@MUTED@@;font-size:.69rem;margin:.3rem 0 0}
.ptx .ptx-missing{color:@@MUTED@@;font-style:italic}
.ptx .ptx-bars{display:grid;gap:4px}
.ptx .ptx-bar{display:grid;grid-template-columns:minmax(74px,24%) 1fr minmax(52px,15%);
  align-items:center;gap:9px;font-size:.72rem;color:@@TEXT@@}
.ptx .ptx-bar .track{height:8px;border-radius:6px;background:rgba(2,6,23,.55);
  border:1px solid rgba(96,165,250,.28);overflow:hidden}
.ptx .ptx-bar .track i{display:block;height:100%;background:linear-gradient(90deg,@@ACCENT@@,@@ACCENT2@@)}
.ptx .ptx-fig{background:rgba(2,6,23,.4);border:1px solid rgba(96,165,250,.28);border-radius:12px;
  padding:.4rem;margin:.1rem 0 .3rem;text-align:center}
.ptx blockquote{font-size:.78rem;color:@@TEXT@@;border-left:2px solid @@ACCENT@@;padding-left:.7rem;margin:.3rem 0}
.ptx small{font-size:.7rem;color:@@MUTED@@}

/* ---- the app's widgets on this page ---- */
.st-key-pt_bar label p,.st-key-pt_under label p{font-size:.69rem!important;font-weight:600;
  letter-spacing:.05em;text-transform:uppercase;color:@@MUTED@@;margin-bottom:.06rem}
.st-key-pt_bar div[data-baseweb="select"]>div,.st-key-pt_under div[data-baseweb="select"]>div{
  background-color:rgba(2,6,23,.55);border-color:rgba(96,165,250,.32);border-radius:9px;
  min-height:32px;font-size:.78rem;padding-top:0;padding-bottom:0}
.st-key-pt_bar div[data-baseweb="input"]>div{background:rgba(2,6,23,.55);
  border-color:rgba(96,165,250,.32);border-radius:9px;min-height:32px}
.st-key-pt_bar .stSlider{padding-top:0}
.st-key-pt_bar [data-testid="stVerticalBlockBorderWrapper"]>div{padding:.6rem .85rem .25rem}
.st-key-pt_bar > div{gap:.5rem!important}
.st-key-pt_clear{margin-top:1.05rem}
.st-key-pt_clear button,.st-key-pt_export button{font-size:.74rem;padding:.2rem .65rem;min-height:32px;
  border-color:rgba(96,165,250,.32);background:rgba(2,6,23,.55)}
.st-key-pt_card [data-testid="stVerticalBlockBorderWrapper"]>div{padding:.6rem .9rem}
.st-key-pt_card [data-testid="stTabs"] button,.st-key-pt_tab [data-testid="stTabs"] button{
  padding:.28rem .64rem;font-size:.75rem;min-height:0}
.st-key-pt_card [data-testid="stTabs"] [data-baseweb="tab-highlight"],
.st-key-pt_tab [data-testid="stTabs"] [data-baseweb="tab-highlight"]{background-color:@@ACCENT@@}
"""


def page_css(picks: Optional[Dict[str, Any]] = None) -> str:
    """The stylesheet for one render, wrapped in ``<style>`` (bare CSS would print as text).

    >>> css = page_css({"selected": 26, "temperature": 298.0})
    >>> css.startswith("<style>") and css.endswith("</style>")
    True
    >>> "%%" in css or "ptx-popup" in css
    True
    >>> ".st-key-pt_tile_1 button" in css and css.count("button::after{content:") == 118
    True
    >>> "%%" in page_css()
    False
    """
    t = theme()
    text = _PAGE_CSS
    for token, value in (
        ("@@MUTED@@", t["muted"]),
        ("@@PANEL@@", t["panel"]),
        ("@@TEXT@@", t["text"]),
        ("@@ACCENT@@", t["accent"]),
        ("@@ACCENT2@@", t["accent2"]),
        ("@@FONTS@@", FONTS),
    ):
        text = text.replace(token, value)
    tiles = tiles_css(picks or {"selected": 26, "temperature": 298.0})
    return "<style>%s%s</style>" % (text, tiles)


# -----------------------------------------------------------------------------------------
# markup helpers
# -----------------------------------------------------------------------------------------
def _esc(value: Any) -> str:
    """HTML-escape a value heading into markup.

    >>> _esc("Al <b> & 'x'")
    'Al &lt;b&gt; &amp; &#x27;x&#x27;'
    >>> _esc(None)
    ''
    """
    return _html.escape("" if value is None else str(value), quote=True)


def _looks_html(value: Any) -> bool:
    """True for cells this module builds itself (superscripts, pills)."""
    text = str(value)
    return text.startswith("<") or "<sup>" in text or "class='pill'" in text


def _cell(value: Any) -> str:
    if value is None or str(value).strip() == "":
        return "<i class='ptx-missing'>&mdash;</i>"
    text = str(value)
    return text if _looks_html(text) else _esc(text)


def rows_table(rows: Sequence[Sequence[Any]], headers: Sequence[str]) -> str:
    """A tidy table of the site's values.

    >>> rows_table([("a", "1"), ("b", "")], ("Name", "Value")).count("<tr>")
    3
    >>> rows_table([("a", "")], ("Name", "Value")).count("ptx-missing")
    1
    >>> "<td>Density</td>" in rows_table([("Density", "7.87")], ("Property", "Value"))
    True
    """
    head = "".join("<th>%s</th>" % _esc(name) for name in headers)
    body = "".join(
        "<tr>%s</tr>" % "".join("<td>%s</td>" % _cell(value) for value in row) for row in rows
    )
    return (
        "<div class='ptx'><table class='ptx-rows'><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>"
        % (head, body)
    )


def shells_svg(element: Dict[str, Any], radius: int = 76) -> str:
    """A Bohr diagram of the element's shells, as inline SVG (no images, no scripts).

    >>> svg = shells_svg(ed.BY_NUMBER[26])
    >>> svg.startswith("<svg"), svg.count("<circle")
    (True, 31)
    >>> shells_svg(ed.BY_NUMBER[1]).count("<circle")
    3
    >>> svg.count("<svg"), svg.endswith("</svg>")
    (1, True)
    """
    filled = ed.shells(element)
    centre = radius + 6
    parts = [
        "<svg viewBox='0 0 %d %d' width='100%%' height='190' role='img' aria-label='Electron shells of %s'>"
        % (radius * 2 + 12, radius * 2 + 12, _esc(element["name"]))
    ]
    outer = max(1, len(filled))
    for index, count in enumerate(filled, start=1):
        ring = int(radius * index / outer)
        parts.append(
            "<circle cx='%d' cy='%d' r='%d' fill='none' stroke='rgba(125,211,252,.42)' stroke-width='1'/>"
            % (centre, centre, ring)
        )
        if not count:
            continue
        for spot in range(count):
            angle = 2 * math.pi * spot / count - math.pi / 2
            parts.append(
                "<circle cx='%.1f' cy='%.1f' r='2.4' fill='%%accent2%%'/>"
                % (centre + ring * math.cos(angle), centre + ring * math.sin(angle))
            )
        parts.append(
            "<text x='%d' y='%d' fill='%%muted%%' font-size='9' text-anchor='middle'>%d</text>"
            % (centre, centre - ring + 10, count)
        )
    parts.append(
        "<circle cx='%d' cy='%d' r='15' fill='%s'/><text x='%d' y='%d' fill='#06101e' font-size='11' "
        "font-weight='700' text-anchor='middle'>%s</text></svg>"
        % (centre, centre, tile_colours(element)["base"], centre, centre + 4, _esc(element["symbol"]))
    )
    text = "".join(parts)
    t = theme()
    return text.replace("%accent2%", t["accent2"]).replace("%muted%", t["muted"])


def risk_bar_html(element: Dict[str, Any]) -> str:
    """The site's 0-12 supply-risk strip; empty when the site prints no number.

    >>> "width:43.3%" in risk_bar_html(ed.BY_NUMBER[26])
    True
    >>> risk_bar_html(ed.BY_NUMBER[104])
    ''
    >>> "5.2 / 12" in risk_bar_html(ed.BY_NUMBER[26])
    True
    """
    risk = str(element.get("relative_supply_risk", "")).strip()
    value = _number(risk)
    if value is None:
        return ""
    share = max(0.0, min(100.0, value / 12 * 100))
    return (
        "<div class='ptx'><div class='ptx-bars'><div class='ptx-bar'><span>Supply risk</span>"
        "<div class='track' style='background:linear-gradient(90deg,#4FB477,#E0A32E 55%%,#E05252)'>"
        "<i style='width:%.1f%%;background:transparent;border-left:2px solid %s'></i></div>"
        "<span>%s / 12</span></div></div></div>" % (share, theme()["text"], _esc(risk))
    )


# -----------------------------------------------------------------------------------------
# the table
# -----------------------------------------------------------------------------------------
def render_table(picks: Dict[str, Any]) -> Optional[int]:
    """Draw the eighteen-by-nine grid plus the popup; return the clicked atomic number.

    Tiles are buttons, not links, so a click is an in-place re-run and nothing reloads.
    """
    mode = colour_mode(picks)
    kelvin = float(picks.get("temperature", 298.0))
    with st.container(key="pt_table"):
        with st.container(key="pt_heads"):
            for column, entry in zip(st.columns(18, gap="small"), ed.GROUPS):
                column.markdown(
                    "<div title='%s'>%s</div>" % (_esc(entry["title"]), entry["group"]),
                    unsafe_allow_html=True,
                )
        clicked: Optional[int] = None
        for index, row in enumerate(ed.GRID):
            if index == ed.SERIES_START_ROW:
                st.markdown("<div class='ptx-gap'></div>", unsafe_allow_html=True)
            # no key on st.columns in this Streamlit version, so rows inherit the table's CSS
            columns = st.columns([1] * 18, gap="small")
            for number, column in zip(row, columns):
                if number is None:
                    continue
                symbol = ed.BY_NUMBER[number]["symbol"]
                if column.button(symbol, key="pt_tile_%d" % number):
                    clicked = number
        # the popup follows the click made in THIS run, so it opens immediately
        selected = int(clicked if clicked is not None else picks.get("selected", 26))
        st.markdown(
            popup_html(ed.BY_NUMBER[selected], mode, kelvin), unsafe_allow_html=True
        )
    return clicked


def render_legend(mode: str) -> None:
    st.markdown(
        "<div class='ptx'><div class='ptx-legend'>%s</div></div>"
        % "".join(
            "<span><i style='background:%s'></i>%s</span>" % (colour, _esc(label))
            for label, colour in legend(mode)
        ),
        unsafe_allow_html=True,
    )


def highlight_line(picks: Dict[str, Any]) -> None:
    """The one-line summary of what is highlighted right now.

    >>> highlight_line({})
    """
    bright = filter_numbers(picks)
    words = active_filters(picks)
    scope = (" — filtered by " + ", ".join(words)) if words else ""
    if bright is None:
        st.markdown(
            "<div class='ptx'><div class='ptx-line'>All %d elements shown%s. Click a tile and its "
            "card opens inside the table; nothing here navigates, so the page never reloads.</div></div>"
            % (len(ed.ELEMENTS), scope),
            unsafe_allow_html=True,
        )
        return
    symbols = " ".join(ed.BY_NUMBER[number]["symbol"] for number in sorted(bright)[:44])
    st.markdown(
        "<div class='ptx'><div class='ptx-line'>Highlighting <b>%d</b> of %d%s<br>%s%s</div></div>"
        % (len(bright), len(ed.ELEMENTS), scope, symbols, " …" if len(bright) > 44 else ""),
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------------------
# the element page
# -----------------------------------------------------------------------------------------
def element_header(element: Dict[str, Any], mode: str = "rsc", kelvin: float = 298.0) -> None:
    """The tile, name and one-line identity block at the top of the element page."""
    colours = tile_colours(element, mode, kelvin)
    info = ed.summary(element)
    phase = ed.phase_at(element, kelvin) or info["phase"] or "—"
    st.markdown(
        "<div class='ptx'><div class='ptx-hero'>"
        "<div class='ptx-chip' style='--lt:%(lt)s;--c:%(c)s;--dk:%(dk)s'><b>%(sym)s</b><i>%(num)s</i></div>"
        "<div><div class='ptx-name'><h2 style='display:inline'>%(name)s</h2></div>"
        "<div class='ptx-sub'>%(cls)s &middot; group %(grp)s &middot; period %(per)s &middot; "
        "%(blk)s block &middot; %(phase)s at %(k).0f K</div>"
        "<div class='ptx-sub'>%(mass)s u &middot; %(config)s &middot; shells %(shells)s &middot; "
        "valence %(val)s</div></div></div></div>"
        % {
            "lt": colours["light"],
            "c": colours["base"],
            "dk": colours["dark"],
            "sym": _esc(info["symbol"]),
            "num": info["number"],
            "name": _esc(info["name"]),
            "cls": _esc(info["class"]),
            "grp": _esc(info["group"]),
            "per": _esc(info["period"]),
            "blk": _esc(info["block"]),
            "phase": _esc(phase),
            "k": kelvin,
            "mass": _esc(info["mass"]),
            "config": _esc(info["configuration"]),
            "shells": _esc(info["shells"]),
            "val": info["valence"],
        },
        unsafe_allow_html=True,
    )


def fact_box_rows(element: Dict[str, Any]) -> List[Tuple[str, str, str, str]]:
    """The site's fact box, two label/value pairs per row.

    >>> fact_box_rows(ed.BY_NUMBER[26])[0]
    ('Group', '8', 'Melting point (°C)', '1538')
    >>> len(fact_box_rows(ed.BY_NUMBER[26]))
    7
    """
    return [
        (_fact(element, left), _fact_value(element, left), _fact(element, right), _fact_value(element, right))
        for left, right in ed.FACT_PAIRS
    ]


_FACT_LABELS = {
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
}


def _fact(element: Dict[str, Any], field: str) -> str:
    if not field:
        return ""
    return _FACT_LABELS.get(field, field.replace("_", " ").capitalize())


def _fact_value(element: Dict[str, Any], field: str) -> str:
    if not field:
        return ""
    if field in ("melting_point", "boiling_point"):
        return str(element.get(field + "_c", "")).strip()
    return str(element.get(field, "")).strip()


def render_section(element: Dict[str, Any], key: str, kelvin: float = 298.0) -> None:
    """One tab of the element page, in the site's section order.

    >>> for tab in ("fact", "uses", "history", "atomic", "isotopes", "risk", "advanced"):
    ...     render_section(ed.BY_NUMBER[26], tab, 298.0)
    """
    if key == "fact":
        body = "".join(
            "<tr><th>%s</th><td>%s</td><th>%s</th><td>%s</td></tr>"
            % (_esc(left_label), _cell(left_value), _esc(right_label), _cell(right_value))
            for left_label, left_value, right_label, right_value in fact_box_rows(element)
        )
        st.markdown(
            "<div class='ptx'><table class='ptx-rows'><tbody>%s</tbody></table></div>" % body,
            unsafe_allow_html=True,
        )
        left, right = st.columns([0.5, 0.5])
        with left:
            st.markdown("<div class='ptx'><h3>Electron shells</h3></div>", unsafe_allow_html=True)
            st.markdown("<div class='ptx'><div class='ptx-fig'>%s</div></div>" % shells_svg(element), unsafe_allow_html=True)
            st.markdown(
                "<div class='ptx'><div class='ptx-line'>Valence electrons <b>%s</b> &middot; first "
                "ionisation <b>%s</b> kJ mol⁻¹ &middot; electronegativity <b>%s</b></div></div>"
                % (ed.valence(element), _esc(element.get("first_ionisation_energy") or "—"), _esc(element.get("electronegativity") or "—")),
                unsafe_allow_html=True,
            )
        with right:
            st.markdown("<div class='ptx'><h3>At a glance</h3></div>", unsafe_allow_html=True)
            st.markdown(
                rows_table(
                    [
                        ("Element class", ed.class_of(element)["label"]),
                        ("State at 20 °C", element.get("state")),
                        ("Density (g cm⁻³)", element.get("density")),
                        ("Melting point (°C)", element.get("melting_point_c")),
                        ("Boiling point (°C)", element.get("boiling_point_c")),
                        ("Electronegativity", element.get("electronegativity")),
                        ("Oxidation states", element.get("oxidation_states")),
                        ("Key isotopes", element.get("key_isotopes")),
                        ("Crustal abundance (ppm)", element.get("crustal_abundance")),
                        ("Relative supply risk", element.get("relative_supply_risk")),
                        ("Discovered", element.get("discovery_year")),
                        ("Discovery credit", element.get("discovered_by")),
                    ],
                    ("Property", "Value"),
                ),
                unsafe_allow_html=True,
            )
        return

    if key == "uses":
        _prose(element, DETAIL_SECTIONS)
        highlights = str(element.get("uses_highlights", "")).strip()
        if highlights:
            st.markdown(
                "<div class='ptx'><h3>Where it turns up</h3><div>%s</div></div>"
                % "".join(
                    "<span class='pill'>%s</span>" % _esc(part.strip())
                    for part in highlights.split(",")
                    if part.strip()
                ),
                unsafe_allow_html=True,
            )
        return

    if key == "history":
        _prose(element, (("history", "History"), ("origin_of_name", "Origin of the name")))
        year, label = ed.discovery(element)
        st.markdown(
            "<div class='ptx'><div class='ptx-line'>Discovery year as printed: <b>%s</b>%s &middot; "
            "credit: <b>%s</b></div></div>"
            % (
                _esc(label or "not stated"),
                "" if year is None else " (%d %s)" % (abs(year), "BC" if year < 0 else "AD"),
                _esc(element.get("discovered_by") or "none given"),
            ),
            unsafe_allow_html=True,
        )
        return

    if key == "atomic":
        st.markdown(
            rows_table(
                [(label, str(element.get(field, "")).strip()) for field, label in ATOMIC_FIELDS]
                + [("Ionisation energies (kJ mol⁻¹)", ed.ionisation_string(element, 6))],
                ("Property", "Value"),
            ),
            unsafe_allow_html=True,
        )
        st.markdown("<div class='ptx'><div class='ptx-fig'>%s</div></div>" % shells_svg(element), unsafe_allow_html=True)
        return

    if key == "isotopes":
        rows = [
            (
                ed.isotope_text(row[0]),
                row[1],
                row[2],
                "; ".join("%s (%s)" % (half, way) for half, way in row[3]) if row[3] else "stable",
                "observed" if row[4] else "predicted",
            )
            for row in ed.isotopes(element)
        ]
        if rows:
            st.markdown(
                rows_table(rows, ("Isotope", "Mass", "Abundance %", "Decay", "Evidence")),
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                "<div class='ptx'><i class='ptx-missing'>The site lists no isotopes for this element.</i></div>",
                unsafe_allow_html=True,
            )
        st.markdown(
            "<div class='ptx'><h3>Oxidation states</h3><div class='ptx-prose'>%s<br><small>Important: %s"
            "</small></div></div>"
            % (_esc(element.get("oxidation_states") or "not stated"), _esc(element.get("important_oxidation_states") or "not stated")),
            unsafe_allow_html=True,
        )
        return

    if key == "risk":
        st.markdown(risk_bar_html(element), unsafe_allow_html=True)
        st.markdown(
            rows_table(
                [(label, str(element.get(field, "")).strip()) for field, label in RISK_FIELDS],
                ("Supply measure", "Value"),
            ),
            unsafe_allow_html=True,
        )
        return

    if key == "advanced":
        st.markdown(
            rows_table(
                [(label, str(element.get(field, "")).strip()) for field, label in ADVANCED_FIELDS]
                + [("Sublimes?", "yes" if element.get("is_sublime") else "no"), ("CA observations", element.get("ca_observation"))],
                ("Property", "Value"),
            ),
            unsafe_allow_html=True,
        )
        return

    st.markdown("<div class='ptx'><i class='ptx-missing'>Nothing stored for this section.</i></div>", unsafe_allow_html=True)


def _prose(element: Dict[str, Any], sections: Sequence[Tuple[str, str]]) -> None:
    for field, title in sections:
        value = str(element.get(field, "")).strip()
        st.markdown("<div class='ptx'><h3>%s</h3></div>" % title, unsafe_allow_html=True)
        st.markdown(
            "<div class='ptx'>%s</div>"
            % (
                "<div class='ptx-prose'>%s</div>" % _esc(value)
                if value
                else "<i class='ptx-missing'>The site prints no %s text for this element.</i>" % title.lower()
            ),
            unsafe_allow_html=True,
        )


# -----------------------------------------------------------------------------------------
# feature tabs
# -----------------------------------------------------------------------------------------
def render_trends() -> None:
    """Bar-per-element charts built from the site's own trend tables."""
    controls, chart = st.columns([0.28, 0.72])
    prop = controls.selectbox("Property", list(ed.TREND_ORDER), index=3, key="pt_trend")
    series = ed.trend(prop)
    pairs = []
    for symbol, _number_value, value in series["values"]:
        try:
            pairs.append((symbol, float(str(value).split()[0])))
        except (TypeError, ValueError, IndexError):
            continue
    if not pairs:
        chart.markdown(
            "<div class='ptx'><i class='ptx-missing'>No numeric series for this property.</i></div>",
            unsafe_allow_html=True,
        )
        return
    biggest = max(abs(value) for _symbol, value in pairs) or 1.0
    top = 12 if controls.checkbox("Show only the 12 largest", True, key="pt_trend_n") else len(pairs)
    order = controls.radio("Order", ["largest first", "by atomic number"], index=0, key="pt_trend_order")
    chosen = sorted(pairs, key=lambda item: -abs(item[1]))[:top]
    if order == "by atomic number":
        chosen = sorted(chosen, key=lambda item: ed.get(item[0])["number"])
    unit = str(series["unit"]).strip()
    bars = "".join(
        "<div class='ptx-bar'><span>%s <small>%s</small></span><div class='track'>"
        "<i style='width:%.1f%%'></i></div><span>%s%s</span></div>"
        % (
            symbol,
            _esc(ed.get(symbol)["name"]),
            abs(value) / biggest * 100,
            _esc(str(ed.TRENDS[prop]["values"].get(symbol, ""))),
            unit,
        )
        for symbol, value in chosen
    )
    chart.markdown(
        "<div class='ptx'><h3>%s%s</h3><div class='ptx-bars'>%s</div>"
        "<p class='ptx-note'>Values as published by periodic-table.rsc.org; %d of %d elements carry "
        "a number for this property.</p></div>"
        % (_esc(series["label"]), (" (" + unit + ")") if unit else "", bars, len(pairs), len(ed.ELEMENTS)),
        unsafe_allow_html=True,
    )


def render_compare() -> None:
    """Two elements, field by field."""
    symbols = [row["symbol"] for row in ed.ELEMENTS]
    left, right = st.columns(2)
    first = left.selectbox("First element", symbols, index=symbols.index("Fe"), key="pt_cmp_a")
    second = right.selectbox("Second element", symbols, index=symbols.index("Cu"), key="pt_cmp_b")
    rows = [
        (label, str(ed.BY_SYMBOL[first].get(field, "")).strip(), str(ed.BY_SYMBOL[second].get(field, "")).strip())
        for label, field in ((label, field) for field, label in COMPARE_FIELDS)
    ]
    rows.append(("Electron shells", ", ".join(str(n) for n in ed.shells(first)), ", ".join(str(n) for n in ed.shells(second))))
    rows.append(("Valence electrons", str(ed.valence(first)), str(ed.valence(second))))
    body = "".join(
        "<tr><th>%s</th><td>%s</td><td>%s</td></tr>" % (_esc(label), _cell(a), _cell(b))
        for label, a, b in rows
    )
    st.markdown(
        "<div class='ptx'><table class='ptx-rows'><thead><tr><th>Property</th><th>%s</th><th>%s</th>"
        "</tr></thead><tbody>%s</tbody></table></div>" % (_esc(first), _esc(second), body),
        unsafe_allow_html=True,
    )


def render_classes() -> None:
    """Every class the site uses, with its members and counts."""
    rows = [
        (entry["label"], len(entry["numbers"]), " ".join(ed.BY_NUMBER[n]["symbol"] for n in entry["numbers"][:32]))
        for entry in ed.CLASSES
    ]
    rows += [
        ("%s (filter)" % entry["label"], len(entry["elements"]), "property: %s" % entry["property"])
        for entry in ed.CLASSIFICATIONS
    ]
    st.markdown(rows_table(rows, ("Class", "Count", "Members")), unsafe_allow_html=True)
    biggest = max(len(entry["numbers"]) for entry in ed.CLASSES)
    bars = "".join(
        "<div class='ptx-bar'><span>%s</span><div class='track'><i style='width:%.1f%%'></i></div>"
        "<span>%d</span></div>"
        % (_esc(entry["label"]), len(entry["numbers"]) / biggest * 100, len(entry["numbers"]))
        for entry in sorted(ed.CLASSES, key=lambda item: -len(item["numbers"]))
    )
    st.markdown(
        "<div class='ptx'><h3>Counts by tile class</h3><div class='ptx-bars'>%s</div></div>" % bars,
        unsafe_allow_html=True,
    )


def render_discoveries() -> None:
    """When the site says each element was found."""
    buckets: List[List[str]] = [[] for _ in ERAS]
    undated: List[str] = []
    for element in ed.ELEMENTS:
        year, _label = ed.discovery(element)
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
    rows.append(("No year printed on the site", len(undated), " ".join(undated[:26])))
    st.markdown(rows_table(rows, ("Period", "Count", "Elements")), unsafe_allow_html=True)
    bars = "".join(
        "<div class='ptx-bar'><span>%s</span><div class='track'><i style='width:%.1f%%'></i></div>"
        "<span>%d</span></div>"
        % (_esc(name), min(len(bucket) / 45 * 100, 100), len(bucket))
        for name, bucket in zip([era[0] for era in ERAS], buckets)
    )
    st.markdown(
        "<div class='ptx'><div class='ptx-bars'>%s</div><p class='ptx-note'>“Known since antiquity” "
        "gathers the site's prehistoric, ancient and BC dates (3500 BC is stored as −3500); prose "
        "entries such as zinc's “identified as an element in 1746” are read by their year.</p></div>"
        % bars,
        unsafe_allow_html=True,
    )


def render_export() -> None:
    text = ed.csv_rows()
    fields = text.split("\n", 1)[0].count(",") + 1
    st.markdown(
        "<div class='ptx'><p class='ptx-prose'>All %d elements, %d fields each — exactly what "
        "<code>core/element_data.py</code> stores, in atomic-number order.</p></div>"
        % (len(ed.ELEMENTS), fields),
        unsafe_allow_html=True,
    )
    st.download_button(
        "Download the dataset as CSV",
        data=text.encode("utf-8"),
        file_name="periodic_table_elements.csv",
        mime="text/csv",
        key="pt_export",
    )
    st.markdown(
        "<div class='ptx'><p class='ptx-note'>The site's element photographs, podcasts, videos and "
        "reference lists are not part of this dataset; every number the page shows is.</p></div>",
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------------------
# page
# -----------------------------------------------------------------------------------------
def _reset() -> None:
    """Drop the filter widgets so their defaults come back (callback, not inline pops)."""
    for key in ("pt_search", "pt_scheme", "pt_class", "pt_group", "pt_block", "pt_period", "pt_state"):
        st.session_state.pop(key, None)


def render_periodic_table(
    scheme: str = "rsc",
    filter_keys: Optional[Dict[str, Any]] = None,
    selected: int = 26,
    kelvin: float = 298.0,
) -> Optional[int]:
    """Grid, legend and highlight line on their own; returns a clicked atomic number.

    >>> callable(render_periodic_table)
    True
    """
    picks: Dict[str, Any] = dict(filter_keys or {})
    picks.setdefault("colour", scheme)
    picks.setdefault("selected", selected)
    picks.setdefault("temperature", kelvin)
    clicked = render_table(picks)
    if clicked:
        picks["selected"] = int(clicked)
    st.markdown(page_css(picks), unsafe_allow_html=True)
    render_legend(colour_mode(picks))
    highlight_line(picks)
    return clicked


def main() -> None:
    """Draw the periodic-table page."""
    with st.container(key="pt_shell"):
        title, caption = st.columns([0.36, 0.64])
        title.markdown("<div class='ptx'><h2>Periodic table</h2></div>", unsafe_allow_html=True)
        caption.markdown(
            "<div class='ptx'><div class='ptx-cap' style='text-align:right'>Layout, tile classes, "
            "colours and popup from <b>periodic-table.rsc.org</b> — %d elements, %d fields each. "
            "Click a tile: its card opens inside the table, the page never reloads.</div></div>"
            % (len(ed.ELEMENTS), len(ed.FIELDS)),
            unsafe_allow_html=True,
        )

        with st.container(border=True, key="pt_bar"):
            bar = st.columns([1.4, 1.3, 1.05, 0.72, 0.62, 0.86, 0.9, 1.15, 0.7])
            picks: Dict[str, Any] = {}
            picks["search"] = bar[0].text_input("Search", key="pt_search", placeholder="name, symbol, class, state…")
            picks["colour"] = bar[1].selectbox("Colour by", list(COLOUR_MODES), key="pt_scheme")
            picks["classification"] = bar[2].selectbox(
                "Classification",
                [NONE] + [entry["property"] for entry in ed.CLASSIFICATIONS],
                key="pt_class",
                format_func=lambda value: value if value == NONE else CLASS_LABELS.get(value, value),
            )
            picks["group"] = bar[3].selectbox(
                "Group",
                [NONE] + [str(number) for number in range(1, 19)],
                key="pt_group",
                format_func=lambda value: value if value == NONE else "Group " + value,
            )
            picks["block"] = bar[4].selectbox("Block", [NONE] + list(ed.BLOCK_BY_NAME), key="pt_block")
            picks["period"] = bar[5].selectbox(
                "Period",
                [NONE] + [str(entry["period"]) for entry in ed.PERIODS],
                key="pt_period",
                format_func=lambda value: value if value == NONE else "Period " + value,
            )
            picks["state"] = bar[6].selectbox(
                "State at 20 °C",
                [NONE] + sorted({str(row["state"]) for row in ed.ELEMENTS if row["state"]}),
                key="pt_state",
            )
            picks["temperature"] = float(bar[7].slider("Temperature (K)", 1, 6000, 298, key="pt_kelvin"))
            bar[8].markdown(
                "<div class='ptx'><div class='ptx-cap' style='font-size:.69rem;text-transform:uppercase;"
                "letter-spacing:.05em'>Clear</div></div>",
                unsafe_allow_html=True,
            )
            bar[8].button("Reset filters", key="pt_clear", on_click=_reset)

        picks["selected"] = int(st.session_state.get("pt_element", 26))
        clicked = render_table(picks)
        if clicked:
            picks["selected"] = int(clicked)
            st.session_state["pt_element"] = int(clicked)
            st.session_state["pt_jump"] = int(clicked)
        # emitted after the click is known, so the ring and the popup agree with this run
        st.markdown(page_css(picks), unsafe_allow_html=True)

        with st.container(key="pt_under"):
            legend_col, jump_col = st.columns([0.72, 0.28])
        render_legend(colour_mode(picks))
        if "pt_jump" not in st.session_state:
            st.session_state["pt_jump"] = picks["selected"]
        chosen = jump_col.selectbox(
            "Jump to element",
            list(range(1, len(ed.ELEMENTS) + 1)),
            key="pt_jump",
            format_func=lambda number: "%s · %s (%d)"
            % (ed.BY_NUMBER[number]["symbol"], ed.BY_NUMBER[number]["name"], number),
        )
        if int(chosen) != picks["selected"]:
            picks["selected"] = int(chosen)
            st.session_state["pt_element"] = picks["selected"]
        highlight_line(picks)

        element = ed.BY_NUMBER[picks["selected"]]
        with st.container(border=True, key="pt_card"):
            element_header(element, colour_mode(picks), picks["temperature"])
            tabs = st.tabs([label for _key, label in PAGE_TABS])
            for tab, (key, _label) in zip(tabs, PAGE_TABS):
                with tab:
                    render_section(element, key, picks["temperature"])

        with st.container(key="pt_tab"):
            extra = st.tabs(["Trends", "Compare", "Classes & counts", "Discoveries", "All data"])
        with extra[0]:
            render_trends()
        with extra[1]:
            render_compare()
        with extra[2]:
            render_classes()
        with extra[3]:
            render_discoveries()
        with extra[4]:
            render_export()


if __name__ in ("__main__", "__builtin__"):
    main()
