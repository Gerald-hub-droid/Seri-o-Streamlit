
"""Full-scale interactive Periodic Table of Elements."""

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

CATEGORIES = list(CATEGORY_COLORS.keys())

ELEMENT_PROPERTIES = [
    ('electron_configuration', 'Electron configuration'),
    ('oxidation_states', 'Oxidation states'),
    ('density', 'Density'),
    ('melting_point', 'Melting point'),
    ('boiling_point', 'Boiling point'),
    ('uses', 'Common applications'),
]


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
# CUSTOM CSS
# ============================================================

BASE_CSS = """
<style>

/* ============================================================
   EXPANDED PAGE WIDTH
   ============================================================ */

.block-container {
    max-width: 1600px !important;
    padding-left: 24px !important;
    padding-right: 24px !important;
}


/* ============================================================
   PERIODIC TABLE INTRODUCTION
   ============================================================ */

.pt-intro {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
    margin: 8px 0 20px;
}

.pt-intro-title {
    color: #f1f5f9;
    font-size: 1.05rem;
    font-weight: 750;
}

.pt-intro-subtitle {
    color: #94a3b8;
    font-size: .85rem;
    margin-top: 4px;
}

.pt-count {
    background: #142544;
    border: 1px solid #29436b;
    color: #bfdbfe;
    padding: 8px 14px;
    border-radius: 9px;
    font-size: .8rem;
    font-weight: 700;
}


/* ============================================================
   PERIODIC TABLE SCROLL AREA
   ============================================================ */

.st-key-pt_table_scroll {
    width: 100% !important;
    overflow-x: auto !important;
    overflow-y: visible !important;
    padding: 12px 8px 18px !important;
    background: #0b1425;
    border: 1px solid #263b5b;
    border-radius: 14px;
}

.st-key-pt_table_scroll [data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-wrap: nowrap !important;
    gap: 5px !important;
    width: max-content !important;
    min-width: 100% !important;
}

.st-key-pt_table_scroll [data-testid="column"] {
    flex: 0 0 76px !important;
    width: 76px !important;
    min-width: 76px !important;
}


/* ============================================================
   ELEMENT TILES
   ============================================================ */

.st-key-pt_table_scroll [data-testid="stButton"] {
    margin: 0 !important;
}

.st-key-pt_table_scroll [data-testid="stButton"] button {
    width: 100% !important;
    height: 112px !important;
    min-height: 112px !important;
    padding: 8px 3px !important;
    border-radius: 9px !important;
    border: 1px solid #34465f !important;
    background: #17243a !important;
    color: #f8fafc !important;
    transition: transform .15s ease, border-color .15s ease,
                background .15s ease !important;
    box-shadow: none !important;
}

.st-key-pt_table_scroll [data-testid="stButton"] button:hover {
    transform: translateY(-3px);
    border-color: #ffffff !important;
    background: #263a59 !important;
}

.st-key-pt_table_scroll [data-testid="stButton"] button p {
    font-size: 10px !important;
    line-height: 1.5 !important;
    white-space: pre-line !important;
    text-align: center !important;
    font-weight: 600 !important;
}


/* ============================================================
   PERIODIC TABLE ROW LABELS
   ============================================================ */

.pt-row-label {
    color: #64748b;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.3px;
    text-transform: uppercase;
    padding: 5px 0;
    margin-top: 8px;
}

.pt-spacer {
    height: 12px;
}


/* ============================================================
   LEGEND
   ============================================================ */

.pt-legend-wrap {
    display: flex;
    flex-wrap: wrap;
    gap: 9px 17px;
    padding: 15px;
    background: #101c30;
    border: 1px solid #263b5b;
    border-radius: 12px;
}

.pt-legend {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    color: #cbd5e1;
    font-size: 11px;
    font-weight: 600;
}

.pt-dot {
    height: 11px;
    width: 11px;
    border-radius: 3px;
    display: inline-block;
}


/* ============================================================
   ELEMENT DETAILS
   ============================================================ */

.pt-detail-card {
    background: linear-gradient(145deg, #14233c, #0d1729);
    border: 1px solid #2b4265;
    border-radius: 15px;
    padding: 28px 18px;
    text-align: center;
    min-height: 270px;
}

.pt-detail-number {
    color: #94a3b8;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
}

.pt-detail-symbol {
    font-size: 88px;
    font-weight: 900;
    line-height: 1.25;
    margin-top: 8px;
}

.pt-detail-name {
    color: #f8fafc;
    font-size: 26px;
    font-weight: 850;
}

.pt-detail-mass {
    color: #94a3b8;
    font-size: 13px;
    margin-top: 8px;
}

.pt-detail-category {
    display: inline-block;
    padding: 7px 13px;
    border-radius: 20px;
    color: #fff;
    font-size: 11px;
    font-weight: 800;
    margin-top: 14px;
}

.pt-stat {
    background: #111e33;
    border: 1px solid #293e5d;
    border-radius: 10px;
    padding: 13px;
    min-height: 83px;
}

.pt-stat-label {
    color: #94a3b8;
    font-size: 10px;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
}

.pt-stat-value {
    color: #f8fafc;
    font-size: 17px;
    font-weight: 800;
    margin-top: 7px;
    overflow-wrap: anywhere;
}

.pt-property {
    background: #111e33;
    border: 1px solid #293e5d;
    border-radius: 9px;
    padding: 13px;
    margin-bottom: 9px;
}

.pt-property-label {
    color: #94a3b8;
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 5px;
}

.pt-property-value {
    color: #e2e8f0;
    font-size: 13px;
    line-height: 1.6;
    overflow-wrap: anywhere;
}


/* ============================================================
   SEARCH RESULTS
   ============================================================ */

.st-key-pt_search_results [data-testid="stHorizontalBlock"] {
    align-items: stretch;
}

.st-key-pt_search_results [data-testid="stButton"] button {
    min-height: 155px !important;
    border-radius: 12px !important;
    white-space: pre-line !important;
    line-height: 1.7 !important;
}


/* ============================================================
   MOBILE
   ============================================================ */

@media (max-width: 768px) {

    .block-container {
        padding-left: 12px !important;
        padding-right: 12px !important;
    }

    .st-key-pt_table_scroll [data-testid="column"] {
        flex: 0 0 68px !important;
        width: 68px !important;
        min-width: 68px !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button {
        height: 100px !important;
        min-height: 100px !important;
    }

    .pt-detail-symbol {
        font-size: 68px;
    }
}

</style>
"""

st.markdown(BASE_CSS, unsafe_allow_html=True)


# ============================================================
# DYNAMIC TILE COLORS
# ============================================================

tile_css = ['<style>']

for element in ELEMENTS:

    number = element['number']
    color = CATEGORY_COLORS.get(
        element.get('category', 'Unknown'),
        CATEGORY_COLORS['Unknown'],
    )

    selected = number == st.session_state.pt_selected

    border = '#ffffff' if selected else color
    background = color + '25' if not selected else color + '45'

    tile_css.append(
        f"""
        .st-key-pt_tile_{number} [data-testid="stButton"] button {{
            border: 2px solid {border} !important;
            background: {background} !important;
        }}

        .st-key-pt_tile_{number} [data-testid="stButton"] button p {{
            color: {color} !important;
        }}

        .st-key-pt_tile_{number} [data-testid="stButton"] button:hover {{
            border-color: #ffffff !important;
            background: {color}55 !important;
        }}
        """
    )

tile_css.append('</style>')

st.markdown('\n'.join(tile_css), unsafe_allow_html=True)


# ============================================================
# PAGE INTRODUCTION
# ============================================================

st.markdown(
    """
    <div class="pt-intro">
        <div>
            <div class="pt-intro-title">
                THE PERIODIC TABLE
            </div>
            <div class="pt-intro-subtitle">
                Select any element to explore its chemical properties.
            </div>
        </div>
        <div class="pt-count">
            118 ELEMENTS · 18 GROUPS · 7 PERIODS
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SEARCH AND FILTER
# ============================================================

search_col, category_col, clear_col = st.columns(
    [3.5, 2, 0.8],
    vertical_alignment='bottom',
)

with search_col:

    search_query = st.text_input(
        'Find an element',
        placeholder='Name, symbol, or atomic number...',
        key='pt_search',
    )

with category_col:

    selected_category = st.selectbox(
        'Classification',
        ['All classifications'] + CATEGORIES,
        key='pt_category',
    )

with clear_col:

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

st.caption(
    f"Displaying {len(filtered)} of {len(ELEMENTS)} elements."
)


# ============================================================
# CLASSIFICATION LEGEND
# ============================================================

with st.expander('Element classification legend', expanded=True):

    legend_html = '<div class="pt-legend-wrap">'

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
# PERIODIC TABLE
# ============================================================

st.markdown('### Interactive periodic table')

if not search_query and selected_category == 'All classifications':

    # All elements are displayed in their original row/column positions.

    with st.container(key='pt_table_scroll'):

        for row_number in range(1, 11):

            row_elements = [
                element for element in ELEMENTS
                if element.get('row') == row_number
            ]

            if not row_elements:
                continue

            if row_number == 8:
                st.markdown(
                    '<div class="pt-row-label">Lanthanide series</div>',
                    unsafe_allow_html=True,
                )

            elif row_number == 9:
                st.markdown(
                    '<div class="pt-row-label">Actinide series</div>',
                    unsafe_allow_html=True,
                )

            columns = st.columns(18, gap='small')

            for element in row_elements:

                column_index = element['column'] - 1

                if not 0 <= column_index < 18:
                    continue

                with columns[column_index]:

                    number = element['number']

                    with st.container(key=f'pt_tile_{number}'):

                        label = (
                            f"{number}  \n"
                            f"**{element['symbol']}**  \n"
                            f"{element['name']}"
                        )

                        if st.button(
                            label,
                            key=f'pt_select_{number}',
                            width='stretch',
                            help=f"Select {element['name']}",
                        ):
                            st.session_state.pt_selected = number
                            st.rerun()

            st.write('')

else:

    # Search and category results use larger, easier-to-read tiles.

    with st.container(key='pt_search_results'):

        if filtered:

            result_columns = st.columns(4, gap='medium')

            for index, element in enumerate(filtered):

                number = element['number']

                with result_columns[index % 4]:

                    color = CATEGORY_COLORS.get(
                        element.get('category', 'Unknown'),
                        CATEGORY_COLORS['Unknown'],
                    )

                    with st.container(key=f'pt_tile_{number}'):

                        st.markdown(
                            f"""
                            <div style="
                                background:{color}18;
                                border:1px solid {color};
                                border-radius:12px;
                                padding:14px;
                                margin-bottom:8px;
                                text-align:center;
                            ">
                                <div style="color:#94a3b8;font-size:11px;">
                                    ATOMIC NUMBER {number}
                                </div>
                                <div style="
                                    color:{color};
                                    font-size:36px;
                                    font-weight:900;
                                ">
                                    {html.escape(element['symbol'])}
                                </div>
                                <div style="
                                    color:#f8fafc;
                                    font-size:14px;
                                    font-weight:750;
                                ">
                                    {html.escape(element['name'])}
                                </div>
                                <div style="
                                    color:#94a3b8;
                                    font-size:10px;
                                    margin-top:5px;
                                ">
                                    {html.escape(element['category'])}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )

                        if st.button(
                            'View element',
                            key=f'pt_search_select_{number}',
                            width='stretch',
                        ):
                            st.session_state.pt_selected = number
                            st.rerun()

        else:
            st.info('No elements match your search or selected classification.')


# ============================================================
# SELECTED ELEMENT INFORMATION
# ============================================================

st.divider()

selected_element = find_element(
    st.session_state.pt_selected
)

if selected_element:

    color = CATEGORY_COLORS.get(
        selected_element.get('category', 'Unknown'),
        CATEGORY_COLORS['Unknown'],
    )

    st.markdown('### Selected element')

    detail_left, detail_right = st.columns(
        [0.85, 2.15],
        gap='large',
    )

    # --------------------------------------------------------
    # ELEMENT IDENTITY CARD
    # --------------------------------------------------------

    with detail_left:

        st.markdown(
            f"""
            <div class="pt-detail-card">
                <div class="pt-detail-number">
                    ATOMIC NUMBER {selected_element['number']}
                </div>

                <div class="pt-detail-symbol" style="color:{color};">
                    {html.escape(str(selected_element['symbol']))}
                </div>

                <div class="pt-detail-name">
                    {html.escape(str(selected_element['name']))}
                </div>

                <div class="pt-detail-mass">
                    Atomic mass: {html.escape(str(selected_element['mass']))} u
                </div>

                <div>
                    <span class="pt-detail-category"
                    style="background:{color};">
                        {html.escape(str(selected_element['category']))}
                    </span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # --------------------------------------------------------
    # GENERAL PROPERTIES
    # --------------------------------------------------------

    with detail_right:

        st.markdown('#### General properties')

        stat_columns = st.columns(4, gap='small')

        stats = [
            ('Atomic number', selected_element['number']),
            ('Atomic mass', f"{selected_element['mass']} u"),
            (
                'Group',
                selected_element.get('group') or 'f-block',
            ),
            ('Period', selected_element['period']),
        ]

        for column, (label, value) in zip(stat_columns, stats):

            with column:

                st.markdown(
                    f"""
                    <div class="pt-stat">
                        <div class="pt-stat-label">
                            {html.escape(str(label))}
                        </div>
                        <div class="pt-stat-value">
                            {html.escape(str(value))}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        st.write('')

        state_col, category_col = st.columns(2)

        with state_col:

            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Physical state</div>
                    <div class="pt-stat-value">
                        {html.escape(str(selected_element.get('state', 'Not available')))}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with category_col:

            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Classification</div>
                    <div class="pt-stat-value" style="font-size:14px;">
                        {html.escape(str(selected_element.get('category', 'Unknown')))}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # ADDITIONAL CHEMICAL PROPERTIES
    # --------------------------------------------------------

    available_properties = [
        (label, selected_element.get(key))
        for key, label in ELEMENT_PROPERTIES
        if selected_element.get(key) not in (None, '', [], 'N/A')
    ]

    if available_properties:

        st.write('')
        st.markdown('#### Additional chemical properties')

        property_columns = st.columns(2, gap='medium')

        for index, (label, value) in enumerate(available_properties):

            with property_columns[index % 2]:

                if isinstance(value, (list, tuple)):
                    value = ', '.join(map(str, value))

                st.markdown(
                    f"""
                    <div class="pt-property">
                        <div class="pt-property-label">
                            {html.escape(str(label))}
                        </div>
                        <div class="pt-property-value">
                            {html.escape(str(value))}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.caption(
        'Atomic mass is expressed in unified atomic mass units (u). '
        'Some radioactive elements are represented by a mass number '
        'for a commonly cited isotope. Properties may be unavailable '
        'for certain elements.'
    )


# ============================================================
# QUICK ELEMENT LOOKUP
# ============================================================

with st.expander('Quick element lookup'):

    lookup_query = st.text_input(
        'Enter an element name, symbol, or atomic number',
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
                'View this element',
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
    "THE ENGINEER'S HUB  ·  CHEMICAL ELEMENT REFERENCE"
)
