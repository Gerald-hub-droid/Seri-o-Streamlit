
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
# ELEMENT CLASSIFICATIONS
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
    category
    for category in CATEGORY_COLORS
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
# CSS
# ============================================================

tile_css = []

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

    tile_css.append(
        f"""
        .st-key-pt_tile_{number}
        [data-testid="stButton"] button {{
            background: {background} !important;
            border: 1px solid {accent} !important;
        }}

        .st-key-pt_tile_{number}
        [data-testid="stButton"] button:hover {{
            background: {accent} !important;
            border: 2px solid #ffffff !important;
            transform: translateY(-2px);
        }}
        """
    )

st.markdown(
    """
    <style>

    /* ========================================================
       PAGE WIDTH
    ======================================================== */

    .block-container {
        width: 100% !important;
        max-width: 100% !important;
        padding-left: clamp(10px, 1.5vw, 24px) !important;
        padding-right: clamp(10px, 1.5vw, 24px) !important;
        padding-top: 1.5rem !important;
    }

    /* ========================================================
       PAGE HEADING
    ======================================================== */

    .pt-heading {
        color: #e8edf5;
        font-size: 1.35rem;
        font-weight: 850;
        letter-spacing: 1.2px;
    }

    .pt-subheading {
        color: #aab7ca;
        font-size: 0.9rem;
        margin-top: 5px;
        line-height: 1.6;
    }

    .pt-section-heading {
        color: #e8edf5;
        font-size: 1.05rem;
        font-weight: 800;
        margin-top: 18px;
        margin-bottom: 5px;
    }

    .pt-section-note {
        color: #94a3b8;
        font-size: 0.82rem;
        line-height: 1.5;
        margin-bottom: 14px;
    }

    /* ========================================================
       TABLE FRAME
    ======================================================== */

    .st-key-pt_table_scroll {
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
        box-sizing: border-box !important;
        overflow: hidden !important;
        padding: clamp(8px, 1vw, 16px) !important;
        background: #101a2b !important;
        border: 1px solid #35445b !important;
        border-radius: 13px !important;
    }

    /*
       Every row uses the same 19-column structure.
       The first column is reserved for period numbers.
    */

    .st-key-pt_table_scroll
    [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        width: 100% !important;
        min-width: 0 !important;
        gap: clamp(2px, 0.25vw, 5px) !important;
        align-items: stretch !important;
        box-sizing: border-box !important;
    }

    .st-key-pt_table_scroll
    [data-testid="column"] {
        flex: 1 1 0 !important;
        width: 0 !important;
        min-width: 0 !important;
        max-width: none !important;
        padding: 0 !important;
        box-sizing: border-box !important;
    }

    /*
       Narrow period-number column.
       All other columns share the remaining width.
    */

    .st-key-pt_table_scroll
    [data-testid="stHorizontalBlock"]
    > [data-testid="column"]:first-child {
        flex: 0 0 22px !important;
        width: 22px !important;
        min-width: 22px !important;
        max-width: 22px !important;
    }

    /* ========================================================
       GROUP AND PERIOD LABELS
    ======================================================== */

    .pt-group-number {
        color: #aab7ca;
        text-align: center;
        font-size: clamp(8px, 0.75vw, 12px);
        font-weight: 800;
        padding: 7px 0 11px;
    }

    .pt-period-number {
        color: #aab7ca;
        text-align: center;
        font-size: clamp(8px, 0.75vw, 12px);
        font-weight: 800;
        padding-top: 9px;
    }

    /* ========================================================
       ELEMENT BUTTONS
    ======================================================== */

    .st-key-pt_table_scroll
    [data-testid="stButton"] {
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
    }

    .st-key-pt_table_scroll
    [data-testid="stButton"] button {
        width: 100% !important;
        min-width: 0 !important;
        height: clamp(62px, 5.2vw, 86px) !important;
        min-height: clamp(62px, 5.2vw, 86px) !important;
        padding: 3px 1px !important;
        border-radius: 7px !important;
        box-shadow: none !important;
        transition: background 0.15s ease,
                    border 0.15s ease,
                    transform 0.15s ease !important;
        overflow: hidden !important;
    }

    .st-key-pt_table_scroll
    [data-testid="stButton"] button p {
        color: #f8fafc !important;
        font-size: clamp(6px, 0.62vw, 9px) !important;
        font-weight: 650 !important;
        line-height: 1.25 !important;
        text-align: center !important;
        white-space: pre-line !important;
        overflow-wrap: anywhere !important;
        word-break: break-word !important;
        margin: 0 !important;
    }

    .st-key-pt_table_scroll
    [data-testid="stButton"] button:focus {
        outline: none !important;
        box-shadow: 0 0 0 2px #ffffff !important;
    }

    /* Selected element */

    .st-key-pt_table_scroll
    .st-key-pt_tile_selected
    [data-testid="stButton"] button {
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 0 2px #94a3b8,
                    0 0 14px #ffffff35 !important;
    }

    /* ========================================================
       PLACEHOLDER CELLS
    ======================================================== */

    .pt-placeholder {
        width: 100%;
        min-width: 0;
        height: clamp(62px, 5.2vw, 86px);
        box-sizing: border-box;
        border: 1px dashed #64748b;
        border-radius: 7px;
        background: #172438;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #cbd5e1;
        font-size: clamp(6px, 0.65vw, 10px);
        line-height: 1.4;
        overflow: hidden;
    }

    .pt-placeholder strong {
        color: #ffffff;
        font-size: clamp(10px, 1.1vw, 17px);
    }

    /* ========================================================
       LANTHANIDE AND ACTINIDE LABELS
    ======================================================== */

    .pt-series-heading {
        color: #cbd5e1;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin: 18px 0 9px;
    }

    /* ========================================================
       EMBEDDED LEGEND
    ======================================================== */

    .pt-legend-divider {
        height: 1px;
        background: #35445b;
        margin: 20px 0 15px;
    }

    .pt-legend-title {
        color: #e2e8f0;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 13px;
    }

    .pt-legend-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 12px 20px;
        align-items: center;
        padding-bottom: 4px;
    }

    .pt-legend-item {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        color: #cbd5e1;
        font-size: 11px;
        white-space: nowrap;
    }

    .pt-legend-swatch {
        width: 13px;
        height: 13px;
        border-radius: 3px;
        display: inline-block;
        flex-shrink: 0;
    }

    /* ========================================================
       ELEMENT DETAILS
    ======================================================== */

    .pt-detail-card {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 11px;
        padding: 24px 14px;
        text-align: center;
        min-height: 255px;
        box-sizing: border-box;
    }

    .pt-detail-number {
        color: #aab7ca;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    .pt-detail-symbol {
        font-size: clamp(54px, 6vw, 78px);
        font-weight: 900;
        line-height: 1.3;
    }

    .pt-detail-name {
        color: #f8fafc;
        font-size: 22px;
        font-weight: 800;
        overflow-wrap: anywhere;
    }

    .pt-detail-mass {
        color: #aab7ca;
        font-size: 13px;
        margin-top: 7px;
    }

    .pt-detail-category {
        display: inline-block;
        padding: 5px 11px;
        border-radius: 5px;
        color: white;
        font-size: 10px;
        font-weight: 800;
        margin-top: 12px;
    }

    .pt-info-box {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 8px;
        padding: 13px;
        min-height: 78px;
        box-sizing: border-box;
    }

    .pt-info-label {
        color: #94a3b8;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 0.8px;
        text-transform: uppercase;
    }

    .pt-info-value {
        color: #f1f5f9;
        font-size: 16px;
        font-weight: 750;
        margin-top: 7px;
        overflow-wrap: anywhere;
    }

    /* ========================================================
       SEARCH RESULT CARDS
    ======================================================== */

    .pt-result {
        background: #172438;
        border: 1px solid var(--pt-accent, #40516a);
        border-radius: 9px;
        padding: 15px;
        text-align: center;
        margin-bottom: 8px;
    }

    .pt-result-symbol {
        font-size: 34px;
        font-weight: 900;
    }

    .pt-result-number {
        color: #94a3b8;
        font-size: 10px;
    }

    .pt-result-name {
        color: #f1f5f9;
        font-size: 13px;
        font-weight: 750;
    }

    /* ========================================================
       SMALLER SCREENS
    ======================================================== */

    @media (max-width: 900px) {

        .st-key-pt_table_scroll {
            padding: 6px !important;
        }

        .st-key-pt_table_scroll
        [data-testid="stHorizontalBlock"] {
            gap: 2px !important;
        }

        .st-key-pt_table_scroll
        [data-testid="stHorizontalBlock"]
        > [data-testid="column"]:first-child {
            flex-basis: 15px !important;
            width: 15px !important;
            min-width: 15px !important;
            max-width: 15px !important;
        }

        .st-key-pt_table_scroll
        [data-testid="stButton"] button {
            height: 60px !important;
            min-height: 60px !important;
            padding: 2px 0 !important;
        }

        .st-key-pt_table_scroll
        [data-testid="stButton"] button p {
            font-size: 6px !important;
            line-height: 1.15 !important;
        }

        .pt-placeholder {
            height: 60px;
            font-size: 7px;
        }

        .pt-legend-grid {
            gap: 10px 13px;
        }
    }

    </style>
    """ + ''.join(tile_css),
    unsafe_allow_html=True,
)


# ============================================================
# HELPER FUNCTIONS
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


def render_legend():
    legend_items = []

    for category, color in CATEGORY_COLORS.items():
        if category == 'Unknown':
            continue

        legend_items.append(
            f"""
            <div class="pt-legend-item">
                <span
                    class="pt-legend-swatch"
                    style="background:{color};">
                </span>
                <span>{html.escape(category)}</span>
            </div>
            """
        )

    st.markdown(
        """
        <div class="pt-legend-divider"></div>
        <div class="pt-legend-title">
            Element classifications
        </div>
        <div class="pt-legend-grid">
        """ + ''.join(legend_items) + """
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
    gap='small',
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
        element
        for element in filtered
        if element.get('category') == selected_category
    ]

st.caption(
    f"Showing {len(filtered)} of {len(ELEMENTS)} elements."
)


# ============================================================
# PERIODIC TABLE
# ============================================================

st.markdown(
    """
    <div class="pt-section-heading">Periodic table</div>
    <div class="pt-section-note">
        The standard 18-group arrangement. The lanthanides and
        actinides are displayed in separate rows below the main table.
    </div>
    """,
    unsafe_allow_html=True,
)

if (
    not search_query
    and selected_category == 'All classifications'
):

    with st.container(key='pt_table_scroll'):

        # ----------------------------------------------------
        # GROUP HEADINGS
        # ----------------------------------------------------

        heading_columns = st.columns(
            [0.32] + [1] * 18,
            gap='small',
        )

        for group in range(1, 19):
            with heading_columns[group]:
                st.markdown(
                    f'<div class="pt-group-number">{group}</div>',
                    unsafe_allow_html=True,
                )

        # ----------------------------------------------------
        # MAIN TABLE: PERIODS 1–7
        # ----------------------------------------------------

        for period in range(1, 8):

            row_columns = st.columns(
                [0.32] + [1] * 18,
                gap='small',
            )

            with row_columns[0]:
                st.markdown(
                    f'<div class="pt-period-number">{period}</div>',
                    unsafe_allow_html=True,
                )

            period_elements = [
                element
                for element in ELEMENTS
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
                        render_placeholder(
                            '57–71',
                            'Lanthanides',
                        )

                    elif period == 7 and group == 3:
                        render_placeholder(
                            '89–103',
                            'Actinides',
                        )

        # ----------------------------------------------------
        # LANTHANIDE SERIES
        # ----------------------------------------------------

        st.markdown(
            '<div class="pt-series-heading">'
            'Lanthanide series · 57–71'
            '</div>',
            unsafe_allow_html=True,
        )

        lanthanide_columns = st.columns(
            [0.32] + [1] * 18,
            gap='small',
        )

        with lanthanide_columns[0]:
            st.markdown(
                '<div class="pt-period-number">6</div>',
                unsafe_allow_html=True,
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
                    render_element_button(
                        element,
                        'lanthanide',
                    )

        # ----------------------------------------------------
        # ACTINIDE SERIES
        # ----------------------------------------------------

        st.markdown(
            '<div class="pt-series-heading">'
            'Actinide series · 89–103'
            '</div>',
            unsafe_allow_html=True,
        )

        actinide_columns = st.columns(
            [0.32] + [1] * 18,
            gap='small',
        )

        with actinide_columns[0]:
            st.markdown(
                '<div class="pt-period-number">7</div>',
                unsafe_allow_html=True,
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
                    render_element_button(
                        element,
                        'actinide',
                    )

        # ----------------------------------------------------
        # LEGEND EMBEDDED INSIDE TABLE FRAME
        # ----------------------------------------------------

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
                background = element_background(element)

                st.markdown(
                    f"""
                    <div class="pt-result"
                         style="--pt-accent:{color};
                                background:{background};">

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

                        <div style="color:#c1ccda;font-size:11px;">
                            {html.escape(element['category'])}
                        </div>

                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button(
                    'Select element',
                    key=f"pt_result_{element['number']}",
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

                <div class="pt-detail-symbol"
                     style="color:{color};">
                    {html.escape(selected_element['symbol'])}
                </div>

                <div class="pt-detail-name">
                    {html.escape(selected_element['name'])}
                </div>

                <div class="pt-detail-mass">
                    Atomic mass:
                    {html.escape(str(selected_element['mass']))} u
                </div>

                <span class="pt-detail-category"
                      style="background:{color};">
                    {html.escape(selected_element['category'])}
                </span>

            </div>
            """,
            unsafe_allow_html=True,
        )

    # --------------------------------------------------------
    # GENERAL PROPERTIES
    # --------------------------------------------------------

    with detail_right:

        st.markdown('#### General properties')

        property_columns = st.columns(
            4,
            gap='small',
        )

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

        state_col, category_col = st.columns(
            2,
            gap='small',
        )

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

    # --------------------------------------------------------
    # CLASSIFICATION
    # --------------------------------------------------------

    st.write('')
    st.markdown('#### Periodic table classification')

    classification = selected_element['category']

    location = (
        f"group {selected_element['group']}"
        if selected_element['group']
        else 'the f-block'
    )

    st.markdown(
        f"""
        <div style="
            background:#142238;
            border-left:5px solid {color};
            padding:14px 16px;
            border-radius:5px;
            color:#e2e8f0;
        ">
            <div style="font-size:15px;font-weight:800;">
                {html.escape(classification)}
            </div>

            <div style="
                font-size:12px;
                color:#94a3b8;
                margin-top:5px;
            ">
                Located in period {selected_element['period']},
                {html.escape(location)}.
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
