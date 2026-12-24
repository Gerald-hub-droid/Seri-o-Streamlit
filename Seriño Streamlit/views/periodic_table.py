"""Modern interactive Periodic Table of Elements."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Interactive reference with IUPAC/CAS group labels, state-colored names, and f-block rows.",
    "⚛️",
)


# ============================================================
# PERIODIC TABLE DATA
# ============================================================

GROUP_LABELS = {
    1: "IA", 2: "IIA", 3: "IIIB", 4: "IVB",
    5: "VB", 6: "VIB", 7: "VIIB", 8: "VIIIB",
    9: "VIIIB", 10: "VIIIB", 11: "IB", 12: "IIB",
    13: "IIIA", 14: "IVA", 15: "VA", 16: "VIA",
    17: "VIIA", 18: "VIIIA",
}

CATEGORY_BG = {
    "Alkali metal": "#F9C5C8",
    "Alkaline earth metal": "#FCE3A6",
    "Transition metal": "#B9DDF0",
    "Post-transition metal": "#D6C7F2",
    "Metalloid": "#F0C8A8",
    "Nonmetal": "#C5EBC2",
    "Reactive nonmetal": "#C5EBC2",
    "Halogen": "#B8E6C8",
    "Noble gas": "#F5C6E0",
    "Lanthanide": "#B4E6DF",
    "Actinide": "#C9E8B2",
}

CATEGORY_BORDER = {
    "Alkali metal": "#D67E86",
    "Alkaline earth metal": "#D1AD5E",
    "Transition metal": "#72AECB",
    "Post-transition metal": "#9F89CC",
    "Metalloid": "#C2926B",
    "Nonmetal": "#76B370",
    "Reactive nonmetal": "#76B370",
    "Halogen": "#6EB382",
    "Noble gas": "#D18BB4",
    "Lanthanide": "#68B5AB",
    "Actinide": "#82B062",
}

DEFAULT_BG = "#DCE3EA"
DEFAULT_BORDER = "#9AA8B6"

STATE_COLORS = {
    "gas": "#B91C1C",
    "liquid": "#1D4ED8",
    "solid": "#0F172A",
    "unknown": "#475569",
}

CATEGORIES = [
    "Alkali metal",
    "Alkaline earth metal",
    "Transition metal",
    "Post-transition metal",
    "Metalloid",
    "Nonmetal",
    "Halogen",
    "Noble gas",
    "Lanthanide",
    "Actinide",
]

LEGEND_ITEMS = [
    ("Alkali metals", "Alkali metal"),
    ("Alkaline earth metals", "Alkaline earth metal"),
    ("Transition metals", "Transition metal"),
    ("Post-transition metals", "Post-transition metal"),
    ("Metalloids", "Metalloid"),
    ("Reactive nonmetals", "Reactive nonmetal"),
    ("Halogens", "Halogen"),
    ("Noble gases", "Noble gas"),
    ("Lanthanides", "Lanthanide"),
    ("Actinides", "Actinide"),
    ("Unknown", "Unknown"),
]

ELEMENTS_BY_NUM = {
    int(element["number"]): element
    for element in ELEMENTS
}

st.session_state.setdefault(
    "pt_selected",
    26 if 26 in ELEMENTS_BY_NUM else min(ELEMENTS_BY_NUM),
)
st.session_state.setdefault("pt_search", "")
st.session_state.setdefault("pt_category", "All families")
st.session_state.setdefault("pt_state", "All states")


# ============================================================
# HELPERS
# ============================================================

def _shells_text(element: dict) -> str:
    shells = element.get("shells") or element.get("electron_shells")
    if isinstance(shells, (list, tuple)) and shells:
        return "-".join(str(value) for value in shells)
    return str(element.get("shells_text") or "")


def _state_bucket(element: dict) -> str:
    raw = str(element.get("state") or "solid").strip().lower()
    if "gas" in raw:
        return "gas"
    if "liq" in raw:
        return "liquid"
    if "unk" in raw:
        return "unknown"
    return "solid"


def _state_color(element: dict) -> str:
    return STATE_COLORS[_state_bucket(element)]


def _matches_filters(
    element: dict,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
) -> bool:
    number = int(element["number"])
    if number not in matched_nums:
        return False
    if category_filter != "All families" and element.get("category") != category_filter:
        return False
    if state_filter != "All states" and _state_bucket(element) != state_filter.lower():
        return False
    return True


def _reset_filters():
    st.session_state.pt_search = ""
    st.session_state.pt_category = "All families"
    st.session_state.pt_state = "All states"


def _element_label(element: dict) -> str:
    name = str(element["name"])
    if len(name) > 11:
        name = name[:10] + "…"
    return (
        f"{element['number']}\n"
        f"{element['symbol']}\n"
        f"{name}\n"
        f"{element['mass']}"
    )


# ============================================================
# PERIODIC TABLE STYLING
# ============================================================

def _periodic_table_css(selected_number: int, visible_numbers: set[int]):
    css = """
    <style>
    .pt-shell {
        background: linear-gradient(180deg, rgba(255,255,255,0.05) 0%, rgba(15,23,42,0.18) 100%);
        border: 1px solid rgba(148, 163, 184, 0.22);
        border-radius: 16px;
        padding: 18px 16px 20px 16px;
        margin-top: 8px;
        box-shadow: 0 14px 32px rgba(2, 6, 23, 0.22);
    }

    .pt-heading {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        flex-wrap: wrap;
        gap: 12px;
        margin-bottom: 14px;
        padding-bottom: 10px;
        border-bottom: 1px solid rgba(148, 163, 184, 0.2);
    }

    .pt-heading-title {
        font-size: 21px;
        font-weight: 900;
        letter-spacing: -0.03em;
        color: var(--text-color);
        line-height: 1.15;
    }

    .pt-heading-subtitle {
        font-size: 12px;
        color: var(--text-color);
        opacity: 0.72;
        margin-top: 3px;
    }

    .pt-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 11px;
        font-weight: 700;
        padding: 5px 10px;
        border-radius: 999px;
        background: rgba(59, 130, 246, 0.14);
        border: 1px solid rgba(96, 165, 250, 0.35);
        color: var(--text-color);
    }

    .pt-group-label {
        text-align: center;
        font-size: 10px;
        font-weight: 800;
        color: var(--text-color);
        line-height: 1.25;
        padding: 4px 0 8px 0;
    }

    .pt-group-label span {
        display: block;
        font-size: 8px;
        font-weight: 600;
        opacity: 0.62;
        margin-top: 1px;
    }

    /* Element tile buttons */
    div[class*="st-key-pt_btn_"] {
        margin-bottom: 5px;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] {
        width: 100%;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button {
        min-height: 92px !important;
        height: 92px !important;
        width: 100% !important;
        padding: 5px 2px !important;
        border-radius: 8px !important;
        box-shadow: 0 2px 4px rgba(15, 23, 42, 0.12) !important;
        white-space: pre-line !important;
        overflow: hidden !important;
        transition: transform 0.14s ease, box-shadow 0.14s ease, filter 0.14s ease !important;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button p {
        white-space: pre-line !important;
        line-height: 1.18 !important;
        font-size: 8.8px !important;
        font-weight: 700 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button:hover:not(:disabled) {
        transform: translateY(-3px);
        box-shadow: 0 8px 16px rgba(15, 23, 42, 0.24) !important;
        filter: brightness(1.03);
        z-index: 2;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button:disabled {
        opacity: 0.24 !important;
        filter: saturate(0.35) !important;
        cursor: not-allowed !important;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button:focus {
        outline: none !important;
    }

    .pt-series-label {
        font-size: 10.5px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--text-color);
        opacity: 0.82;
        padding: 10px 0 5px 2px;
    }

    .pt-legend-panel {
        margin-top: 16px;
        padding: 14px 16px;
        border: 1px solid rgba(148, 163, 184, 0.26);
        border-radius: 12px;
        background: rgba(15, 23, 42, 0.24);
    }

    .pt-legend-title {
        font-size: 11px;
        font-weight: 850;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 10px;
        color: var(--text-color);
    }

    .pt-legend-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 8px 14px;
    }

    .pt-legend-item {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 10.5px;
        font-weight: 500;
        color: var(--text-color);
    }

    .pt-legend-swatch {
        width: 12px;
        height: 12px;
        min-width: 12px;
        border-radius: 3px;
        border: 1px solid rgba(15, 23, 42, 0.25);
    }

    .pt-state-legend {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 14px;
        margin-top: 12px;
        padding-top: 10px;
        border-top: 1px solid rgba(148, 163, 184, 0.2);
    }

    .pt-state-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        display: inline-block;
    }

    .pt-table-note {
        font-size: 10.5px;
        opacity: 0.7;
        color: var(--text-color);
        margin-left: auto;
    }

    .pt-meta-pills {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin: 12px 0 14px 0;
    }

    .pt-meta-pill {
        font-size: 12px;
        font-weight: 600;
        padding: 5px 11px;
        border-radius: 999px;
        background: rgba(148, 163, 184, 0.14);
        border: 1px solid rgba(148, 163, 184, 0.26);
        color: var(--text-color);
    }

    .pt-filter-chips {
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-bottom: 10px;
    }

    .pt-filter-chip {
        font-size: 11px;
        font-weight: 700;
        padding: 3px 8px;
        border-radius: 6px;
        background: rgba(15, 23, 42, 0.35);
        border: 1px solid rgba(148, 163, 184, 0.28);
        color: var(--text-color);
    }

    @media (max-width: 900px) {
        div[class*="st-key-pt_btn_"] [data-testid="stButton"] button {
            min-height: 76px !important;
            height: 76px !important;
        }
        div[class*="st-key-pt_btn_"] [data-testid="stButton"] button p {
            font-size: 7.8px !important;
        }
    }
    """

    for number, element in ELEMENTS_BY_NUM.items():
        category = element.get("category", "Unknown")
        background = CATEGORY_BG.get(category, DEFAULT_BG)
        border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
        text_color = _state_color(element)
        selected = number == selected_number

        border_rule = "2px solid #2563EB" if selected else f"1px solid {border}"
        shadow_rule = (
            "0 0 0 2px #FFFFFF, 0 0 0 5px #2563EB, 0 8px 18px rgba(37, 99, 235, 0.35)"
            if selected
            else "0 2px 4px rgba(15, 23, 42, 0.12)"
        )
        transform_rule = "translateY(-2px)" if selected else "none"

        css += f"""
        div.st-key-pt_btn_{number} [data-testid="stButton"] button {{
            background: {background} !important;
            border: {border_rule} !important;
            color: {text_color} !important;
            box-shadow: {shadow_rule} !important;
            transform: {transform_rule};
        }}
        div.st-key-pt_btn_{number} [data-testid="stButton"] button p {{
            color: {text_color} !important;
        }}
        """

    css += "</style>"
    st.markdown(css, unsafe_allow_html=True)


# ============================================================
# INTERACTIVE ELEMENT TILE
# ============================================================

def _render_element_button(element: dict, visible_numbers: set[int]):
    number = int(element["number"])
    with st.container(key=f"pt_btn_{number}"):
        if st.button(
            _element_label(element),
            key=f"element_select_{number}",
            use_container_width=True,
            disabled=number not in visible_numbers,
            help=f"#{number} {element['name']} ({element['symbol']}) · {element['mass']} u",
        ):
            st.session_state.pt_selected = number
            st.rerun(scope="fragment")


# ============================================================
# PERIODIC TABLE
# ============================================================

def render_poster_chart(
    selected_number: int,
    visible_numbers: set[int],
):
    _periodic_table_css(selected_number, visible_numbers)

    selected_elem = ELEMENTS_BY_NUM.get(selected_number, {})
    selected_label = (
        f"Selected: #{selected_number} {selected_elem.get('symbol', '')}"
        if selected_elem
        else f"Selected: #{selected_number}"
    )

    st.markdown(
        f"""
        <div class="pt-shell">
            <div class="pt-heading">
                <div>
                    <div class="pt-heading-title">PERIODIC TABLE OF ELEMENTS</div>
                    <div class="pt-heading-subtitle">
                        Arranged by atomic number, electron shells, and recurring chemical families.
                    </div>
                </div>
                <div class="pt-badge">{html.escape(selected_label)}</div>
            </div>
        """,
        unsafe_allow_html=True,
    )

    group_columns = st.columns(18, gap="small")
    for group, column in enumerate(group_columns, start=1):
        with column:
            st.markdown(
                f'<div class="pt-group-label">{group}<span>{GROUP_LABELS[group]}</span></div>',
                unsafe_allow_html=True,
            )

    for period in range(1, 8):
        period_elements = {
            int(element.get("column", 1)): element
            for element in ELEMENTS
            if int(element.get("row", element.get("period", 1))) == period
            and not (
                57 <= int(element["number"]) <= 71
                or 89 <= int(element["number"]) <= 103
            )
        }
        columns = st.columns(18, gap="small")
        for group, column in enumerate(columns, start=1):
            element = period_elements.get(group)
            with column:
                if element is not None:
                    _render_element_button(element, visible_numbers)

    st.markdown('<div class="pt-series-label">Lanthanide Series (57–71)</div>', unsafe_allow_html=True)
    lanthanide_columns = st.columns(18, gap="small")
    for number in range(57, 72):
        element = ELEMENTS_BY_NUM.get(number)
        if element:
            with lanthanide_columns[number - 54]:
                _render_element_button(element, visible_numbers)

    st.markdown('<div class="pt-series-label">Actinide Series (89–103)</div>', unsafe_allow_html=True)
    actinide_columns = st.columns(18, gap="small")
    for number in range(89, 104):
        element = ELEMENTS_BY_NUM.get(number)
        if element:
            with actinide_columns[number - 86]:
                _render_element_button(element, visible_numbers)

    legend_html = """
    <div class="pt-legend-panel">
        <div class="pt-legend-title">Element Classification &amp; State Key</div>
        <div class="pt-legend-grid">
    """
    for label, category in LEGEND_ITEMS:
        background = DEFAULT_BG if category == "Unknown" else CATEGORY_BG.get(category, DEFAULT_BG)
        border = DEFAULT_BORDER if category == "Unknown" else CATEGORY_BORDER.get(category, DEFAULT_BORDER)
        legend_html += (
            f'<div class="pt-legend-item">'
            f'<span class="pt-legend-swatch" style="background:{background};border-color:{border};"></span>'
            f'{html.escape(label)}</div>'
        )

    legend_html += """
        </div>
        <div class="pt-state-legend">
            <div class="pt-legend-item"><span class="pt-state-dot" style="background:#B91C1C;"></span>Gas</div>
            <div class="pt-legend-item"><span class="pt-state-dot" style="background:#1D4ED8;"></span>Liquid</div>
            <div class="pt-legend-item"><span class="pt-state-dot" style="background:#0F172A;"></span>Solid</div>
            <div class="pt-legend-item"><span class="pt-state-dot" style="background:#475569;"></span>Unknown</div>
            <span class="pt-table-note">Tile text reflects physical state · Click any active tile to inspect</span>
        </div>
    </div>
    </div>
    """
    st.html(legend_html)


# ============================================================
# ELEMENT INFORMATION
# ============================================================

def render_element_information(selected: dict):
    category = selected.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
    name_color = _state_color(selected)
    shells = _shells_text(selected)
    group = selected.get("group")
    cas_label = GROUP_LABELS.get(group, "") if group else ""
    group_display = f"{group} ({cas_label})" if group else "f-block"
    state_display = str(selected.get("state") or "Unknown").capitalize()

    left, right = st.columns([1, 2], vertical_alignment="top")

    with left:
        st.html(
            f"""
            <div style="
                background: linear-gradient(160deg, {background} 0%, #FFFFFF 185%);
                border: 2px solid {border};
                border-radius: 16px;
                padding: 24px 16px;
                text-align: center;
                color: #0F172A;
                box-shadow: 0 10px 24px rgba(15, 23, 42, 0.14);
            ">
                <div style="font-size: 11px; font-weight: 800; letter-spacing: 0.12em; opacity: 0.75;">
                    ATOMIC NUMBER {selected["number"]}
                </div>
                <div style="font-size: 68px; font-weight: 900; line-height: 1.05; margin: 8px 0 4px 0;">
                    {html.escape(str(selected["symbol"]))}
                </div>
                <div style="font-size: 21px; font-weight: 850; color: {name_color};">
                    {html.escape(str(selected["name"]))}
                </div>
                <div style="font-size: 13px; font-weight: 700; margin-top: 6px; opacity: 0.85;">
                    {html.escape(str(selected["mass"]))} u
                </div>
                <div style="
                    display: inline-block;
                    margin-top: 10px;
                    padding: 4px 10px;
                    border-radius: 999px;
                    background: rgba(255, 255, 255, 0.65);
                    border: 1px solid rgba(15, 23, 42, 0.14);
                    font-size: 11px;
                    font-weight: 700;
                ">
                    {html.escape(str(category))}
                </div>
            </div>
            """,
        )

    with right:
        st.markdown("#### General Properties")
        st.markdown(
            f"""
            <div class="pt-meta-pills">
                <span class="pt-meta-pill">Period {html.escape(str(selected.get("period", "—")))}</span>
                <span class="pt-meta-pill">Group {html.escape(group_display)}</span>
                <span class="pt-meta-pill">State: {html.escape(state_display)}</span>
                {f'<span class="pt-meta-pill">Shells: {html.escape(shells)}</span>' if shells else ''}
            </div>
            """,
            unsafe_allow_html=True,
        )

        properties = [
            ("Element", selected["name"]),
            ("Symbol", selected["symbol"]),
            ("Atomic number", selected["number"]),
            ("Atomic mass", f'{selected["mass"]} u'),
            ("Category", category),
            ("Period", selected.get("period", "—")),
            ("Group", group_display),
            ("Physical state", state_display),
        ]
        if shells:
            properties.append(("Electrons per shell", shells))

        col_a, col_b = st.columns(2)
        for idx, (label, value) in enumerate(properties):
            target = col_a if idx % 2 == 0 else col_b
            target.markdown(f"**{label}:** {value}")


# ============================================================
# WORKSPACE
# ============================================================

@st.fragment
def periodic_table_workspace():
    c_search, c_cat, c_state, c_reset = st.columns(
        [2.2, 1.6, 1.1, 0.8],
        vertical_alignment="bottom",
    )

    with c_search:
        search_query = st.text_input(
            "Search",
            placeholder="Name, symbol, or atomic number...",
            key="pt_search",
        )
    with c_cat:
        category_filter = st.selectbox(
            "Element family",
            ["All families"] + CATEGORIES,
            key="pt_category",
        )
    with c_state:
        state_filter = st.selectbox(
            "Physical state",
            ["All states", "Gas", "Liquid", "Solid", "Unknown"],
            key="pt_state",
        )
    with c_reset:
        st.button(
            "Reset",
            use_container_width=True,
            on_click=_reset_filters,
        )

    matched_nums = (
        {int(element["number"]) for element in search_elements(search_query)}
        if search_query.strip()
        else set(ELEMENTS_BY_NUM)
    )

    filtered_elements = [
        element
        for element in ELEMENTS
        if _matches_filters(element, matched_nums, category_filter, state_filter)
    ]
    visible_numbers = {int(element["number"]) for element in filtered_elements}
    selected_num = int(st.session_state.pt_selected)

    st.caption(
        f"Showing {len(filtered_elements)} of {len(ELEMENTS)} elements"
        f" · Selected element: #{selected_num}"
    )

    filters_active = (
        bool(search_query.strip())
        or category_filter != "All families"
        or state_filter != "All states"
    )
    if filters_active:
        if filtered_elements:
            chips = "".join(
                f'<span class="pt-filter-chip">{element["number"]} {html.escape(str(element["symbol"]))}</span>'
                for element in filtered_elements[:30]
            )
            extra = (
                f'<span class="pt-filter-chip">+{len(filtered_elements) - 30} more</span>'
                if len(filtered_elements) > 30
                else ""
            )
            st.markdown(f'<div class="pt-filter-chips">{chips}{extra}</div>', unsafe_allow_html=True)
        else:
            st.info("No elements match your selected filters.")

    render_poster_chart(selected_num, visible_numbers)

    st.divider()
    st.subheader("Element Information")

    selected = find_element(selected_num) or ELEMENTS_BY_NUM[selected_num]
    render_element_information(selected)


# ============================================================
# PAGE
# ============================================================

periodic_table_workspace()

st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
