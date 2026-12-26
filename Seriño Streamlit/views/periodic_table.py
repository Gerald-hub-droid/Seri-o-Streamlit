
"""Interactive Periodic Table of Elements."""

import streamlit as st

from core.ui import setup_page
from core.element_data import (
    ELEMENTS,
    CATEGORY_COLORS,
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

    /* -----------------------------------------------------
       USE MORE OF THE AVAILABLE SCREEN
    ----------------------------------------------------- */

    .main .block-container {
        max-width: 100% !important;
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
    }

    /* Reduce vertical spacing between Streamlit blocks */
    [data-testid="stVerticalBlock"] {
        gap: 0.55rem !important;
    }

    /* Reduce horizontal gaps between the 18 table columns */
    [data-testid="stHorizontalBlock"] {
        gap: 0.18rem !important;
    }

    /* -----------------------------------------------------
       HERO
    ----------------------------------------------------- */

    .pt-hero {
        background: linear-gradient(120deg, #173e58, #176b72);
        padding: 17px 22px;
        border-radius: 14px;
        margin-bottom: 10px;
        color: white;
    }

    .pt-hero h1 {
        color: white;
        font-size: 25px;
        margin: 0 0 5px 0;
    }

    .pt-hero p {
        color: #d4f0ed;
        margin: 0;
        font-size: 13px;
    }

    /* -----------------------------------------------------
       SECTION HEADINGS
    ----------------------------------------------------- */

    .pt-section-title {
        font-size: 17px;
        font-weight: 750;
        margin: 9px 0 5px 0;
        color: inherit;
    }

    .pt-series-label {
        font-size: 10px;
        font-weight: 750;
        opacity: .75;
        padding: 2px 0;
        margin-top: 3px;
        letter-spacing: .5px;
    }

    /* -----------------------------------------------------
       ELEMENT TILES
    ----------------------------------------------------- */

    [class*="st-key-element_"] {
        min-width: 0 !important;
    }

    [class*="st-key-element_"] button {
        width: 100% !important;
        min-width: 0 !important;
        min-height: 54px !important;
        height: 54px !important;
        padding: 2px 0 !important;
        margin: 0 !important;
        border-radius: 5px !important;
        border-width: 1px !important;
        font-size: 9px !important;
        line-height: 1.05 !important;
        white-space: pre-line !important;
        overflow: hidden !important;
    }

    [class*="st-key-element_"] button p {
        font-size: 9px !important;
        line-height: 1.05 !important;
        margin: 0 !important;
        padding: 0 !important;
    }

    [class*="st-key-element_"] button:hover {
        filter: brightness(1.2);
        transform: translateY(-1px);
        transition: .12s ease;
    }

    /* -----------------------------------------------------
       FILTERS
    ----------------------------------------------------- */

    [data-testid="stSelectbox"],
    [data-testid="stTextInput"] {
        margin-bottom: 0 !important;
    }

    .pt-filter-note {
        font-size: 11px;
        opacity: .7;
        margin: 0 0 5px 0;
    }

    /* -----------------------------------------------------
       LEGEND
    ----------------------------------------------------- */

    .pt-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 6px 12px;
        margin: 7px 0 12px 0;
    }

    .pt-legend-item {
        display: flex;
        align-items: center;
        gap: 5px;
        font-size: 10px;
        color: var(--text-color);
    }

    .pt-legend-color {
        height: 9px;
        width: 9px;
        min-width: 9px;
        border-radius: 2px;
        display: inline-block;
    }

    /* -----------------------------------------------------
       ELEMENT DETAILS
    ----------------------------------------------------- */

    .pt-detail-symbol {
        font-size: 48px;
        font-weight: 800;
        line-height: 1;
    }

    .pt-detail-name {
        font-size: 21px;
        font-weight: 750;
        margin-top: 6px;
    }

    .pt-detail-number {
        font-size: 12px;
        opacity: .75;
    }

    /* -----------------------------------------------------
       RESPONSIVE
    ----------------------------------------------------- */

    @media (max-width: 1100px) {
        .main .block-container {
            padding-left: .5rem !important;
            padding-right: .5rem !important;
        }

        [data-testid="stHorizontalBlock"] {
            gap: 0.12rem !important;
        }

        [class*="st-key-element_"] button {
            min-height: 46px !important;
            height: 46px !important;
            font-size: 8px !important;
            padding: 1px 0 !important;
        }

        [class*="st-key-element_"] button p {
            font-size: 8px !important;
        }
    }

    @media (max-width: 700px) {
        [class*="st-key-element_"] button {
            min-height: 38px !important;
            height: 38px !important;
            font-size: 7px !important;
        }

        [class*="st-key-element_"] button p {
            font-size: 7px !important;
        }

        .pt-hero h1 {
            font-size: 20px;
        }

        .pt-hero {
            padding: 14px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# ELEMENT COLOR STYLES
# =========================================================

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

metric1, metric2, metric3 = st.columns(3, gap="small")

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

search_col, category_col, block_col = st.columns(
    [2, 1.4, 0.8],
    gap="small",
)

with search_col:
    search_query = st.text_input(
        "Search elements",
        placeholder="Name, symbol, or atomic number...",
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


period_col, group_col, reset_col = st.columns(
    [1, 1, 1],
    gap="small",
)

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
    "Select an element to view its information. "
    "Use the filters above to highlight matching elements."
)


# ---------------------------------------------------------
# RENDER ONE TABLE ROW
# ---------------------------------------------------------

def render_table_row(row_number):

    columns = st.columns(18, gap="small")

    for column_number in range(1, 19):

        with columns[column_number - 1]:

            element = element_by_position.get(
                (row_number, column_number)
            )

            if not element:
                continue

            number = element["number"]

            if number not in visible_numbers:
                continue

            is_selected = (
                st.session_state.pt_selected_element == number
            )

            mass = element["mass"]

            label = (
                f"{number}\n"
                f"{element['symbol']}\n"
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

detail_col, properties_col = st.columns(
    [1, 2],
    gap="medium",
)

with detail_col:

    color = selected_element["color"]

    st.markdown(
        f"""
        <div style="
            background:{color}22;
            border:2px solid {color};
            border-radius:14px;
            padding:20px;
            text-align:center;
        ">
            <div style="
                font-size:13px;
                text-align:left;
                opacity:.8;
            ">
                Atomic number {selected_element['number']}
            </div>

            <div class="pt-detail-symbol">
                {selected_element['symbol']}
            </div>

            <div class="pt-detail-name">
                {selected_element['name']}
            </div>

            <div style="
                margin-top:8px;
                font-size:12px;
                opacity:.8;
            ">
                {selected_element['category']}
            </div>

            <div style="
                margin-top:12px;
                font-size:12px;
            ">
                Atomic mass: {selected_element['mass']:g} u
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with properties_col:

    st.markdown("#### Basic properties")

    property1, property2 = st.columns(2, gap="small")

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
