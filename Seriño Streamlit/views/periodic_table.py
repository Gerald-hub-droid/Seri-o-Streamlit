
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
    'Alkali metal': '#f07865',
    'Alkaline earth metal': '#f2b65d',
    'Transition metal': '#e4cc68',
    'Post-transition metal': '#78b9e8',
    'Metalloid': '#62c7a5',
    'Nonmetal': '#57b8bd',
    'Halogen': '#a99aef',
    'Noble gas': '#c68be5',
    'Lanthanide': '#e58fb7',
    'Actinide': '#cf83a5',
    'Unknown': '#8492a6',
}

CATEGORY_BACKGROUNDS = {
    'Alkali metal': '#482b32',
    'Alkaline earth metal': '#493923',
    'Transition metal': '#454027',
    'Post-transition metal': '#263d52',
    'Metalloid': '#21463e',
    'Nonmetal': '#204448',
    'Halogen': '#373454',
    'Noble gas': '#442f50',
    'Lanthanide': '#492f40',
    'Actinide': '#432d3b',
    'Unknown': '#303b4b',
}

CATEGORIES = [
    category for category in CATEGORY_COLORS
    if category != 'Unknown'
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
# DYNAMIC TILE COLORS
# ============================================================

tile_rules = []

for element in ELEMENTS:
    number = element['number']
    category = element.get('category', 'Unknown')

    accent = CATEGORY_COLORS.get(
        category,
        CATEGORY_COLORS['Unknown'],
    )

    background = CATEGORY_BACKGROUNDS.get(
        category,
        CATEGORY_BACKGROUNDS['Unknown'],
    )

    tile_rules.append(
        f"""
        .st-key-pt_tile_{number} [data-testid="stButton"] button {{
            background: {background} !important;
            border: 1px solid {accent} !important;
        }}

        .st-key-pt_tile_{number} [data-testid="stButton"] button:hover {{
            background: {accent} !important;
            border: 2px solid #ffffff !important;
        }}

        .st-key-pt_tile_{number} [data-testid="stButton"] button:focus {{
            border: 2px solid #ffffff !important;
            box-shadow: 0 0 0 2px {accent} !important;
        }}
        """
    )

selected_number = st.session_state.pt_selected

selected_category = next(
    (
        item.get('category', 'Unknown')
        for item in ELEMENTS
        if item['number'] == selected_number
    ),
    'Unknown',
)

selected_accent = CATEGORY_COLORS.get(
    selected_category,
    CATEGORY_COLORS['Unknown'],
)


# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    /* PAGE WIDTH */

    .block-container {
        max-width: 1750px !important;
        padding-left: 30px !important;
        padding-right: 30px !important;
        padding-top: 2rem !important;
        padding-bottom: 3rem !important;
    }

    /* HEADINGS */

    .pt-heading {
        color: #f1f5f9;
        font-size: 1.35rem;
        font-weight: 850;
        letter-spacing: 1.1px;
        margin: 0 0 9px 0;
    }

    .pt-subheading {
        color: #a9b7ca;
        font-size: 0.92rem;
        line-height: 1.65;
        margin: 0 0 25px 0;
    }

    .pt-section-heading {
        color: #f1f5f9;
        font-size: 1.12rem;
        font-weight: 800;
        margin: 28px 0 14px 0;
    }

    .pt-section-note {
        color: #9eacc0;
        font-size: 0.84rem;
        margin: -5px 0 16px 0;
        line-height: 1.55;
    }

    /* SEARCH AND FILTER */

    div[data-testid="stTextInput"],
    div[data-testid="stSelectbox"] {
        margin-bottom: 8px;
    }

    /* PERIODIC TABLE FRAME */

    .st-key-pt_table_scroll {
        width: 100% !important;
        overflow-x: auto !important;
        overflow-y: hidden !important;
        padding: 22px 20px 24px 20px !important;
        margin: 8px 0 28px 0 !important;
        background: #111c2d;
        border: 1px solid #35465e;
        border-radius: 12px;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
    }

    .st-key-pt_table_scroll [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        gap: 8px !important;
        width: max-content !important;
        min-width: max-content !important;
        align-items: stretch !important;
    }

    .st-key-pt_table_scroll [data-testid="column"] {
        flex: 0 0 82px !important;
        width: 82px !important;
        min-width: 82px !important;
    }

    /* GROUP AND PERIOD NUMBERS */

    .pt-group-number {
        color: #c4cfde;
        text-align: center;
        font-size: 11px;
        font-weight: 850;
        padding: 4px 0 12px 0;
    }

    .pt-period-number {
        color: #c4cfde;
        font-size: 12px;
        font-weight: 850;
        text-align: center;
        padding-top: 7px;
    }

    /* ELEMENT TILES */

    .st-key-pt_table_scroll [data-testid="stButton"] {
        margin: 0 !important;
        width: 100% !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button {
        height: 112px !important;
        min-height: 112px !important;
        width: 100% !important;
        padding: 9px 5px !important;
        border-radius: 8px !important;
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.07) !important;
        transition: transform .15s ease, filter .15s ease !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button:hover {
        transform: translateY(-3px);
        filter: brightness(1.15);
        z-index: 3;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button p {
        white-space: pre-line !important;
        text-align: center !important;
        font-size: 10px !important;
        line-height: 1.55 !important;
        font-weight: 600 !important;
        color: #f8fafc !important;
        margin: 0 !important;
    }

    /* PLACEHOLDER CELLS */

    .pt-placeholder {
        height: 112px;
        box-sizing: border-box;
        border: 1px dashed #8291a7;
        border-radius: 8px;
        background: #1b2a3e;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #cbd5e1;
        font-size: 10px;
        line-height: 1.55;
        padding: 5px;
    }

    .pt-placeholder strong {
        color: #ffffff;
        font-size: 17px;
        margin-bottom: 3px;
    }

    /* F-BLOCK LABELS */

    .pt-series-heading {
        color: #dbe5f2;
        font-size: 0.82rem;
        font-weight: 850;
        letter-spacing: 1.1px;
        text-transform: uppercase;
        margin: 27px 0 13px 0;
    }

    /* COLOR LEGEND */

    .pt-legend-wrap {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 12px 20px;
        padding: 14px 16px;
        margin: 8px 0 22px 0;
        background: #142238;
        border: 1px solid #344963;
        border-radius: 9px;
    }

    .pt-legend {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        color: #d4deeb;
        font-size: 12px;
        line-height: 1.4;
    }

    .pt-dot {
        width: 12px;
        height: 12px;
        border-radius: 3px;
        display: inline-block;
        flex: 0 0 12px;
    }

    /* SELECTED ELEMENT */

    .pt-detail-card {
        background: #142238;
        border: 1px solid #344963;
        border-top: 4px solid SELECTED_ACCENT;
        border-radius: 10px;
        padding: 26px 18px;
        text-align: center;
        min-height: 270px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }

    .pt-detail-number {
        color: #aab7ca;
        font-size: 12px;
        font-weight: 850;
        letter-spacing: 1.3px;
        margin-bottom: 5px;
    }

    .pt-detail-symbol {
        font-size: 78px;
        font-weight: 900;
        line-height: 1.2;
        margin: 3px 0;
    }

    .pt-detail-name {
        color: #f8fafc;
        font-size: 23px;
        font-weight: 850;
        margin-top: 4px;
    }

    .pt-detail-mass {
        color: #aab7ca;
        font-size: 13px;
        margin-top: 8px;
    }

    .pt-detail-category {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 5px;
        color: #111827;
        font-size: 10px;
        font-weight: 850;
        margin-top: 15px;
    }

    /* ELEMENT PROPERTY BOXES */

    .pt-info-box {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 9px;
        padding: 17px 14px;
        min-height: 88px;
        height: 100%;
    }

    .pt-info-label {
        color: #9eacc0;
        font-size: 10px;
        font-weight: 850;
        letter-spacing: .8px;
        text-transform: uppercase;
    }

    .pt-info-value {
        color: #f1f5f9;
        font-size: 17px;
        font-weight: 800;
        margin-top: 10px;
        overflow-wrap: anywhere;
    }

    .pt-classification-box {
        background: #142238;
        border: 1px solid #344963;
        border-left: 5px solid SELECTED_ACCENT;
        padding: 17px 19px;
        border-radius: 8px;
        color: #e2e8f0;
        margin-top: 12px;
    }

    /* SEARCH RESULTS */

    .pt-result {
        background: #172438;
        border: 1px solid #40516a;
        border-top: 4px solid var(--pt-accent);
        border-radius: 9px;
        padding: 17px 12px;
        text-align: center;
        margin: 4px 0 10px 0;
        min-height: 150px;
    }

    .pt-result-symbol {
        font-size: 36px;
        font-weight: 900;
        line-height: 1.25;
        margin: 5px 0;
    }

    .pt-result-number {
        color: #aab7ca;
        font-size: 10px;
        font-weight: 750;
    }

    .pt-result-name {
        color: #f1f5f9;
        font-size: 13px;
        font-weight: 800;
        margin-bottom: 5px;
    }

    /* MOBILE */

    @media (max-width: 768px) {
        .block-container {
            padding-left: 12px !important;
            padding-right: 12px !important;
        }

        .st-key-pt_table_scroll {
            padding: 16px 12px 18px 12px !important;
        }

        .st-key-pt_table_scroll [data-testid="column"] {
            flex: 0 0 74px !important;
            width: 74px !important;
            min-width: 74px !important;
        }

        .st-key-pt_table_scroll [data-testid="stButton"] button,
        .pt-placeholder {
            height: 102px !important;
            min-height: 102px !important;
        }

        .pt-detail-symbol {
            font-size: 64px;
        }
    }

    </style>
    """.replace('SELECTED_ACCENT', selected_accent),
    unsafe_allow_html=True,
)

# Apply a separate background and border color to every element tile.
st.markdown(
    '<style>' + ''.join(tile_rules) + f'''
    .st-key-pt_tile_{selected_number} [data-testid="stButton"] button {{
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 0 2px {selected_accent},
                    0 0 16px rgba(255,255,255,0.18) !important;
    }}
    </style>''',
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


def element_background(element):
    return CATEGORY_BACKGROUNDS.get(
        element.get('category', 'Unknown'),
        CATEGORY_BACKGROUNDS['Unknown'],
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

    with st.container(key=f'pt_tile_{number}'):
        if st.button(
            element_label(element),
            key=f'pt_{key_prefix}_{number}',
            width='stretch',
            help=f"{element['name']} — Atomic number {number}",
        ):
            st.session_state.pt_selected = number
            st.rerun()


def render_placeholder(title, subtitle):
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
    st.markdown(
        f"""
        <div class="pt-info-box">
            <div class="pt-info-label">{html.escape(str(label))}</div>
            <div class="pt-info-value">{html.escape(str(value))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_series(series_name, category, period_number, key_prefix):
    st.markdown(
        f'<div class="pt-series-heading">{html.escape(series_name)}</div>',
        unsafe_allow_html=True,
    )

    columns = st.columns(19, gap='small')

    with columns[0]:
        st.markdown(
            f'<div class="pt-period-number">{period_number}</div>',
            unsafe_allow_html=True,
        )

    series_elements = [
        element for element in ELEMENTS
        if element.get('category') == category
    ]

    by_column = {
        element['column']: element
        for element in series_elements
    }

    for visual_column, column in enumerate(columns[1:], start=3):
        with column:
            element = by_column.get(visual_column)

            if element:
                render_element_button(element, key_prefix)
            else:
                st.write('')


# ============================================================
# PAGE HEADING
# ============================================================

st.markdown(
    """
    <div class="pt-heading">THE PERIODIC TABLE OF ELEMENTS</div>
    <div class="pt-subheading">
        A structured reference of the 118 known chemical elements.
        Select any element to inspect its properties and classification.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# SEARCH AND CLASSIFICATION FILTER
# ============================================================

search_col, category_col, reset_col = st.columns(
    [3, 2, 0.8],
    vertical_alignment='bottom',
    gap='medium',
)

with search_col:
    search_query = st.text_input(
        'Search element',
        placeholder='Element name, symbol, or atomic number...',
        key='pt_search',
    )

with category_col:
    selected_category_filter = st.selectbox(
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
    legend_html = '<div class="pt-legend-wrap">'

    for category, color in CATEGORY_COLORS.items():
        if category == 'Unknown':
            continue

        background = CATEGORY_BACKGROUNDS[category]

        legend_html += (
            '<span class="pt-legend">'
            f'<span class="pt-dot" style="background:{color};'
            f'box-shadow:0 0 0 3px {background};"></span>'
            f'{html.escape(category)}'
            '</span>'
        )

    legend_html += '</div>'

    st.markdown(legend_html, unsafe_allow_html=True)


# ============================================================
# FILTER ELEMENTS
# ============================================================

filtered = search_elements(search_query)

if selected_category_filter != 'All classifications':
    filtered = [
        element for element in filtered
        if element.get('category') == selected_category_filter
    ]

st.caption(f"Showing {len(filtered)} of {len(ELEMENTS)} elements.")


# ============================================================
# AUTHENTIC PERIODIC TABLE
# ============================================================

st.markdown(
    '<div class="pt-section-heading">Periodic table</div>'
    '<div class="pt-section-note">'
    'The standard 18-group arrangement. The lanthanides and actinides '
    'are displayed in separate rows below the main table.'
    '</div>',
    unsafe_allow_html=True,
)

if not search_query and selected_category_filter == 'All classifications':

    with st.container(key='pt_table_scroll'):

        # Group headings: first column aligns with period numbers.
        group_columns = st.columns(19, gap='small')

        for index, column in enumerate(group_columns):
            with column:
                if index == 0:
                    st.write('')
                else:
                    st.markdown(
                        f'<div class="pt-group-number">{index}</div>',
                        unsafe_allow_html=True,
                    )

        # Main table: periods 1 through 7.
        for period in range(1, 8):
            row_columns = st.columns(19, gap='small')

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
                with row_columns[group]:
                    element = elements_by_column.get(group)

                    if element:
                        render_element_button(element)

                    elif period == 6 and group == 3:
                        render_placeholder('57–71', 'Lanthanides')

                    elif period == 7 and group == 3:
                        render_placeholder('89–103', 'Actinides')

                    else:
                        st.write('')

        render_series(
            'Lanthanide series · 57–71',
            'Lanthanide',
            6,
            'lanthanide',
        )

        render_series(
            'Actinide series · 89–103',
            'Actinide',
            7,
            'actinide',
        )

else:
    st.markdown(
        '<div class="pt-section-heading">Matching elements</div>',
        unsafe_allow_html=True,
    )

    if not filtered:
        st.info('No matching elements were found.')

    else:
        result_columns = st.columns(4, gap='medium')

        for index, element in enumerate(filtered):
            with result_columns[index % 4]:
                color = element_color(element)
                background = element_background(element)

                st.markdown(
                    f"""
                    <div class="pt-result"
                         style="--pt-accent:{color};background:{background};">
                        <div class="pt-result-number">
                            ATOMIC NUMBER {element['number']}
                        </div>
                        <div class="pt-result-symbol" style="color:{color};">
                            {html.escape(element['symbol'])}
                        </div>
                        <div class="pt-result-name">
                            {html.escape(element['name'])}
                        </div>
                        <div style="color:#c1ccda;font-size:11px;">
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

st.markdown(
    '<div class="pt-section-heading">Selected element</div>',
    unsafe_allow_html=True,
)

selected_element = find_element(st.session_state.pt_selected)

if selected_element:
    color = element_color(selected_element)

    detail_left, detail_right = st.columns(
        [0.85, 2.15],
        gap='large',
        vertical_alignment='stretch',
    )

    with detail_left:
        st.markdown(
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
            """,
            unsafe_allow_html=True,
        )

    with detail_right:
        st.markdown('#### General properties')

        property_columns = st.columns(4, gap='medium')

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

        state_col, category_col = st.columns(2, gap='medium')

        with state_col:
            render_info_box('Physical state', selected_element['state'])

        with category_col:
            render_info_box('Element family', selected_element['category'])

    st.markdown(
        '<div class="pt-section-heading">Periodic table classification</div>',
        unsafe_allow_html=True,
    )

    classification = selected_element['category']

    st.markdown(
        f"""
        <div class="pt-classification-box">
            <div style="font-size:15px;font-weight:850;">
                {html.escape(classification)}
            </div>
            <div style="font-size:12px;color:#aab7ca;margin-top:7px;">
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

st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
