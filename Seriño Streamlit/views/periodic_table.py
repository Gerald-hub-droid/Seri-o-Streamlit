"""Interactive Periodic Table of Elements inspired by the reference chart."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


# ============================================================
# PAGE SETUP
# ============================================================

setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'Interactive reference with instant selection, filtering, IUPAC/CAS groups, and f-block rows.',
    '⚛️',
)


# ============================================================
# PALETTES & GROUP LABELS
# ============================================================

GROUP_LABELS = {
    1: 'IA', 2: 'IIA', 3: 'IIIB', 4: 'IVB', 5: 'VB', 6: 'VIB',
    7: 'VIIB', 8: 'VIIIB', 9: 'VIIIB', 10: 'VIIIB', 11: 'IB', 12: 'IIB',
    13: 'IIIA', 14: 'IVA', 15: 'VA', 16: 'VIA', 17: 'VIIA', 18: 'VIIIA',
}

CATEGORY_BG = {
    'Alkali metal': '#f3a4a8',
    'Alkaline earth metal': '#f7d58b',
    'Transition metal': '#9fd2e6',
    'Post-transition metal': '#c5b8e8',
    'Metalloid': '#e4b393',
    'Nonmetal': '#a5df9d',
    'Reactive nonmetal': '#a5df9d',
    'Halogen': '#a5df9d',
    'Noble gas': '#f3b7d8',
    'Lanthanide': '#89d4cb',
    'Actinide': '#97d39c',
}

CATEGORY_BORDER = {
    'Alkali metal': '#d9777e',
    'Alkaline earth metal': '#d8af56',
    'Transition metal': '#69a9c4',
    'Post-transition metal': '#9684cc',
    'Metalloid': '#c48a63',
    'Nonmetal': '#6bb862',
    'Reactive nonmetal': '#6bb862',
    'Halogen': '#6bb862',
    'Noble gas': '#d682b2',
    'Lanthanide': '#55aca2',
    'Actinide': '#62ad68',
}

DEFAULT_BG = '#cbd5e1'
DEFAULT_BORDER = '#94a3b8'

STATE_COLORS = {
    'gas': '#c62828',
    'liquid': '#1565c0',
    'solid': '#111827',
    'unknown': '#374151',
}

LEGEND_ITEMS = [
    ('Alkali metals', CATEGORY_BG['Alkali metal'], CATEGORY_BORDER['Alkali metal']),
    ('Alkaline earth metals', CATEGORY_BG['Alkaline earth metal'], CATEGORY_BORDER['Alkaline earth metal']),
    ('Transition metals', CATEGORY_BG['Transition metal'], CATEGORY_BORDER['Transition metal']),
    ('Post-transition metals', CATEGORY_BG['Post-transition metal'], CATEGORY_BORDER['Post-transition metal']),
    ('Metalloids', CATEGORY_BG['Metalloid'], CATEGORY_BORDER['Metalloid']),
    ('Reactive nonmetals', CATEGORY_BG['Reactive nonmetal'], CATEGORY_BORDER['Reactive nonmetal']),
    ('Noble gases', CATEGORY_BG['Noble gas'], CATEGORY_BORDER['Noble gas']),
    ('Lanthanides', CATEGORY_BG['Lanthanide'], CATEGORY_BORDER['Lanthanide']),
    ('Actinides', CATEGORY_BG['Actinide'], CATEGORY_BORDER['Actinide']),
    ('Unknown chemical properties', DEFAULT_BG, DEFAULT_BORDER),
]

CATEGORIES = [
    'Alkali metal', 'Alkaline earth metal', 'Transition metal',
    'Post-transition metal', 'Metalloid', 'Nonmetal', 'Halogen',
    'Noble gas', 'Lanthanide', 'Actinide',
]

ELEMENTS_BY_NUM = {int(e['number']): e for e in ELEMENTS}
LABEL_TO_NUM = {
    f"{e['number']} — {e['name']} ({e['symbol']})": int(e['number'])
    for e in ELEMENTS
}
NUM_TO_LABEL = {v: k for k, v in LABEL_TO_NUM.items()}

st.session_state.setdefault('pt_selected', 26 if 26 in ELEMENTS_BY_NUM else next(iter(ELEMENTS_BY_NUM)))
st.session_state.setdefault('pt_search', '')
st.session_state.setdefault('pt_category', 'All families')
st.session_state.setdefault('pt_state', 'All states')


def _shells_text(element: dict) -> str:
    shells = element.get('shells') or element.get('electron_shells')
    if isinstance(shells, (list, tuple)) and shells:
        return '-'.join(str(x) for x in shells)
    return str(element.get('shells_text') or '')


def _state_bucket(element: dict) -> str:
    raw = str(element.get('state') or 'solid').strip().lower()
    if 'gas' in raw:
        return 'gas'
    if 'liq' in raw:
        return 'liquid'
    if 'unk' in raw:
        return 'unknown'
    return 'solid'


def _state_color(element: dict) -> str:
    return STATE_COLORS[_state_bucket(element)]


def _matches_filters(
    element: dict,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
) -> bool:
    num = int(element['number'])
    if num not in matched_nums:
        return False
    if category_filter != 'All families' and element.get('category') != category_filter:
        return False
    if state_filter != 'All states' and _state_bucket(element) != state_filter.lower():
        return False
    return True


def _reset_filters() -> None:
    st.session_state.pt_search = ''
    st.session_state.pt_category = 'All families'
    st.session_state.pt_state = 'All states'


def _select_element(num: int) -> None:
    st.session_state.pt_selected = int(num)


def _render_poster_header_and_key() -> None:
    chips_html = ''.join(
        f'<span class="pt-chip"><i style="background:{bg};border-color:{bd};"></i>{html.escape(label)}</span>'
        for label, bg, bd in LEGEND_ITEMS
    )
    grp_html = ''.join(
        f'<div class="pt-grp-hdr">'
        f'<span class="pt-grp-num">{g}</span>'
        f'<span class="pt-grp-cas">{GROUP_LABELS[g]}</span>'
        f'</div>'
        for g in range(1, 19)
    )

    poster_html = (
        '<style>'
        '.pt-poster-shell{'
        'background:#ffffff;color:#111827;border-radius:14px 14px 0 0;'
        'padding:20px 18px 10px;box-shadow:0 14px 36px rgba(2,6,23,0.35);'
        '}'
        '.pt-poster-title{'
        'text-align:center;font-size:clamp(1.35rem,2.5vw,2.15rem);font-weight:900;'
        'letter-spacing:-0.02em;color:#0f172a;margin:0 0 12px;'
        '}'
        '.pt-grp-row{'
        'display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;margin-bottom:8px;'
        '}'
        '.pt-grp-hdr{text-align:center;line-height:1.2;color:#111827;}'
        '.pt-grp-num{display:block;font-size:11px;font-weight:800;}'
        '.pt-grp-cas{display:block;font-size:8.5px;font-weight:700;color:#334155;}'
        '.pt-top-band{'
        'display:grid;grid-template-columns:1fr 14fr 1fr;gap:8px;align-items:center;'
        '}'
        '.pt-key-legend-box{'
        'display:grid;grid-template-columns:1fr 1.15fr;gap:10px;align-items:center;'
        'background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:8px 12px;'
        '}'
        '.pt-key-strip{display:flex;align-items:center;justify-content:center;gap:8px;}'
        '.pt-key-left,.pt-key-right{font-size:8.5px;font-weight:700;color:#1e293b;line-height:1.55;white-space:nowrap;}'
        '.pt-key-left{text-align:right;}'
        '.pt-key-right{text-align:left;}'
        '.pt-key-sample{'
        'width:68px;border:1.5px solid #64748b;background:#f1f5f9;'
        'border-radius:4px;padding:3px;text-align:center;flex-shrink:0;'
        '}'
        '.pt-key-sample .s-num{font-size:8px;font-weight:700;}'
        '.pt-key-sample .s-sym{font-size:17px;font-weight:900;line-height:1.05;}'
        '.pt-key-sample .s-name{font-size:7.5px;font-weight:700;}'
        '.pt-key-sample .s-mass{font-size:6.5px;color:#334155;}'
        '.pt-legend-strip{display:flex;flex-direction:column;gap:4px;font-size:8.2px;}'
        '.pt-legend-row{display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px;}'
        '.pt-state-tag{font-weight:800;}'
        '.pt-chip{display:inline-flex;align-items:center;gap:4px;font-weight:600;white-space:nowrap;}'
        '.pt-chip i{display:inline-block;width:9px;height:9px;border:1px solid;border-radius:2px;}'
        '.st-key-pt_grid_host{'
        'background:#ffffff;border-radius:0 0 14px 14px;padding:6px 18px 20px;overflow-x:auto;'
        '}'
        '.st-key-pt_grid_host [data-testid="stHorizontalBlock"]{'
        'flex-wrap:nowrap !important;min-width:1080px !important;gap:4px !important;'
        '}'
        '.st-key-pt_grid_host [data-testid="column"]{'
        'flex:1 1 0 !important;min-width:0 !important;'
        '}'
        '</style>'
        '<div class="pt-poster-shell">'
        '<h2 class="pt-poster-title">Periodic Table of the Elements</h2>'
        f'<div class="pt-grp-row">{grp_html}</div>'
        '<div class="pt-top-band">'
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">1 · H</div>'
        '<div class="pt-key-legend-box">'
        '<div class="pt-key-strip">'
        '<div class="pt-key-left">Atomic Number &rarr;<br>Name &rarr;<br>Shells &rarr;</div>'
        '<div class="pt-key-sample">'
        '<div class="s-num">1</div><div class="s-sym">H</div>'
        '<div class="s-name">Hydrogen</div><div class="s-mass">1.008</div>'
        '</div>'
        '<div class="pt-key-right">&larr; Symbol<br>&larr; Atomic Weight</div>'
        '</div>'
        '<div class="pt-legend-strip">'
        '<div class="pt-legend-row">'
        '<strong>State:</strong>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["gas"]};">GAS</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["liquid"]};">LIQUID</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["solid"]};">SOLID</span>'
        f'<span class="pt-state-tag" style="color:{STATE_COLORS["unknown"]};">UNK</span>'
        '</div>'
        f'<div class="pt-legend-row">{chips_html}</div>'
        '</div>'
        '</div>'
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">2 · He</div>'
        '</div>'
        '</div>'
    )
    st.html(poster_html)


def _render_tile_button(
    element: dict,
    selected_num: int,
    dimmed: bool,
    key_scope: str,
) -> None:
    num = int(element['number'])
    cat = element.get('category', 'Unknown')
    bg = CATEGORY_BG.get(cat, DEFAULT_BG)
    border = CATEGORY_BORDER.get(cat, DEFAULT_BORDER)
    name_color = _state_color(element)
    is_selected = num == selected_num

    short_name = str(element['name'])
    if len(short_name) > 10:
        short_name = short_name[:9] + '…'

    label = f"{num}\n{element['symbol']}\n{short_name}\n{element['mass']}"
    with st.container(key=f'pt_cell_{key_scope}_{num}'):
        st.button(
            label,
            key=f'pt_btn_{key_scope}_{num}',
            use_container_width=True,
            on_click=_select_element,
            args=(num,),
        )

    outline = '3px solid #0f172a' if is_selected else f'1px solid {border}'
    shadow = '0 0 0 2px #ffffff, 0 0 0 5px #2563eb' if is_selected else 'none'
    opacity = '0.25' if dimmed else '1'
    st.html(
        '<style>'
        f'.st-key-pt_cell_{key_scope}_{num} button{{'
        f'background:{bg} !important;border:{outline} !important;'
        f'box-shadow:{shadow} !important;opacity:{opacity} !important;'
        'color:#0f172a !important;border-radius:3px !important;'
        'min-height:76px !important;padding:3px 2px !important;line-height:1.1 !important;'
        'overflow:hidden !important;'
        '}'
        f'.st-key-pt_cell_{key_scope}_{num} button p{{'
        f'color:{name_color} !important;font-size:7.6px !important;font-weight:700 !important;'
        'white-space:pre !important;overflow:hidden !important;text-overflow:ellipsis !important;'
        'max-width:100% !important;'
        '}'
        '</style>'
    )


@st.fragment
def periodic_table_workspace() -> None:
    c_search, c_cat, c_state, c_pick, c_reset = st.columns(
        [2.2, 1.6, 1.1, 2.0, 0.8], vertical_alignment='bottom'
    )

    with c_search:
        search_query = st.text_input(
            'Search',
            placeholder='Name, symbol, or number...',
            key='pt_search',
        )
    with c_cat:
        category_filter = st.selectbox(
            'Element family',
            ['All families'] + CATEGORIES,
            key='pt_category',
        )
    with c_state:
        state_filter = st.selectbox(
            'State',
            ['All states', 'Gas', 'Liquid', 'Solid', 'Unknown'],
            key='pt_state',
        )
    with c_pick:
        labels = list(LABEL_TO_NUM.keys())
        current_label = NUM_TO_LABEL.get(int(st.session_state.pt_selected), labels[0])
        picked = st.selectbox(
            'Inspect element',
            options=labels,
            index=labels.index(current_label),
            key='pt_selector_frag',
        )
        picked_num = LABEL_TO_NUM[picked]
        if picked_num != int(st.session_state.pt_selected):
            st.session_state.pt_selected = picked_num

    with c_reset:
        st.button('Reset', use_container_width=True, on_click=_reset_filters)

    if search_query.strip():
        matched_nums = {int(e['number']) for e in search_elements(search_query)}
    else:
        matched_nums = set(ELEMENTS_BY_NUM.keys())

    has_filter = (
        len(matched_nums) < len(ELEMENTS)
        or category_filter != 'All families'
        or state_filter != 'All states'
    )
    filtered_elements = [
        e for e in ELEMENTS
        if _matches_filters(e, matched_nums, category_filter, state_filter)
    ]
    selected_num = int(st.session_state.pt_selected)

    st.caption(
        f'Click any tile to inspect (no page reload) · Showing {len(filtered_elements)} of {len(ELEMENTS)} matching elements.'
    )

    _render_poster_header_and_key()

    with st.container(key='pt_grid_host'):
        # Period 1 (H in col 1, He in col 18)
        p1_cols = st.columns(18, gap='small')
        with p1_cols[0]:
            if 1 in ELEMENTS_BY_NUM:
                e = ELEMENTS_BY_NUM[1]
                _render_tile_button(
                    e,
                    selected_num,
                    has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter),
                    'p1',
                )
        with p1_cols[17]:
            if 2 in ELEMENTS_BY_NUM:
                e = ELEMENTS_BY_NUM[2]
                _render_tile_button(
                    e,
                    selected_num,
                    has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter),
                    'p1',
                )

        # Periods 2–7
        for period in range(2, 8):
            row_cols = st.columns(18, gap='small')
            by_col = {
                int(e['column']): e
                for e in ELEMENTS
                if int(e.get('row', e.get('period', 1))) == period
                and not (57 <= int(e['number']) <= 71 or 89 <= int(e['number']) <= 103)
            }
            for g in range(1, 19):
                with row_cols[g - 1]:
                    if period == 6 and g == 3:
                        st.html('<div style="font-size:9px;text-align:center;padding-top:20px;color:#334155;">57–71<br>La–Lu</div>')
                    elif period == 7 and g == 3:
                        st.html('<div style="font-size:9px;text-align:center;padding-top:20px;color:#334155;">89–103<br>Ac–Lr</div>')
                    elif g in by_col:
                        e = by_col[g]
                        _render_tile_button(
                            e,
                            selected_num,
                            has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter),
                            f'p{period}',
                        )

        st.html('<div style="font-size:12px;font-weight:800;color:#0f172a;margin:12px 0 6px;">Lanthanides (57–71)</div>')
        la_cols = st.columns(18, gap='small')
        for idx, num in enumerate(range(57, 72)):
            if num in ELEMENTS_BY_NUM:
                e = ELEMENTS_BY_NUM[num]
                with la_cols[2 + idx]:
                    _render_tile_button(
                        e,
                        selected_num,
                        has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter),
                        'la',
                    )

        st.html('<div style="font-size:12px;font-weight:800;color:#0f172a;margin:12px 0 6px;">Actinides (89–103)</div>')
        ac_cols = st.columns(18, gap='small')
        for idx, num in enumerate(range(89, 104)):
            if num in ELEMENTS_BY_NUM:
                e = ELEMENTS_BY_NUM[num]
                with ac_cols[2 + idx]:
                    _render_tile_button(
                        e,
                        selected_num,
                        has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter),
                        'ac',
                    )

    st.divider()
    st.subheader('Element Information')
    selected = find_element(selected_num) or ELEMENTS_BY_NUM[selected_num]
    cat = selected.get('category', 'Unknown')
    bg = CATEGORY_BG.get(cat, DEFAULT_BG)
    border = CATEGORY_BORDER.get(cat, DEFAULT_BORDER)
    name_color = _state_color(selected)
    shells_str = _shells_text(selected)

    left, right = st.columns([1, 2], vertical_alignment='top')
    with left:
        st.html(
            f'<div style="background:{bg};border:2px solid {border};border-radius:10px;'
            'padding:20px;text-align:center;color:#0f172a;">'
            f'<div style="font-size:12px;font-weight:700;">ATOMIC NUMBER {selected["number"]}</div>'
            f'<div style="font-size:60px;font-weight:900;line-height:1.05;">{html.escape(str(selected["symbol"]))}</div>'
            f'<div style="font-size:20px;font-weight:800;color:{name_color};">{html.escape(str(selected["name"]))}</div>'
            f'<div style="font-size:13px;font-weight:600;margin-top:6px;">{html.escape(str(selected["mass"]))} u</div>'
            f'<div style="font-size:12px;margin-top:6px;opacity:0.85;">{html.escape(cat)}</div>'
            '</div>'
        )
    with right:
        st.markdown('#### General Properties')
        st.write(f'**Element:** {selected["name"]}')
        st.write(f'**Symbol:** {selected["symbol"]}')
        st.write(f'**Atomic number:** {selected["number"]}')
        st.write(f'**Atomic mass:** {selected["mass"]} u')
        st.write(f'**Category:** {cat}')
        st.write(f'**Period:** {selected["period"]}')
        grp = selected.get('group')
        cas = GROUP_LABELS.get(grp, '') if grp else ''
        st.write(f'**Group:** {f"{grp} ({cas})" if grp else "f-block"}')
        if shells_str:
            st.write(f'**Electrons per shell:** {shells_str}')
        if selected.get('state'):
            st.write(f'**Physical state:** {selected["state"]}')


periodic_table_workspace()

st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
