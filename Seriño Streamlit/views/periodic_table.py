
"""Interactive Periodic Table of Elements."""

import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'Explore all 118 chemical elements and their properties.',
    '⚛️',
    pills=['118 elements', 'Interactive reference', 'Element explorer'],
)


# ============================================================
# CLASSIFICATION COLORS
# ============================================================

CATEGORY_COLORS = {
    'Alkali metal': '#e76f51',
    'Alkaline earth metal': '#e9a23b',
    'Transition metal': '#d6b84c',
    'Post-transition metal': '#6da9d8',
    'Metalloid': '#5bb89a',
    'Nonmetal': '#58a6a6',
    'Halogen': '#8c83d8',
    'Noble gas': '#bd83d8',
    'Lanthanide': '#d982a6',
    'Actinide': '#bd7795',
    'Unknown': '#64748b',
}


# ============================================================
# SESSION STATE
# ============================================================

if 'pt_selected' not in st.session_state:
    st.session_state.pt_selected = 26

if 'pt_search' not in st.session_state:
    st.session_state.pt_search = ''


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>
    .pt-element {
        border-radius: 8px;
        min-height: 76px;
        padding: 5px 2px;
        text-align: center;
        border: 1px solid rgba(255,255,255,.13);
        background: #17243a;
        color: white;
    }

    .pt-number {
        font-size: 10px;
        opacity: .8;
        text-align: left;
        padding-left: 5px;
    }

    .pt-symbol {
        font-size: 23px;
        font-weight: 800;
        line-height: 1.2;
    }

    .pt-name {
        font-size: 9px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .pt-mass {
        font-size: 9px;
        opacity: .75;
    }

    .pt-legend {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        margin: 4px 10px 4px 0;
        font-size: 11px;
        color: #cbd5e1;
    }

    .pt-dot {
        height: 10px;
        width: 10px;
        border-radius: 3px;
        display: inline-block;
    }

    .pt-detail-symbol {
        font-size: 64px;
        font-weight: 800;
        line-height: 1;
    }

    .pt-detail-number {
        color: #94a3b8;
        font-size: 13px;
        letter-spacing: 1px;
    }

    .pt-detail-name {
        font-size: 25px;
        font-weight: 800;
        margin-top: 5px;
    }

    .pt-detail-category {
        display: inline-block;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 700;
        color: #fff;
    }

    div[data-testid="stButton"] button {
        min-height: 0;
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# PAGE HEADER
# ============================================================

st.markdown("## ⚛️ Periodic Table of Elements")

st.caption(
    "Explore the chemical elements, their classifications, "
    "atomic numbers, and fundamental properties."
)

st.write("")


# ============================================================
# SEARCH
# ============================================================

search_col, clear_col = st.columns([5, 1])

with search_col:
    search_query = st.text_input(
        "Search elements",
        placeholder="Search by element name, symbol, or atomic number...",
        key="pt_search",
        label_visibility="collapsed",
    )

with clear_col:
    if st.button("Clear", width="stretch"):
        st.session_state.pt_search = ''
        st.rerun()


# ============================================================
# FILTER
# ============================================================

categories = ['All classifications'] + list(CATEGORY_COLORS)

selected_category = st.selectbox(
    "Filter by classification",
    categories,
)


# ============================================================
# ELEMENT LEGEND
# ============================================================

with st.container(border=True):

    st.markdown("##### Element classifications")

    legend_items = [
        ('Alkali metal', CATEGORY_COLORS['Alkali metal']),
        ('Alkaline earth metal', CATEGORY_COLORS['Alkaline earth metal']),
        ('Transition metal', CATEGORY_COLORS['Transition metal']),
        ('Post-transition metal', CATEGORY_COLORS['Post-transition metal']),
        ('Metalloid', CATEGORY_COLORS['Metalloid']),
        ('Nonmetal', CATEGORY_COLORS['Nonmetal']),
        ('Halogen', CATEGORY_COLORS['Halogen']),
        ('Noble gas', CATEGORY_COLORS['Noble gas']),
        ('Lanthanide', CATEGORY_COLORS['Lanthanide']),
        ('Actinide', CATEGORY_COLORS['Actinide']),
    ]

    legend_html = ''

    for label, color in legend_items:
        legend_html += (
            f'<span class="pt-legend">'
            f'<span class="pt-dot" style="background:{color}"></span>'
            f'{label}</span>'
        )

    st.markdown(legend_html, unsafe_allow_html=True)


# ============================================================
# FILTERED ELEMENTS
# ============================================================

filtered = search_elements(search_query)

if selected_category != 'All classifications':
    filtered = [
        element for element in filtered
        if element['category'] == selected_category
    ]

filtered_numbers = {
    element['number'] for element in filtered
}

st.caption(f"Showing {len(filtered)} of 118 elements.")


# ============================================================
# PERIODIC TABLE GRID
# ============================================================

st.markdown("##### Periodic table")

if not search_query and selected_category == 'All classifications':

    for row_number in range(1, 11):

        row_elements = [
            element for element in ELEMENTS
            if element['row'] == row_number
        ]

        if not row_elements:
            continue

        columns = st.columns(18, gap="small")

        for element in row_elements:

            column_index = element['column'] - 1

            if column_index < 0 or column_index >= 18:
                continue

            with columns[column_index]:

                color = CATEGORY_COLORS.get(
                    element['category'],
                    CATEGORY_COLORS['Unknown'],
                )

                selected = (
                    element['number']
                    == st.session_state.pt_selected
                )

                border = (
                    '3px solid #ffffff'
                    if selected else
                    '1px solid rgba(255,255,255,.15)'
                )

                st.markdown(
                    f"""
                    <div style="
                        background:{color}22;
                        border:{border};
                        border-radius:7px;
                        padding:4px 2px;
                        min-height:72px;
                        text-align:center;
                        ">
                        <div style="
                            font-size:9px;
                            text-align:left;
                            padding-left:3px;
                            color:#cbd5e1;">
                            {element['number']}
                        </div>
                        <div style="
                            font-size:20px;
                            font-weight:800;
                            color:{color};">
                            {element['symbol']}
                        </div>
                        <div style="
                            font-size:8px;
                            color:#e2e8f0;
                            overflow:hidden;
                            white-space:nowrap;">
                            {element['name']}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button(
                    "Select",
                    key=f"pt_select_{element['number']}",
                    width="stretch",
                ):
                    st.session_state.pt_selected = element['number']
                    st.rerun()

        st.write("")

else:

    result_columns = st.columns(6, gap="small")

    for index, element in enumerate(filtered):

        with result_columns[index % 6]:

            color = CATEGORY_COLORS.get(
                element['category'],
                CATEGORY_COLORS['Unknown'],
            )

            st.markdown(
                f"""
                <div style="
                    background:{color}22;
                    border:1px solid {color};
                    border-radius:9px;
                    padding:10px;
                    text-align:center;
                    min-height:105px;">
                    <div style="font-size:10px;color:#94a3b8;">
                        {element['number']}
                    </div>
                    <div style="
                        font-size:26px;
                        font-weight:800;
                        color:{color};">
                        {element['symbol']}
                    </div>
                    <div style="font-size:11px;color:#e2e8f0;">
                        {element['name']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(
                "View element",
                key=f"pt_search_select_{element['number']}",
                width="stretch",
            ):
                st.session_state.pt_selected = element['number']
                st.rerun()


# ============================================================
# SELECTED ELEMENT
# ============================================================

st.divider()

selected_element = find_element(
    st.session_state.pt_selected
)

if selected_element:

    color = CATEGORY_COLORS.get(
        selected_element['category'],
        CATEGORY_COLORS['Unknown'],
    )

    st.markdown("### Element information")

    detail_left, detail_right = st.columns(
        [1, 2],
        gap="large",
    )

    with detail_left:

        with st.container(border=True):

            st.markdown(
                f"""
                <div style="text-align:center;padding:20px 5px;">
                    <div class="pt-detail-number">
                        ATOMIC NUMBER {selected_element['number']}
                    </div>
                    <div class="pt-detail-symbol" style="color:{color};">
                        {selected_element['symbol']}
                    </div>
                    <div class="pt-detail-name">
                        {selected_element['name']}
                    </div>
                    <div style="margin-top:12px;">
                        <span class="pt-detail-category"
                        style="background:{color};">
                            {selected_element['category']}
                        </span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    with detail_right:

        with st.container(border=True):

            st.markdown("#### General properties")

            property_left, property_right = st.columns(2)

            with property_left:
                st.markdown("**Atomic number**")
                st.write(selected_element['number'])

                st.markdown("**Atomic mass**")
                st.write(f"{selected_element['mass']} u")

                st.markdown("**Group**")
                st.write(
                    selected_element['group']
                    if selected_element['group']
                    else "f-block"
                )

            with property_right:
                st.markdown("**Period**")
                st.write(selected_element['period'])

                st.markdown("**Classification**")
                st.write(selected_element['category'])

                st.markdown("**Physical state**")
                st.write(selected_element['state'])

            st.caption(
                "Atomic mass is expressed in unified atomic mass units (u). "
                "Some radioactive elements are represented by a mass number "
                "for a commonly cited isotope."
            )


# ============================================================
# QUICK ELEMENT LOOKUP
# ============================================================

st.divider()

st.markdown("##### Quick element lookup")

lookup_query = st.text_input(
    "Enter an element name, symbol, or atomic number",
    placeholder="Example: Fe, Iron, or 26",
    key="pt_quick_lookup",
)

if lookup_query:

    result = find_element(lookup_query)

    if result:

        st.success(
            f"{result['name']} ({result['symbol']}) — "
            f"Atomic number {result['number']}, "
            f"atomic mass {result['mass']} u."
        )

        if st.button(
            "Show this element",
            key="pt_quick_show",
        ):
            st.session_state.pt_selected = result['number']
            st.rerun()

    else:
        st.warning("No matching element was found.")


st.caption(
    "The Engineer's Hub · Periodic Table of Elements"
)
