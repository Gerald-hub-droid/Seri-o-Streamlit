"""Interactive Periodic Table of Elements."""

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

tile_css = []

for element in ELEMENTS:
    number = element['number']
    color = CATEGORY_COLORS.get(
        element.get('category', 'Unknown'),
        CATEGORY_COLORS['Unknown'],
    )

    tile_css.append(f"""
        .st-key-pt_tile_{number} [data-testid="stButton"] button {{
            background: {color}18 !important;
            border: 1px solid {color} !important;
        }}

        .st-key-pt_tile_{number} [data-testid="stButton"] button:hover {{
            background: {color}35 !important;
            border: 2px solid {color} !important;
        }}
    """)

st.html(
    """
    <style>

    /* =====================================================
       GENERAL PAGE
    ===================================================== */

    .block-container {
        max-width: 1800px !important;
        padding-left: 24px !important;
        padding-right: 24px !important;
    }

    .pt-heading {
        color: #e8edf5;
        font-size: 1.25rem;
        font-weight: 800;
        letter-spacing: 1.2px;
    }

    .pt-subheading {
        color: #94a3b8;
        font-size: 0.9rem;
        margin-top: 8px;
        line-height: 1.7;
    }


    /* =====================================================
       PERIODIC TABLE FRAME
    ===================================================== */

    .st-key-pt_table_scroll {
        display: block !important;
        width: 100% !important;
        max-width: 100% !important;
        overflow-x: auto !important;
        overflow-y: hidden !important;
        box-sizing: border-box !important;
        padding: 28px !important;
        background: #101a2b !important;
        border: 1px solid #35445b !important;
        border-radius: 14px !important;
    }

    /*
       IMPORTANT:
       Keep each row wider than the screen if necessary.
       Do not allow Streamlit to compress the 18 columns.
    */

    .st-key-pt_table_scroll [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        width: max-content !important;
        min-width: 1700px !important;
        gap: 10px !important;
        align-items: stretch !important;
    }

    /*
       Each element column is fixed at 78px.
       flex-shrink: 0 prevents the columns from becoming narrow.
    */

    .st-key-pt_table_scroll [data-testid="column"] {
        flex: 0 0 78px !important;
        width: 78px !important;
        min-width: 78px !important;
        max-width: 78px !important;
        flex-shrink: 0 !important;
        box-sizing: border-box !important;
    }

    /* Period-number column */

    .st-key-pt_table_scroll
    [data-testid="stHorizontalBlock"]
    > [data-testid="column"]:first-child {
        flex: 0 0 32px !important;
        width: 32px !important;
        min-width: 32px !important;
        max-width: 32px !important;
    }


    /* =====================================================
       GROUP AND PERIOD NUMBERS
    ===================================================== */

    .pt-group-number {
        color: #aab7ca;
        text-align: center;
        font-size: 13px;
        font-weight: 800;
        padding: 12px 0 18px;
    }

    .pt-period-number {
        color: #aab7ca;
        text-align: center;
        font-size: 13px;
        font-weight: 800;
        padding-top: 12px;
    }


    /* =====================================================
       ELEMENT TILES
    ===================================================== */

    .st-key-pt_table_scroll [data-testid="stButton"] {
        width: 100% !important;
        margin: 0 !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button {
        width: 100% !important;
        height: 125px !important;
        min-height: 125px !important;
        padding: 10px 5px !important;
        box-sizing: border-box !important;
        border-radius: 10px !important;
        background: #1a273a !important;
        border: 1px solid #475569 !important;
        box-shadow: none !important;
        transition: .15s ease !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px #00000035 !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button p {
        color: #f1f5f9 !important;
        font-size: 11px !important;
        font-weight: 600 !important;
        line-height: 1.7 !important;
        text-align: center !important;
        white-space: pre-line !important;
        overflow-wrap: anywhere !important;
        word-break: normal !important;
        margin: 0 !important;
    }

    /* Selected element */

    .st-key-pt_table_scroll .st-key-pt_tile_selected button {
        border: 3px solid #ffffff !important;
        box-shadow:
            0 0 0 2px #94a3b8,
            0 0 15px #ffffff30 !important;
    }


    /* =====================================================
       EMPTY PLACEHOLDER CELLS
    ===================================================== */

    .pt-placeholder {
        width: 78px;
        height: 125px;
        box-sizing: border-box;
        border: 1px dashed #64748b;
        border-radius: 10px;
        background: #172438;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #cbd5e1;
        font-size: 11px;
        line-height: 1.7;
        padding: 8px;
    }

    .pt-placeholder strong {
        color: #ffffff;
        font-size: 18px;
    }


    /* =====================================================
       LANTHANIDE AND ACTINIDE HEADINGS
    ===================================================== */

    .pt-series-heading {
        color: #cbd5e1;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin: 32px 0 16px;
    }


    /* =====================================================
       EMBEDDED LEGEND
    ===================================================== */

    .pt-legend-divider {
        height: 1px;
        background: #35445b;
        margin: 28px 0 20px;
    }

    .pt-legend-title {
        color: #e2e8f0;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 16px;
    }

    .pt-legend-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 14px 24px;
        align-items: center;
        padding-bottom: 8px;
    }

    .pt-legend-item {
        display: inline-flex;
        align-items: center;
        gap: 9px;
        color: #cbd5e1;
        font-size: 12px;
        white-space: nowrap;
    }

    .pt-legend-swatch {
        width: 15px;
        height: 15px;
        border-radius: 4px;
        display: inline-block;
        flex-shrink: 0;
    }


    /* =====================================================
       SELECTED ELEMENT CARD
    ===================================================== */

    .pt-detail-card {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 12px;
        padding: 28px 18px;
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
        margin-top: 9px;
    }

    .pt-detail-category {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 5px;
        color: white;
        font-size: 10px;
        font-weight: 800;
        margin-top: 13px;
    }


    /* =====================================================
       PROPERTY INFORMATION BOXES
    ===================================================== */

    .pt-info-box {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 10px;
        padding: 16px;
        min-height: 85px;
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
        margin-top: 9px;
        overflow-wrap: anywhere;
    }


    /* =====================================================
       SEARCH RESULT CARDS
    ===================================================== */

    .pt-result {
        background: #172438;
        border: 1px solid #40516a;
        border-radius: 10px;
        padding: 17px;
        text-align: center;
        margin-bottom: 12px;
    }

    .pt-result-symbol {
        font-size: 34px;
        font-weight: 900;
        margin: 5px 0;
    }

    .pt-result-number {
        color: #94a3b8;
        font-size: 10px;
    }

    .pt-result-name {
        color: #f1f5f9;
        font-size: 13px;
        font-weight: 700;
        margin-bottom: 5px;
    }


    /* =====================================================
       RESPONSIVE PAGE SPACING
    ===================================================== */

    @media (max-width: 768px) {
        .block-container {
            padding-left: 10px !important;
            padding-right: 10px !important;
        }

        .st-key-pt_table_scroll {
            padding: 16px !important;
        }
    }

    </style>
    """ + ''.join(tile_css)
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
    return (
        f"{element['number']}\n"
        f"**{element['symbol']}**\n"
        f"{element['name']}\n"
        f"{element['mass']}"
    )


def render_element_button(element, key_prefix='main'):
    number = element['number']

    container_key = (
        'pt_tile_selected'
        if number == st.session_state.pt_selected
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
    st.html(
        f"""
        <div class="pt-placeholder">
            <strong>{html.escape(str(title))}</strong>
            {html.escape(str(subtitle))}
        </div>
        """
    )


def render_info_box(label, value):
    st.html(
        f"""
        <div class="pt-info-box">
            <div class="pt-info-label">
                {html.escape(str(label))}
            </div>
            <div class="pt-info-value">
                {html.escape(str(value))}
            </div>
        </div>
        """
    )


def render_legend():
    legend_items = []

    for category, color in CATEGORY_COLORS.items():
        if category == 'Unknown':
            continue

        legend_items.append(
            f"""
            <div class="pt-legend-item">
                <span class="pt-legend-swatch"
                      style="background:{color};"></span>
                <span>{html.escape(category)}</span>
            </div>
            """
        )

    st.html(
        """
        <div class="pt-legend-divider"></div>
        <div class="pt-legend-title">Element classifications</div>
        <div class="pt-legend-grid">
        """ + ''.join(legend_items) + """
        </div>
        """
    )


# ============================================================
# PAGE HEADING
# ============================================================

st.html(
    """
    <div class="pt-heading">
        THE PERIODIC TABLE OF ELEMENTS
    </div>
    <div class="pt-subheading">
        A structured reference of the 118 known chemical elements.
        Select an element to inspect its properties.
    </div>
    """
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
# FILTER ELEMENTS
# ============================================================

filtered = search_elements(search_query)

if selected_category != 'All classifications':
    filtered = [
        element for element in filtered
        if element.get('category') == selected_category
    ]

st.caption(f"Showing {len(filtered)} of {len(ELEMENTS)} elements.")


# ============================================================
# PERIODIC TABLE
# ============================================================

st.markdown('### Periodic table')

if not search_query and selected_category == 'All classifications':

    with st.container(key='pt_table_scroll'):

        # GROUP HEADINGS

        heading_columns = st.columns(
            [0.36] + [1] * 18,
            gap='small',
        )

        for group in range(1, 19):
            with heading_columns[group]:
                st.html(
                    f'<div class="pt-group-number">{group}</div>'
                )

        # MAIN TABLE: PERIODS 1–7

        for period in range(1, 8):

            row_columns = st.columns(
                [0.36] + [1] * 18,
                gap='small',
            )

            with row_columns[0]:
                st.html(
                    f'<div class="pt-period-number">{period}</div>'
                )

            period_elements = [
                element for element in ELEMENTS
                if element['period'] == period
                and element['row'] == period
            ]

            elements_by_group = {
                element['column']: element
                for element in period_elements
            }

            for group in range(1, 19):
                with row_columns[group]:

                    element = elements_by_group.get(group)

                    if element:
                        render_element_button(element)

                    elif period == 6 and group == 3:
                        render_placeholder('57–71', 'Lanthanides')

                    elif period == 7 and group == 3:
                        render_placeholder('89–103', 'Actinides')

        # LANTHANIDES

        st.html(
            '<div class="pt-series-heading">'
            'Lanthanide series · 57–71'
            '</div>'
        )

        lanthanide_columns = st.columns(
            [0.36] + [1] * 18,
            gap='small',
        )

        with lanthanide_columns[0]:
            st.html(
                '<div class="pt-period-number">6</div>'
            )

        lanthanides = {
            element['column']: element
            for element in ELEMENTS
            if element['category'] == 'Lanthanide'
        }

        for group in range(1, 19):
            with lanthanide_columns[group]:
                element = lanthanides.get(group)

                if element:
                    render_element_button(element, 'lanthanide')

        # ACTINIDES

        st.html(
            '<div class="pt-series-heading">'
            'Actinide series · 89–103'
            '</div>'
        )

        actinide_columns = st.columns(
            [0.36] + [1] * 18,
            gap='small',
        )

        with actinide_columns[0]:
            st.html(
                '<div class="pt-period-number">7</div>'
            )

        actinides = {
            element['column']: element
            for element in ELEMENTS
            if element['category'] == 'Actinide'
        }

        for group in range(1, 19):
            with actinide_columns[group]:
                element = actinides.get(group)

                if element:
                    render_element_button(element, 'actinide')

        # LEGEND EMBEDDED INSIDE THE TABLE FRAME

        render_legend()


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

                st.html(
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
                    """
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

selected_element = find_element(st.session_state.pt_selected)

if selected_element:

    color = element_color(selected_element)

    st.markdown('### Selected element')

    detail_left, detail_right = st.columns(
        [0.85, 2.15],
        gap='large',
    )

    with detail_left:
        st.html(
            f"""
            <div class="pt-detail-card">
                <div class="pt-detail-number">
                    ATOMIC NUMBER {selected_element['number']}
                </div>

                <div class="pt-detail-symbol" style="color:{color};">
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
            """
        )

    with detail_right:

        st.markdown('#### General properties')

        property_columns = st.columns(4, gap='small')

        properties = [
            ('Atomic number', selected_element['number']),
            ('Atomic mass', f"{selected_element['mass']} u"),
            ('Group', selected_element['group'] or 'f-block'),
            ('Period', selected_element['period']),
        ]

        for column, (label, value) in zip(property_columns, properties):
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

    location = (
        f"group {selected_element['group']}"
        if selected_element['group']
        else 'the f-block'
    )

    st.html(
        f"""
        <div style="
            background:#142238;
            border-left:5px solid {color};
            padding:16px 18px;
            border-radius:6px;
            color:#e2e8f0;
        ">
            <div style="font-size:15px;font-weight:800;">
                {html.escape(classification)}
            </div>
            <div style="font-size:12px;color:#94a3b8;margin-top:8px;">
                Located in period {selected_element['period']},
                {html.escape(location)}.
            </div>
        </div>
        """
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

st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
