
"""Interactive Periodic Table of Elements."""

import streamlit as st

from core.ui import setup_page
from core.element_data import (
    ELEMENTS,
    CATEGORY_COLORS,
    LANTHANIDES,
    ACTINIDES,
    search_elements,
)


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Explore all 118 chemical elements and their properties.",
    "⚛️",
)


# =========================================================
# SESSION STATE
# =========================================================

if "pt_selected_element" not in st.session_state:
    st.session_state.pt_selected_element = 1


if "pt_search" not in st.session_state:
    st.session_state.pt_search = ""


# =========================================================
# PAGE STYLING
# =========================================================

st.markdown(
    """
    <style>
    .pt-hero {
        background: linear-gradient(120deg, #173e58, #176b72);
        padding: 25px 28px;
        border-radius: 18px;
        margin-bottom: 22px;
        color: white;
    }

    .pt-hero h1 {
        color: white;
        font-size: 30px;
        margin: 0 0 8px 0;
    }

    .pt-hero p {
        color: #d4f0ed;
        margin: 0;
        font-size: 14px;
    }

    .pt-section-title {
        font-size: 19px;
        font-weight: 750;
        margin: 20px 0 12px 0;
        color: inherit;
    }

    .pt-detail-symbol {
        font-size: 55px;
        font-weight: 800;
        line-height: 1;
    }

    .pt-detail-name {
        font-size: 23px;
        font-weight: 750;
        margin-top: 8px;
    }

    .pt-detail-number {
        font-size: 13px;
        opacity: .75;
    }

    .pt-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 9px 15px;
        margin: 15px 0 22px 0;
    }

    .pt-legend-item {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 11px;
        color: var(--text-color);
    }

    .pt-legend-color {
        height: 10px;
        width: 10px;
        border-radius: 3px;
        display: inline-block;
    }

    .pt-series-label {
        font-size: 12px;
        font-weight: 700;
        opacity: .75;
        padding: 5px 0;
    }

    [class*="st-key-element_"] button {
        min-height: 65px !important;
        height: 65px !important;
        padding: 3px 1px !important;
        border-radius: 7px !important;
        border-width: 1px !important;
        font-size: 11px !important;
        line-height: 1.2 !important;
        white-space: pre-line !important;
    }

    [class*="st-key-element_"] button p {
        font-size: 11px !important;
        line-height: 1.2 !important;
        margin: 0 !important;
    }

    [class*="st-key-element_"] button:hover {
        filter: brightness(1.18);
        transform: translateY(-2px);
        transition: .15s ease;
    }

    .pt-filter-note {
        font-size: 12px;
        opacity: .7;
        margin-top: -5px;
        margin-bottom: 12px;
    }

    @media (max-width: 900px) {
        [class*="st-key-element_"] button {
            min-height: 47px !important;
            height: 47px !important;
            font-size: 9px !important;
        }

        [class*="st-key-element_"] button p {
            font-size: 9px !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# HERO
# =========================================================

st.markdown(
    """
    <div class="pt-hero">
        <h1>⚛️ Periodic Table of Elements</h1>
        <p>
            Discover the building blocks of matter.
            Explore the properties and classifications of all 118 elements.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# OVERVIEW METRICS
# =========================================================

metric1, metric2, metric3 = st.columns(3)

metric1.metric("Total Elements", "118")
metric2.metric("Groups", "18")
metric3.metric("Periods", "7")


# =========================================================
# SEARCH AND FILTERS
# =========================================================

st.markdown(
    '<div class="pt-section-title">Explore the elements</div>',
    unsafe_allow_html=True,
)

search_col, category_col, block_col = st.columns([2, 1.5, 1])

with search_col:
    search_query = st.text_input(
        "Search elements",
        placeholder="Search name, symbol, or atomic number...",
        key="pt_search",
    )

with category_col:
    category_options = [
        "All classifications",
        *CATEGORY_COLORS.keys(),
    ]

    selected_category = st.selectbox(
        "Classification",
        category_options,
    )

with block_col:
    selected_block = st.selectbox(
        "Block",
        ["All blocks", "s", "p", "d", "f"],
    )


period_col, group_col, reset_col = st.columns([1, 1, 1])

with period_col:
    selected_period = st.selectbox(
        "Period",
        ["All periods", 1, 2, 3, 4, 5, 6, 7],
    )

with group_col:
    selected_group = st.selectbox(
        "Group",
        ["All groups", *range(1, 19)],
    )

with reset_col:
    st.write("")
    if st.button("Reset filters", use_container_width=True):
        st.session_state.pt_search = ""
        st.session_state.pt_selected_element = 1
        st.rerun()


# =========================================================
# FILTER ELEMENTS
# =========================================================

matching_elements = search_elements(search_query)

filtered_elements = []

for element in matching_elements:

    if (
        selected_category != "All classifications"
        and element["category"] != selected_category
    ):
        continue

    if (
        selected_block != "All blocks"
        and element["block"] != selected_block
    ):
        continue

    if (
        selected_period != "All periods"
        and element["period"] != selected_period
    ):
        continue

    if (
        selected_group != "All groups"
        and element["group"] != selected_group
    ):
        continue

    filtered_elements.append(element)


visible_numbers = {
    element["number"] for element in filtered_elements
}


# =========================================================
# ELEMENT LOOKUP
# =========================================================

element_by_position = {
    (element["table_row"], element["table_col"]): element
    for element in ELEMENTS
}

element_by_number = {
    element["number"]: element
    for element in ELEMENTS
}


# =========================================================
# PERIODIC TABLE
# =========================================================

st.markdown(
    '<div class="pt-section-title">Periodic table</div>',
    unsafe_allow_html=True,
)

st.caption(
    "Select any element tile to view its information. "
    "Use the filters above to highlight matching elements."
)


# Create CSS for each element's classification color.
element_css = []

for element in ELEMENTS:
    number = element["number"]
    color = element["color"]

    element_css.append(
        f"""
        [class*="st-key-element_{number}"] button {{
            background: {color}22 !important;
            border-color: {color} !important;
            color: var(--text-color) !important;
        }}

        [class*="st-key-element_{number}"] button:hover {{
            background: {color}55 !important;
        }}
        """
    )

st.markdown(
    "<style>" + "\n".join(element_css) + "</style>",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# RENDER ONE TABLE ROW
# ---------------------------------------------------------

def render_table_row(row_number, columns_to_show=range(1, 19)):
    columns = st.columns(
        18,
        gap="small",
    )

    for column_number in range(1, 19):

        with columns[column_number - 1]:

            if column_number not in columns_to_show:
                st.empty()
                continue

            element = element_by_position.get(
                (row_number, column_number)
            )

            if not element:
                st.empty()
                continue

            number = element["number"]

            if number not in visible_numbers:
                st.empty()
                continue

            is_selected = (
                st.session_state.pt_selected_element == number
            )

            mass = element["mass"]

            label = (
                f"{number}\n"
                f"**{element['symbol']}**\n"
                f"{mass:g}"
            )

            if st.button(
                label,
                key=f"element_{number}",
                help=(
                    f"{element['name']} | "
                    f"Atomic number: {number} | "
                    f"{element['category']}"
                ),
                use_container_width=True,
                type="primary" if is_selected else "secondary",
            ):
                st.session_state.pt_selected_element = number
                st.rerun()


# ---------------------------------------------------------
# MAIN TABLE: PERIODS 1–7
# ---------------------------------------------------------

for period in range(1, 8):
    render_table_row(period)


# ---------------------------------------------------------
# LANTHANIDES AND ACTINIDES
# ---------------------------------------------------------

st.markdown(
    '<div class="pt-series-label">LANTHANIDES</div>',
    unsafe_allow_html=True,
)

render_table_row(8)

st.markdown(
    '<div class="pt-series-label">ACTINIDES</div>',
    unsafe_allow_html=True,
)

render_table_row(9)


# =========================================================
# LEGEND
# =========================================================

st.markdown(
    '<div class="pt-section-title">Element classification</div>',
    unsafe_allow_html=True,
)

legend_html = '<div class="pt-legend">'

for category, color in CATEGORY_COLORS.items():
    legend_html += f"""
        <div class="pt-legend-item">
            <span class="pt-legend-color"
                  style="background:{color};"></span>
            <span>{category}</span>
        </div>
    """

legend_html += "</div>"

st.markdown(
    legend_html,
    unsafe_allow_html=True,
)


# =========================================================
# SELECTED ELEMENT DETAILS
# =========================================================

selected_element = element_by_number.get(
    st.session_state.pt_selected_element,
    ELEMENTS[0],
)

st.divider()

st.markdown(
    '<div class="pt-section-title">Element information</div>',
    unsafe_allow_html=True,
)

detail_col, properties_col = st.columns([1, 2])

with detail_col:
    color = selected_element["color"]

    st.markdown(
        f"""
        <div style="
            background:{color}22;
            border:2px solid {color};
            border-radius:18px;
            padding:25px;
            text-align:center;
        ">
            <div style="
                font-size:14px;
                text-align:left;
                opacity:.8;
            ">
                {selected_element['number']}
            </div>

            <div class="pt-detail-symbol">
                {selected_element['symbol']}
            </div>

            <div class="pt-detail-name">
                {selected_element['name']}
            </div>

            <div style="
                margin-top:10px;
                font-size:13px;
                opacity:.8;
            ">
                {selected_element['category']}
            </div>

            <div style="
                margin-top:14px;
                font-size:13px;
            ">
                Atomic mass: {selected_element['mass']:g} u
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with properties_col:
    st.markdown("#### Basic properties")

    property1, property2 = st.columns(2)

    with property1:
        st.metric(
            "Atomic number",
            selected_element["number"],
        )

        st.metric(
            "Group",
            selected_element["group"],
        )

    with property2:
        st.metric(
            "Atomic mass",
            f"{selected_element['mass']:g} u",
        )

        st.metric(
            "Period",
            selected_element["period"],
        )

    st.markdown(
        f"""
        | Property | Information |
        |---|---|
        | Element name | {selected_element['name']} |
        | Chemical symbol | {selected_element['symbol']} |
        | Classification | {selected_element['category']} |
        | Atomic number | {selected_element['number']} |
        | Relative atomic mass | {selected_element['mass']:g} u |
        | Group | {selected_element['group']} |
        | Period | {selected_element['period']} |
        | Block | {selected_element['block'].upper()} |
        """
    )


# =========================================================
# SEARCH RESULTS
# =========================================================

if search_query:
    st.caption(
        f"Search results: {len(filtered_elements)} matching element(s)."
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "The Engineer's Hub • Periodic Table of Elements • "
    "Reference data for educational use."
)
