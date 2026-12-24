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

CATEGORIES = [category for category in CATEGORY_COLORS if category != 'Unknown']


# ============================================================
# SESSION STATE
# ============================================================

st.session_state.setdefault('pt_selected', 26)
st.session_state.setdefault('pt_search', '')
st.session_state.setdefault('pt_category', 'All classifications')


def _reset_filters() -> None:
    st.session_state.pt_search = ''
    st.session_state.pt_category = 'All classifications'


def _select_element(number: int) -> None:
    st.session_state.pt_selected = number


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def element_color(element: dict) -> str:
    return CATEGORY_COLORS.get(element.get('category', 'Unknown'), CATEGORY_COLORS['Unknown'])


def element_background(element: dict) -> str:
    return CATEGORY_BACKGROUNDS.get(element.get('category', 'Unknown'), CATEGORY_BACKGROUNDS['Unknown'])


def element_label(element: dict) -> str:
    return (
        f"{element['number']}\n"
        f"**{element['symbol']}**\n"
        f"{element['name']}\n"
        f"{element['mass']}"
    )


def render_element_button(element: dict, key_prefix: str = 'main') -> None:
    number = element['number']
    is_selected = number == st.session_state.pt_selected
    container_key = 'pt_tile_selected' if is_selected else f'pt_tile_{number}'

    with st.container(key=container_key):
        st.button(
            element_label(element),
            key=f'pt_{key_prefix}_{number}',
            use_container_width=True,
            help=f"{element['name']} — Atomic number {number}",
            on_click=_select_element,
            args=(number,),
        )


def render_placeholder(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="pt-placeholder">
            <strong>{html.escape(title)}</strong>
            <span>{html.escape(subtitle)}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_info_box(label: str, value) -> None:
    st.markdown(
        f"""
        <div class="pt-info-box">
            <div class="pt-info-label">{html.escape(str(label))}</div>
            <div class="pt-info-value">{html.escape(str(value))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_legend() -> None:
    legend_items = [
        f"""
        <div class="pt-legend-item">
            <span class="pt-legend-swatch" style="background:{color};"></span>
            <span>{html.escape(category)}</span>
        </div>
        """
        for category, color in CATEGORY_COLORS.items()
        if category != 'Unknown'
    ]

    st.markdown(
        '<div class="pt-legend-divider"></div>'
        '<div class="pt-legend-title">ELEMENT CLASSIFICATIONS</div>'
        f'<div class="pt-legend-grid">{"".join(legend_items)}</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# DYNAMIC ELEMENT TILE CSS
# ============================================================

tile_rules = []
for element in ELEMENTS:
    number = element['number']
    color = element_color(element)
    background = element_background(element)
    tile_rules.append(
        f"""
        .st-key-pt_tile_{number} [data-testid="stButton"] button {{
            background: {background} !important;
            border: 1px solid {color} !important;
        }}
        .st-key-pt_tile_{number} [data-testid="stButton"] button:hover {{
            background: {color} !important;
            border: 2px solid #ffffff !important;
        }}
        .st-key-pt_tile_{number} [data-testid="stButton"] button:focus {{
            border: 2px solid #ffffff !important;
            box-shadow: 0 0 0 2px {color} !important;
        }}
        """
    )

selected_elem = find_element(st.session_state.pt_selected)
selected_accent = element_color(selected_elem) if selected_elem else '#38bdf8'
selected_bg = element_background(selected_elem) if selected_elem else '#1e3a5f'


# ============================================================
# PAGE CSS
# ============================================================

st.markdown(
    """
    <style>
    .block-container {
        width: 100% !important;
        max-width: 100% !important;
        padding-left: clamp(8px, 1.2vw, 20px) !important;
        padding-right: clamp(8px, 1.2vw, 20px) !important;
    }

    .pt-heading {
        color: #e8edf5;
        font-size: 1.25rem;
        font-weight: 850;
        letter-spacing: 1.2px;
    }

    .pt-subheading {
        color: #94a3b8;
        font-size: 0.9rem;
        margin-top: 5px;
        line-height: 1.6;
    }

    .st-key-pt_table_scroll {
        width: 100% !important;
        max-width: 100% !important;
        box-sizing: border-box !important;
        overflow-x: auto !important;
        padding: clamp(8px, 1vw, 16px) !important;
        background: #101a2b !important;
        border: 1px solid #35445b !important;
        border-radius: 13px !important;
    }

    .st-key-pt_table_scroll [data-testid="stHorizontalBlock"] {
        display: flex !important;
        flex-wrap: nowrap !important;
        width: 100% !important;
        min-width: 920px !important;
        gap: clamp(2px, 0.32vw, 6px) !important;
        align-items: stretch !important;
        box-sizing: border-box !important;
    }

    .st-key-pt_table_scroll [data-testid="column"] {
        flex: 1 1 0 !important;
        width: 0 !important;
        min-width: 0 !important;
        box-sizing: border-box !important;
    }

    .st-key-pt_table_scroll [data-testid="column"]:first-child {
        flex: 0 0 24px !important;
        width: 24px !important;
        min-width: 24px !important;
        max-width: 24px !important;
    }

    .pt-group-number {
        color: #aab7ca;
        text-align: center;
        font-size: 11px;
        font-weight: 800;
        padding: 7px 0 12px;
    }

    .pt-period-number {
        color: #aab7ca;
        text-align: center;
        font-size: 11px;
        font-weight: 800;
        padding-top: 9px;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] {
        width: 100% !important;
        margin: 0 !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button {
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        width: 100% !important;
        min-width: 0 !important;
        height: 82px !important;
        min-height: 82px !important;
        padding: 3px 2px !important;
        border-radius: 7px !important;
        background: #1a273a !important;
        border: 1px solid #475569 !important;
        box-shadow: none !important;
        overflow: hidden !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35) !important;
    }

    .st-key-pt_table_scroll [data-testid="stButton"] button p {
        color: #f1f5f9 !important;
        font-size: 8.5px !important;
        font-weight: 650 !important;
        line-height: 1.2 !important;
        text-align: center !important;
        white-space: pre-line !important;
        overflow: hidden !important;
        text-overflow: ellipsis !important;
        margin: 0 !important;
    }

    .pt-placeholder {
        width: 100%;
        height: 82px;
        box-sizing: border-box;
        border: 1px dashed #64748b;
        border-radius: 8px;
        background: #172438;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
        color: #cbd5e1;
        font-size: 9px;
        line-height: 1.4;
        padding: 2px;
    }

    .pt-placeholder strong {
        color: #ffffff;
        font-size: 12px;
    }

    .pt-series-heading {
        color: #cbd5e1;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin: 18px 0 10px;
    }

    .pt-legend-divider {
        height: 1px;
        background: #35445b;
        margin: 22px 0 16px;
    }

    .pt-legend-title {
        color: #e2e8f0;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 14px;
    }

    .pt-legend-grid {
        display: flex;
        flex-wrap: wrap;
        gap: 12px 22px;
        align-items: center;
        padding-bottom: 5px;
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

    .pt-detail-card {
        background: #142238;
        border: 1px solid #344963;
        border-radius: 10px;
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
        line-height: 1.25;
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

    .pt-result {
        background: #172438;
        border: 1px solid #40516a;
        border-radius: 8px;
        padding: 14px;
        text-align: center;
        margin-bottom: 8px;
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

    .pt-classification {
        background: #142238;
        border-radius: 5px;
        padding: 14px 16px;
        color: #e2e8f0;
    }
    </style>
    """
    + ''.join(tile_rules)
    + f"""
    <style>
    .st-key-pt_table_scroll .st-key-pt_tile_selected [data-testid="stButton"] button {{
        background: {selected_bg} !important;
        border: 3px solid #ffffff !important;
        box-shadow: 0 0 0 2px {selected_accent}, 0 0 15px rgba(255, 255, 255, 0.25) !important;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# PAGE HEADING
# ============================================================

st.markdown(
    """
    <div class="pt-heading">THE PERIODIC TABLE OF ELEMENTS</div>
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

search_col, category_col, reset_col = st.columns([3, 2, 0.8], vertical_alignment='bottom')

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
    st.button('Reset', use_container_width=True, on_click=_reset_filters)


# ============================================================
# FILTER ELEMENTS
# ============================================================

filtered = search_elements(search_query) if search_query.strip() else list(ELEMENTS)

if selected_category != 'All classifications':
    filtered = [element for element in filtered if element.get('category') == selected_category]

st.caption(f"Showing {len(filtered)} of {len(ELEMENTS)} elements.")


# ============================================================
# AUTHENTIC PERIODIC TABLE
# ============================================================

st.markdown('### Periodic table')

if not search_query.strip() and selected_category == 'All classifications':
    with st.container(key='pt_table_scroll'):
        heading_columns = st.columns([0.36] + [1] * 18, gap='small')
        for group in range(1, 19):
            with heading_columns[group]:
                st.markdown(f'<div class="pt-group-number">{group}</div>', unsafe_allow_html=True)

        for period in range(1, 8):
            row_columns = st.columns([0.36] + [1] * 18, gap='small')
            with row_columns[0]:
                st.markdown(f'<div class="pt-period-number">{period}</div>', unsafe_allow_html=True)

            elements_by_group = {
                element['column']: element
                for element in ELEMENTS
                if element['period'] == period and element.get('row', element['period']) == period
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

        # Lanthanides (57–71) placed across columns 4..18 (or using element['column'] if already 4..18)
        st.markdown('<div class="pt-series-heading">LANTHANIDE SERIES · 57–71</div>', unsafe_allow_html=True)
        lanthanide_columns = st.columns([0.36] + [1] * 18, gap='small')
        with lanthanide_columns[0]:
            st.markdown('<div class="pt-period-number">6</div>', unsafe_allow_html=True)

        lanthanide_list = [e for e in ELEMENTS if 57 <= e['number'] <= 71]
        lanthanides_by_col = {
            (e['column'] if e['column'] >= 4 else i + 4): e
            for i, e in enumerate(sorted(lanthanide_list, key=lambda x: x['number']))
        }
        for group in range(1, 19):
            with lanthanide_columns[group]:
                element = lanthanides_by_col.get(group)
                if element:
                    render_element_button(element, 'lanthanide')

        # Actinides (89–103)
        st.markdown('<div class="pt-series-heading">ACTINIDE SERIES · 89–103</div>', unsafe_allow_html=True)
        actinide_columns = st.columns([0.36] + [1] * 18, gap='small')
        with actinide_columns[0]:
            st.markdown('<div class="pt-period-number">7</div>', unsafe_allow_html=True)

        actinide_list = [e for e in ELEMENTS if 89 <= e['number'] <= 103]
        actinides_by_col = {
            (e['column'] if e['column'] >= 4 else i + 4): e
            for i, e in enumerate(sorted(actinide_list, key=lambda x: x['number']))
        }
        for group in range(1, 19):
            with actinide_columns[group]:
                element = actinides_by_col.get(group)
                if element:
                    render_element_button(element, 'actinide')

        render_legend()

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
                        <div class="pt-result-number">ATOMIC NUMBER {element['number']}</div>
                        <div class="pt-result-symbol" style="color:{color};">{html.escape(element['symbol'])}</div>
                        <div class="pt-result-name">{html.escape(element['name'])}</div>
                        <div style="color:#94a3b8;font-size:10px;">{html.escape(element.get('category', 'Unknown'))}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.button(
                    'Select element',
                    key=f'pt_result_{element["number"]}',
                    use_container_width=True,
                    on_click=_select_element,
                    args=(element['number'],),
                )


# ============================================================
# SELECTED ELEMENT INFORMATION
# ============================================================

st.divider()

selected_element = find_element(st.session_state.pt_selected)

if selected_element:
    color = element_color(selected_element)
    st.markdown('### Selected element')
    detail_left, detail_right = st.columns([0.85, 2.15], gap='large')

    with detail_left:
        st.markdown(
            f"""
            <div class="pt-detail-card">
                <div class="pt-detail-number">ATOMIC NUMBER {selected_element['number']}</div>
                <div class="pt-detail-symbol" style="color:{color};">{html.escape(selected_element['symbol'])}</div>
                <div class="pt-detail-name">{html.escape(selected_element['name'])}</div>
                <div class="pt-detail-mass">Atomic mass: {html.escape(str(selected_element['mass']))} u</div>
                <span class="pt-detail-category" style="background:{color};">{html.escape(selected_element.get('category', 'Unknown'))}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with detail_right:
        st.markdown('#### General properties')
        property_columns = st.columns(4, gap='small')
        properties = [
            ('Atomic number', selected_element['number']),
            ('Atomic mass', f"{selected_element['mass']} u"),
            ('Group', selected_element.get('group') or 'f-block'),
            ('Period', selected_element['period']),
        ]
        for column, (label, value) in zip(property_columns, properties):
            with column:
                render_info_box(label, value)

        st.write('')
        state_col, category_col = st.columns(2, gap='small')
        with state_col:
            render_info_box('Physical state', selected_element.get('state', 'Unknown'))
        with category_col:
            render_info_box('Element family', selected_element.get('category', 'Unknown'))

    st.write('')
    st.markdown('#### Periodic table classification')
    classification = selected_element.get('category', 'Unknown')
    group_val = selected_element.get('group')
    st.markdown(
        f"""
        <div class="pt-classification" style="border-left:5px solid {color};">
            <div style="font-size:15px;font-weight:800;">{html.escape(classification)}</div>
            <div style="font-size:12px;color:#94a3b8;margin-top:5px;">
                Located in period {selected_element['period']},
                {('group ' + str(group_val)) if group_val else 'the f-block'}.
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
            st.button(
                'Show this element',
                key='pt_quick_show',
                use_container_width=True,
                on_click=_select_element,
                args=(result['number'],),
            )
        else:
            st.warning('No matching element was found.')


# ============================================================
# FOOTER
# ============================================================

st.write('')
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
