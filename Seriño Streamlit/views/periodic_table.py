
"""Authentic interactive Periodic Table of Elements."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


# ============================================================
# PAGE CONFIGURATION
# ============================================================

setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'Explore all 118 chemical elements and their properties.',
    '⚛️',
    pills=['118 elements', '18 groups', 'Interactive reference'],
)


# ============================================================
# ELEMENT FAMILY COLORS
# ============================================================

CATEGORY_COLORS = {
    'Alkali metal': '#e85d4a',
    'Alkaline earth metal': '#e9a23b',
    'Transition metal': '#d6b84c',
    'Post-transition metal': '#6da9d8',
    'Metalloid': '#55b89b',
    'Nonmetal': '#55a6a6',
    'Halogen': '#8d83d8',
    'Noble gas': '#b77bd1',
    'Lanthanide': '#d982a6',
    'Actinide': '#bd7795',
    'Unknown': '#64748b',
}

CATEGORIES = list(CATEGORY_COLORS.keys())


# ============================================================
# SESSION STATE
# ============================================================

if 'pt_selected' not in st.session_state:
    st.session_state.pt_selected = 26

if 'pt_search' not in st.session_state:
    st.session_state.pt_search = ''

if 'pt_category' not in st.session_state:
    st.session_state.pt_category = 'All classifications'


# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    /* PAGE WIDTH */

    .block-container {
        max-width: 1650px !important;
        padding-left: 22px !important;
        padding-right: 22px !important;
    }

    /* INTRODUCTION */

    .pt-heading {
        font-size: 1.2rem;
        font-weight: 800;
        color: #e8edf5;
        letter-spacing: 1.5px;
    }

    .pt-subheading {
        color: #94a3b8;
        font-size: 0.85rem;
        margin-top: 3px;
    }

    /* TABLE OUTER FRAME */

    .st-key-pt_table_scroll {
        width: 100% !important;
        overflow-x: auto !important;
        overflow-y: hidden !important;
        padding: 15px 12px !important;
        background: #101a2b;
        border: 1px solid #35445b;
        border-radius: 5px;
    }

    .st-key-pt_table_scroll [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 4px !important;
        width: max-content !important;
        min-width: 100% !important;
    }

    .st-key-pt_table_scroll [data-testid="column"] {
        flex: 0 0 78px !important;
        width: 78px !important;
        min-width: 78px !important;
    }

    /* GROUP NUMBERS */

    .pt-group-number {
        color: #aab7ca;
        text-align: center;
        font-size: 11px;
        font-weight: 800;
        padding: 5px 0 9px;
    }

    /* PERIOD NUMBERS */

    .pt-period-number {
        color: #aab7ca;
        font-size: 12px;
        font-weight: 800;
        text-align: center;
        padding-top: 4px;
    }

    /* ELEMENT BUTTONS */

    .st-key-pt_table_scroll [data-testid="stButton"] {
        margin: 0 !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button {
        height: 100px !important;
        min-height: 100px !important;
        width: 100% !important;
        padding: 5px 2px !important;
        border-radius: 3px !important;
        border: 1px solid #64748b !important;
        background: #202c3e !important;
        box-shadow: none !important;
        transition: border-color .12s ease, transform .12s ease !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button:hover {
        border: 2px solid #ffffff !important;
        transform: scale(1.035);
        z-index: 2;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button p {
        white-space: pre-line !important;
        text-align: center !important;
        font-size: 9px !important;
        line-height: 1.45 !important;
        font-weight: 500 !important;
        color: #e2e8f0 !important;
    }

    /* CATEGORY TILE COLORS */

    .st-key-pt_table_scroll .st-key-pt_tile_1 button,
    .st-key-pt_table_scroll .st-key-pt_tile_6 button,
    .st-key-pt_table_scroll .st-key-pt_tile_7 button,
    .st-key-pt_table_scroll .st-key-pt_tile_8 button,
    .st-key-pt_table_scroll .st-key-pt_tile_15 button,
    .st-key-pt_table_scroll .st-key-pt_tile_16 button,
    .st-key-pt_table_scroll .st-key-pt_tile_34 button {
        background: #173c43 !important;
        border-color: #55a6a6 !important;
    }

    /* PLACEHOLDER CELLS */

    .pt-placeholder {
        height: 100px;
        box-sizing: border-box;
        border: 1px dashed #64748b;
        border-radius: 3px;
        background: #172438;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #cbd5e1;
        font-size: 10px;
        line-height: 1.5;
    }

    .pt-placeholder strong {
        color: #ffffff;
        font-size: 17px;
    }

    /* F-BLOCK LABELS */

    .pt-series-heading {
        color: #cbd5e1;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.4px;
        text-transform: uppercase;
        margin: 17px 0 7px;
    }

    /* SELECTED TILE */

    .st-key-pt_table_scroll .st-key-pt_tile_selected button {
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 0 2px #94a3b8 !important;
    }

    /* LEGEND */

    .pt-legend {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        margin: 5px 13px 5px 0;
        color: #cbd5e1;
        font-size: 11px;
    }

    .pt-dot {
        width: 11px;
        height: 11px;
        border-radius: 2px;
        display: inline-block;
    }

    /* DETAIL CARD */

    .pt-detail-card {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 6px;
        padding: 25px 15px;
        text-align: center;
        min-height: 255px;
    }

    .pt-detail-number {
        color: #aab7ca;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    .pt-detail-symbol {
        font-size: 78px;
        font-weight: 900;
        line-height: 1.3;
    }

    .pt-detail-name {
        color: #f8fafc;
        font-size: 24px;
        font-weight: 800;
    }

    .pt-detail-mass {
        color: #aab7ca;
        font-size: 13px;
        margin-top: 7px;
    }

    .pt-detail-category {
        display: inline-block;
        padding: 5px 11px;
        border-radius: 3px;
        color: white;
        font-size: 10px;
        font-weight: 800;
        margin-top: 12px;
    }

    .pt-info-box {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 5px;
        padding: 12px;
        min-height: 78px;
    }

    .pt-info-label {
        color: #94a3b8;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: .8px;
        text-transform: uppercase;
    }

    .pt-info-value {
        color: #f1f5f9;
        font-size: 16px;
        font-weight: 750;
        margin-top: 7px;
        overflow-wrap: anywhere;
    }

    /* SEARCH RESULTS */

    .pt-result {
        background: #172438;
        border: 1px solid #40516a;
        border-radius: 5px;
        padding: 12px;
        text-align: center;
        margin-bottom: 7px;
    }

    .pt-result-symbol {
        font-size: 32px;
        font-weight: 900;
    }

    .pt-result-number {
        color: #94a3b8;
        font-size: 10px;
    }

    .pt-result-name {
        color: #f1f5f9;
        font-size: 12px;
        font-weight: 700;
    }

    @media (max-width: 768px) {
        .block-container {
            padding-left: 10px !important;
            padding-right: 10px !important;
        }

        .st-key-pt_table_scroll [data-testid="column"] {
            flex: 0 0 68px !important;
            width: 68px !important;
            min-width: 68px !important;
        }

        .st-key-pt_table_scroll [data-testid="stButton"] button {
            height: 90px !important;
            min-height: 90px !important;
        }

        .pt-placeholder {
            height: 90px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HELPERS
# ============================================================

def element_color(element):
    return CATEGORY_COLORS.get(
        element.get('category', 'Unknown'),
        CATEGORY_COLORS['Unknown'],
    )


def element_label(element):
    """Create a compact, authentic periodic-table tile label."""

    number = element['number']
    symbol = element['symbol']
    name = element['name']
    mass = element['mass']

    return (
        f"{number}\n"
        f"**{symbol}**\n"
        f"{name}\n"
        f"{mass}"
    )


def render_element_button(element, key_prefix='main'):
    """Render a selectable element tile."""

    number = element['number']

    selected = number == st.session_state.pt_selected

    container_key = (
        'pt_tile_selected'
        if selected
        else f'pt_tile_{number}'
    )

    with st.container(key=container_key):

        if st.button(
            element_label(element),
            key=f'pt_{key_prefix}_{number}',
            width='stretch',
            help=f"{element['name']} — Atomic number {number}",
        ):
            st.session_state.pt_selected = number
            st.rerun()


def render_placeholder(title, subtitle):
    """Render the lanthanide or actinide position marker."""

    st.markdown(
        f"""
        <div class="pt-placeholder">
            <strong>{html.escape(title)}</strong>
            {html.escape(subtitle)}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_box(label, value):
    """Render one element information box."""

    st.markdown(
        f"""
        <div class="pt-info-box">
            <div class="pt-info-label">
                {html.escape(str(label))}
            </div>
            <div class="pt-info-value">
                {html.escape(str(value))}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# PAGE HEADING
# ============================================================

st.markdown(
    """
    <div class="pt-heading">
        THE PERIODIC TABLE OF ELEMENTS
    </div>
    <div class="pt-subheading">
        A structured reference of the 118 known chemical elements.
        Select an element to inspect its properties.
    </div>
    """,
    unsafe_allow_html=True,
)

st.write('')


# ============================================================
# SEARCH AND CLASSIFICATION FILTER
# ============================================================

search_col, category_col, reset_col = st.columns(
    [3, 2, 0.8],
    vertical_alignment='bottom',
)

with search_col:

    search_query = st.text_input(
        'Search element',
        placeholder='Element name, symbol, or atomic number...',
        key='pt_search',
    )

with category_col:

    selected_category = st.selectbox(
        'Element family',
        ['All classifications'] + CATEGORIES,
        key='pt_category',
    )

with reset_col:

    if st.button('Reset', width='stretch'):
        st.session_state.pt_search = ''
        st.session_state.pt_category = 'All classifications'
        st.rerun()


# ============================================================
# CLASSIFICATION LEGEND
# ============================================================

with st.expander('Element family color legend', expanded=True):

    legend_html = '<div>'

    for category, color in CATEGORY_COLORS.items():

        if category == 'Unknown':
            continue

        legend_html += (
            '<span class="pt-legend">'
            f'<span class="pt-dot" style="background:{color}"></span>'
            f'{html.escape(category)}'
            '</span>'
        )

    legend_html += '</div>'

    st.markdown(legend_html, unsafe_allow_html=True)


# ============================================================
# FILTER ELEMENTS
# ============================================================

filtered = search_elements(search_query)

if selected_category != 'All classifications':

    filtered = [
        element for element in filtered
        if element.get('category') == selected_category
    ]

st.caption(
    f"Showing {len(filtered)} of {len(ELEMENTS)} elements."
)


# ============================================================
# AUTHENTIC PERIODIC TABLE
# ============================================================

st.markdown('### Periodic table')

if not search_query and selected_category == 'All classifications':

    # All 18 group headings.

    with st.container(key='pt_table_scroll'):

        group_columns = st.columns(18, gap='small')

        for group, column in enumerate(group_columns, start=1):

            with column:
                st.markdown(
                    f'<div class="pt-group-number">{group}</div>',
                    unsafe_allow_html=True,
                )

        # Main table: periods 1 through 7.

        for period in range(1, 8):

            row_columns = st.columns(
                [0.30] + [1] * 18,
                gap='small',
            )

            with row_columns[0]:

                st.markdown(
                    f'<div class="pt-period-number">{period}</div>',
                    unsafe_allow_html=True,
                )

            period_elements = [
                element for element in ELEMENTS
                if element['period'] == period
                and element['row'] == period
            ]

            elements_by_column = {
                element['column']: element
                for element in period_elements
            }

            for group in range(1, 19):

                column = row_columns[group]

                with column:

                    element = elements_by_column.get(group)

                    if element:

                        render_element_button(element)

                    elif period == 6 and group == 3:

                        render_placeholder(
                            '57–71',
                            'Lanthanides',
                        )

                    elif period == 7 and group == 3:

                        render_placeholder(
                            '89–103',
                            'Actinides',
                        )

                    else:
                        st.write('')

        # Lanthanide series.

        st.markdown(
            '<div class="pt-series-heading">'
            'Lanthanide series · 57–71'
            '</div>',
            unsafe_allow_html=True,
        )

        lanthanide_columns = st.columns(
            [0.30] + [1] * 18,
            gap='small',
        )

        with lanthanide_columns[0]:
            st.markdown(
                '<div class="pt-period-number">6</div>',
                unsafe_allow_html=True,
            )

        lanthanides = [
            element for element in ELEMENTS
            if element['category'] == 'Lanthanide'
        ]

        for index, column in enumerate(lanthanide_columns[1:], start=1):

            with column:

                element = next(
                    (
                        item for item in lanthanides
                        if item['column'] == index + 2
                    ),
                    None,
                )

                if element:
                    render_element_button(element, 'lanthanide')
                else:
                    st.write('')

        # Actinide series.

        st.markdown(
            '<div class="pt-series-heading">'
            'Actinide series · 89–103'
            '</div>',
            unsafe_allow_html=True,
        )

        actinide_columns = st.columns(
            [0.30] + [1] * 18,
            gap='small',
        )

        with actinide_columns[0]:
            st.markdown(
                '<div class="pt-period-number">7</div>',
                unsafe_allow_html=True,
            )

        actinides = [
            element for element in ELEMENTS
            if element['category'] == 'Actinide'
        ]

        for index, column in enumerate(actinide_columns[1:], start=1):

            with column:

                element = next(
                    (
                        item for item in actinides
                        if item['column'] == index + 2
                    ),
                    None,
                )

                if element:
                    render_element_button(element, 'actinide')
                else:
                    st.write('')


# ============================================================
# SEARCH RESULTS
# ============================================================

else:

    st.markdown('#### Matching elements')

    if not filtered:

        st.info('No matching elements were found.')

    else:

        result_columns = st.columns(4, gap='medium')

        for index, element in enumerate(filtered):

            with result_columns[index % 4]:

                color = element_color(element)

                st.markdown(
                    f"""
                    <div class="pt-result">
                        <div class="pt-result-number">
                            ATOMIC NUMBER {element['number']}
                        </div>
                        <div class="pt-result-symbol"
                             style="color:{color};">
                            {html.escape(element['symbol'])}
                        </div>
                        <div class="pt-result-name">
                            {html.escape(element['name'])}
                        </div>
                        <div style="color:#94a3b8;font-size:10px;">
                            {html.escape(element['category'])}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button(
                    'Select element',
                    key=f'pt_result_{element["number"]}',
                    width='stretch',
                ):
                    st.session_state.pt_selected = element['number']
                    st.rerun()


# ============================================================
# SELECTED ELEMENT INFORMATION
# ============================================================

st.divider()

selected_element = find_element(
    st.session_state.pt_selected
)

if selected_element:

    color = element_color(selected_element)

    st.markdown('### Selected element')

    detail_left, detail_right = st.columns(
        [0.85, 2.15],
        gap='large',
    )

    # Element identity card.

    with detail_left:

        st.markdown(
            f"""
            <div class="pt-detail-card">
                <div class="pt-detail-number">
                    ATOMIC NUMBER {selected_element['number']}
                </div>

                <div class="pt-detail-symbol"
                     style="color:{color};">
                    {html.escape(selected_element['symbol'])}
                </div>

                <div class="pt-detail-name">
                    {html.escape(selected_element['name'])}
                </div>

                <div class="pt-detail-mass">
                    Atomic mass: {html.escape(str(selected_element['mass']))} u
                </div>

                <span class="pt-detail-category"
                      style="background:{color};">
                    {html.escape(selected_element['category'])}
                </span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # General properties.

    with detail_right:

        st.markdown('#### General properties')

        property_columns = st.columns(4, gap='small')

        properties = [
            ('Atomic number', selected_element['number']),
            ('Atomic mass', f"{selected_element['mass']} u"),
            ('Group', selected_element['group'] or 'f-block'),
            ('Period', selected_element['period']),
        ]

        for column, (label, value) in zip(
            property_columns,
            properties,
        ):

            with column:
                render_info_box(label, value)

        st.write('')

        state_col, category_col = st.columns(2, gap='small')

        with state_col:
            render_info_box(
                'Physical state',
                selected_element['state'],
            )

        with category_col:
            render_info_box(
                'Element family',
                selected_element['category'],
            )

    st.write('')

    st.markdown('#### Periodic table classification')

    classification = selected_element['category']

    st.markdown(
        f"""
        <div style="
            background:#142238;
            border-left:5px solid {color};
            padding:14px 16px;
            border-radius:3px;
            color:#e2e8f0;
        ">
            <div style="font-size:15px;font-weight:800;">
                {html.escape(classification)}
            </div>
            <div style="font-size:12px;color:#94a3b8;margin-top:5px;">
                Located in period {selected_element['period']},
                {('group ' + str(selected_element['group']))
                 if selected_element['group'] else 'the f-block'}.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption(
        'Atomic mass is expressed in unified atomic mass units (u). '
        'For radioactive elements, the displayed value may represent '
        'a commonly cited isotope mass number.'
    )


# ============================================================
# QUICK ELEMENT LOOKUP
# ============================================================

with st.expander('Quick element lookup'):

    lookup_query = st.text_input(
        'Find an element',
        placeholder='Example: Fe, Iron, or 26',
        key='pt_quick_lookup',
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
                'Show this element',
                key='pt_quick_show',
                width='stretch',
            ):
                st.session_state.pt_selected = result['number']
                st.rerun()

        else:
            st.warning('No matching element was found.')


# ============================================================
# FOOTER
# ============================================================

st.write('')

st.caption(
    "THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS"
)
