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
    "Alkali metal": "#F7C7C9",
    "Alkaline earth metal": "#F9E1A8",
    "Transition metal": "#BBDCEB",
    "Post-transition metal": "#D8C9EF",
    "Metalloid": "#EBC9AC",
    "Nonmetal": "#C9E8C3",
    "Reactive nonmetal": "#C9E8C3",
    "Halogen": "#BDE4C5",
    "Noble gas": "#F2C9DF",
    "Lanthanide": "#B9E4DE",
    "Actinide": "#CBE5B5",
}

CATEGORY_BORDER = {
    "Alkali metal": "#D98D93",
    "Alkaline earth metal": "#D4B36D",
    "Transition metal": "#80B6CC",
    "Post-transition metal": "#A995CC",
    "Metalloid": "#C49A78",
    "Nonmetal": "#86B77D",
    "Reactive nonmetal": "#86B77D",
    "Halogen": "#80B88A",
    "Noble gas": "#D49AB9",
    "Lanthanide": "#78BDB4",
    "Actinide": "#8DB66F",
}

DEFAULT_BG = "#DCE3EA"
DEFAULT_BORDER = "#AAB6C2"

STATE_COLORS = {
    "gas": "#C62828",
    "liquid": "#1565C0",
    "solid": "#172033",
    "unknown": "#64748B",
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

    if (
        category_filter != "All families"
        and element.get("category") != category_filter
    ):
        return False

    if (
        state_filter != "All states"
        and _state_bucket(element) != state_filter.lower()
    ):
        return False

    return True


def _reset_filters():
    st.session_state.pt_search = ""
    st.session_state.pt_category = "All families"
    st.session_state.pt_state = "All states"


def _element_label(element: dict) -> str:
    return (
        f"{element['number']}\n"
        f"{element['symbol']}\n"
        f"{element['name']}\n"
        f"{element['mass']}"
    )


# ============================================================
# PERIODIC TABLE STYLING
# ============================================================

def _periodic_table_css():
    css = """
    <style>
    .pt-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 10px;
        margin: 8px 0 15px 0;
    }

    .pt-heading-title {
        font-size: 22px;
        font-weight: 850;
        letter-spacing: -0.6px;
        color: var(--text-color);
    }

    .pt-heading-subtitle {
        font-size: 11px;
        color: var(--text-color);
        opacity: 0.65;
    }

    .pt-group-label {
        text-align: center;
        font-size: 10px;
        font-weight: 800;
        color: var(--text-color);
        line-height: 1.3;
        padding: 5px 0 9px 0;
    }

    .pt-group-label span {
        display: block;
        font-size: 8px;
        font-weight: 600;
        opacity: 0.65;
    }

    .pt-period-label {
        font-size: 10px;
        font-weight: 800;
        color: var(--text-color);
        opacity: 0.65;
        text-align: center;
        padding-top: 35px;
    }

    /* Element tile buttons */
    div[class*="st-key-pt_btn_"] {
        margin-bottom: 5px;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] {
        width: 100%;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button {
        min-height: 91px !important;
        height: 91px !important;
        width: 100% !important;
        padding: 5px 2px !important;
        border-radius: 7px !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.10) !important;
        white-space: pre-line !important;
        overflow: hidden !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button p {
        white-space: pre-line !important;
        line-height: 1.22 !important;
        font-size: 9px !important;
        font-weight: 650 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 9px rgba(15, 23, 42, 0.18) !important;
        filter: brightness(1.035);
    }

    div[class*="st-key-pt_btn_"] [data-testid="stButton"] button:focus {
        outline: none !important;
    }

    .pt-series-label {
        font-size: 11px;
        font-weight: 800;
        color: var(--text-color);
        padding: 9px 0 4px 0;
        letter-spacing: 0.2px;
    }

    .pt-legend-panel {
        margin-top: 15px;
        padding: 13px 15px;
        border: 1px solid rgba(128, 145, 165, 0.35);
        border-radius: 10px;
        background: rgba(128, 145, 165, 0.07);
    }

    .pt-legend-title {
        font-size: 12px;
        font-weight: 850;
        margin-bottom: 10px;
        color: var(--text-color);
    }

    .pt-legend-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 9px 17px;
    }

    .pt-legend-item {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 10px;
        color: var(--text-color);
    }

    .pt-legend-swatch {
        width: 12px;
        height: 12px;
        min-width: 12px;
        border-radius: 3px;
        border: 1px solid rgba(15, 23, 42, 0.2);
    }

    .pt-state-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 13px;
        margin-top: 12px;
        padding-top: 10px;
        border-top: 1px solid rgba(128, 145, 165, 0.25);
    }

    .pt-state-item {
        display: flex;
        align-items: center;
        gap: 5px;
        font-size: 10px;
        color: var(--text-color);
    }

    .pt-state-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
    }

    .pt-table-note {
        font-size: 10px;
        opacity: 0.65;
        margin-top: 8px;
        color: var(--text-color);
    }

    @media (max-width: 900px) {
        div[class*="st-key-pt_btn_"] [data-testid="stButton"] button {
            min-height: 76px !important;
            height: 76px !important;
        }

        div[class*="st-key-pt_btn_"] [data-testid="stButton"] button p {
            font-size: 8px !important;
        }
    }
    """

    # Individual category colors and selected tile borders.
    for number, element in ELEMENTS_BY_NUM.items():
        category = element.get("category", "Unknown")
        background = CATEGORY_BG.get(category, DEFAULT_BG)
        border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

        selected = number == int(st.session_state.pt_selected)

        selected_border = (
            "3px solid #2563EB"
            if selected
            else f"1px solid {border}"
        )

        css += f"""
        div.st-key-pt_btn_{number} [data-testid="stButton"] button {{
            background: {background} !important;
            border: {selected_border} !important;
            color: #172033 !important;
        }}
        """

    css += "</style>"
    st.markdown(css, unsafe_allow_html=True)


# ============================================================
# INTERACTIVE ELEMENT TILE
# ============================================================

def _render_element_button(element: dict, visible_numbers: set[int]):
    number = int(element["number"])
    category = element.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

    with st.container(key=f"pt_btn_{number}"):
        if st.button(
            _element_label(element),
            key=f"element_select_{number}",
            use_container_width=True,
            disabled=number not in visible_numbers,
            help=f"Select {element['name']} ({element['symbol']})",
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
    _periodic_table_css()

    st.markdown(
        """
        <div class="pt-heading">
            <div>
                <div class="pt-heading-title">
                    PERIODIC TABLE OF ELEMENTS
                </div>
                <div class="pt-heading-subtitle">
                    The arrangement of chemical elements by atomic number,
                    electron configuration, and recurring chemical properties.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Group numbers and traditional group labels.
    group_columns = st.columns(18, gap="small")

    for group, column in enumerate(group_columns, start=1):
        with column:
            st.markdown(
                f"""
                <div class="pt-group-label">
                    {group}
                    <span>{GROUP_LABELS[group]}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Main table: periods 1 through 7.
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

    # Lanthanide and actinide series.
    st.markdown(
        '<div class="pt-series-label">LANTHANIDE SERIES</div>',
        unsafe_allow_html=True,
    )

    lanthanide_columns = st.columns(18, gap="small")

    for number in range(57, 72):
        element = ELEMENTS_BY_NUM.get(number)

        if element:
            with lanthanide_columns[number - 54]:
                _render_element_button(element, visible_numbers)

    st.markdown(
        '<div class="pt-series-label">ACTINIDE SERIES</div>',
        unsafe_allow_html=True,
    )

    actinide_columns = st.columns(18, gap="small")

    for number in range(89, 104):
        element = ELEMENTS_BY_NUM.get(number)

        if element:
            with actinide_columns[number - 86]:
                _render_element_button(element, visible_numbers)

    # Embedded category and physical-state legend.
    legend_html = """
    <div class="pt-legend-panel">
        <div class="pt-legend-title">ELEMENT CLASSIFICATION</div>
        <div class="pt-legend-grid">
    """

    for label, category in LEGEND_ITEMS:
        if category == "Unknown":
            background = DEFAULT_BG
            border = DEFAULT_BORDER
        else:
            background = CATEGORY_BG.get(category, DEFAULT_BG)
            border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

        legend_html += f"""
        <div class="pt-legend-item">
            <span class="pt-legend-swatch"
                style="background:{background};border-color:{border};">
            </span>
            {html.escape(label)}
        </div>
        """

    legend_html += """
        </div>
        <div class="pt-state-legend">
            <div class="pt-legend-item">
                <span class="pt-state-dot" style="background:#C62828;"></span>
                Gas
            </div>
            <div class="pt-legend-item">
                <span class="pt-state-dot" style="background:#1565C0;"></span>
                Liquid
            </div>
            <div class="pt-legend-item">
                <span class="pt-state-dot" style="background:#172033;"></span>
                Solid
            </div>
            <div class="pt-legend-item">
                <span class="pt-state-dot" style="background:#64748B;"></span>
                Unknown state
            </div>
            <span class="pt-table-note">
                Element names are colored according to their physical state.
                Select any available element to view its properties.
            </span>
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

    left, right = st.columns([1, 2], vertical_alignment="top")

    with left:
        st.html(
            f"""
            <div style="
                background:{background};
                border:2px solid {border};
                border-radius:12px;
                padding:22px 15px;
                text-align:center;
                color:#172033;
                box-shadow:0 3px 10px rgba(15,23,42,0.08);
            ">
                <div style="
                    font-size:11px;
                    font-weight:800;
                    letter-spacing:1px;
                ">
                    ATOMIC NUMBER {selected["number"]}
                </div>

                <div style="
                    font-size:65px;
                    font-weight:900;
                    line-height:1.1;
                    margin:8px 0;
                ">
                    {html.escape(str(selected["symbol"]))}
                </div>

                <div style="
                    font-size:19px;
                    font-weight:850;
                    color:{name_color};
                ">
                    {html.escape(str(selected["name"]))}
                </div>

                <div style="
                    font-size:13px;
                    font-weight:650;
                    margin-top:8px;
                ">
                    {html.escape(str(selected["mass"]))} u
                </div>

                <div style="
                    font-size:11px;
                    font-weight:650;
                    margin-top:8px;
                    opacity:0.8;
                ">
                    {html.escape(str(category))}
                </div>
            </div>
            """,
        )

    with right:
        st.markdown("#### General Properties")

        group = selected.get("group")
        cas_label = GROUP_LABELS.get(group, "") if group else ""

        properties = [
            ("Element", selected["name"]),
            ("Symbol", selected["symbol"]),
            ("Atomic number", selected["number"]),
            ("Atomic mass", f'{selected["mass"]} u'),
            ("Category", category),
            ("Period", selected.get("period", "—")),
            (
                "Group",
                f"{group} ({cas_label})" if group else "f-block",
            ),
            ("Physical state", selected.get("state", "Unknown")),
        ]

        if shells:
            properties.append(("Electrons per shell", shells))

        for label, value in properties:
            st.write(f"**{label}:** {value}")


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

    if search_query.strip():
        matched_nums = {
            int(element["number"])
            for element in search_elements(search_query)
        }
    else:
        matched_nums = set(ELEMENTS_BY_NUM)

    filtered_elements = [
        element
        for element in ELEMENTS
        if _matches_filters(
            element,
            matched_nums,
            category_filter,
            state_filter,
        )
    ]

    visible_numbers = {
        int(element["number"])
        for element in filtered_elements
    }

    selected_num = int(st.session_state.pt_selected)

    st.caption(
        f"Showing {len(filtered_elements)} of {len(ELEMENTS)} elements"
        f" · Selected element: #{selected_num}"
    )

    if (
        search_query.strip()
        or category_filter != "All families"
        or state_filter != "All states"
    ):
        if filtered_elements:
            matches = ", ".join(
                f'{element["number"]} {element["symbol"]}'
                for element in filtered_elements
            )
            st.caption(f"Matching elements: {matches}")
        else:
            st.caption("No elements match your selected filters.")

    render_poster_chart(selected_num, visible_numbers)

    st.divider()
    st.subheader("Element Information")

    selected = (
        find_element(selected_num)
        or ELEMENTS_BY_NUM[selected_num]
    )

    render_element_information(selected)


# ============================================================
# PAGE
# ============================================================

periodic_table_workspace()

st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
