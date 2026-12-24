"""Interactive Periodic Table of Elements inspired by the reference chart."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'Interactive reference with IUPAC/CAS group labels, state-colored names, and f-block rows.',
    '⚛️',
)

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


def _tile_html(
    element: dict,
    col: int,
    row: int,
    selected: bool = False,
    dimmed: bool = False,
) -> str:
    num = int(element['number'])
    sym = html.escape(str(element['symbol']))
    name = html.escape(str(element['name']))
    mass = html.escape(str(element['mass']))
    shells = html.escape(_shells_text(element))
    cat = element.get('category', 'Unknown')
    bg = CATEGORY_BG.get(cat, DEFAULT_BG)
    border = CATEGORY_BORDER.get(cat, DEFAULT_BORDER)
    name_color = _state_color(element)

    cls = 'pt-tile'
    if selected:
        cls += ' is-selected'
    if dimmed:
        cls += ' is-dimmed'

    shells_html = f'<span class="pt-shells">{shells}</span>' if shells else ''
    return (
        f'<div class="{cls}" style="grid-column:{col};grid-row:{row};'
        f'background:{bg};border-color:{border};">'
        f'<span class="pt-num">{num}</span>'
        f'<span class="pt-sym">{sym}</span>'
        f'<span class="pt-name" style="color:{name_color};">{name}</span>'
        f'<span class="pt-mass">{mass}</span>'
        f'{shells_html}'
        f'</div>'
    )


def render_poster_chart(
    selected_number: int,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
    has_filter: bool,
) -> None:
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

    parts = [
        '<style>'
        '.pt-poster-wrap{background:#ffffff;color:#111827;border-radius:14px;padding:22px 18px 26px;'
        'box-shadow:0 14px 36px rgba(2,6,23,0.35);overflow-x:auto;width:100%;box-sizing:border-box;}'
        '.pt-poster-inner{min-width:1040px;}'
        '.pt-poster-title{text-align:center;font-size:clamp(1.35rem,2.5vw,2.15rem);font-weight:900;'
        'letter-spacing:-0.02em;color:#0f172a;margin:0 0 14px;}'
        '.pt-top-meta{display:grid;grid-template-columns:1fr 3.6fr 1fr;gap:8px;align-items:center;margin-bottom:10px;}'
        '.pt-inset-box{display:grid;grid-template-columns:1fr 1.35fr;gap:14px;align-items:center;'
        'background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:10px 14px;}'
        '.pt-key-strip{display:flex;align-items:center;justify-content:center;gap:10px;}'
        '.pt-key-left,.pt-key-right{font-size:9px;font-weight:700;color:#1e293b;line-height:1.65;white-space:nowrap;}'
        '.pt-key-left{text-align:right;}'
        '.pt-key-right{text-align:left;}'
        '.pt-key-sample{width:76px;border:1.5px solid #64748b;background:#f1f5f9;border-radius:4px;padding:4px;text-align:center;flex-shrink:0;}'
        '.pt-key-sample .s-num{font-size:8px;font-weight:700;}'
        '.pt-key-sample .s-sym{font-size:18px;font-weight:900;line-height:1.05;}'
        '.pt-key-sample .s-name{font-size:7.6px;font-weight:700;}'
        '.pt-key-sample .s-mass{font-size:6.8px;color:#334155;}'
        '.pt-legend-strip{display:flex;flex-direction:column;gap:5px;font-size:8.4px;}'
        '.pt-legend-row{display:flex;flex-wrap:wrap;align-items:center;gap:4px 9px;}'
        '.pt-state-tag{font-weight:800;}'
        '.pt-chip{display:inline-flex;align-items:center;gap:4px;font-weight:600;white-space:nowrap;}'
        '.pt-chip i{display:inline-block;width:9px;height:9px;border:1px solid;border-radius:2px;}'
        '.pt-main-grid{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;align-items:stretch;}'
        '.pt-grp-hdr{text-align:center;line-height:1.2;padding:2px 0 6px;color:#111827;}'
        '.pt-grp-num{display:block;font-size:11px;font-weight:800;}'
        '.pt-grp-cas{display:block;font-size:8.5px;font-weight:700;color:#334155;}'
        '.pt-tile{border:1px solid;border-radius:3px;padding:4px 2px;min-height:82px;'
        'display:flex;flex-direction:column;align-items:center;justify-content:space-between;'
        'box-sizing:border-box;min-width:0;overflow:hidden;}'
        '.pt-tile.is-dimmed{opacity:0.22;filter:grayscale(0.65);}'
        '.pt-tile.is-selected{outline:3px solid #0f172a;outline-offset:-1px;'
        'box-shadow:0 0 0 2px #ffffff,0 0 0 5px #2563eb;opacity:1;filter:none;z-index:3;}'
        '.pt-num{width:100%;text-align:center;font-size:9px;font-weight:700;color:#111827;line-height:1.1;}'
        '.pt-sym{font-size:19px;font-weight:900;color:#0f172a;line-height:1.05;letter-spacing:-0.03em;}'
        '.pt-name{font-size:7.8px;font-weight:700;line-height:1.1;text-align:center;max-width:100%;'
        'overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}'
        '.pt-mass{font-size:7.1px;font-weight:600;color:#1f2937;line-height:1.1;}'
        '.pt-shells{font-size:6.5px;font-weight:600;color:#334155;line-height:1.1;}'
        '.pt-series-stub{border:1px solid #cbd5e1;background:#f8fafc;border-radius:3px;'
        'display:flex;flex-direction:column;align-items:center;justify-content:center;'
        'font-size:8.2px;font-weight:700;color:#1e293b;text-align:center;padding:4px 2px;gap:2px;}'
        '.pt-fblock-grid{display:grid;grid-template-columns:repeat(18,minmax(0,1fr));gap:4px;margin-top:16px;}'
        '</style>'
        '<div class="pt-poster-wrap"><div class="pt-poster-inner">'
        '<h2 class="pt-poster-title">Periodic Table of the Elements</h2>'
        '<div class="pt-top-meta">'
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">Group 1 · H</div>'
        '<div class="pt-inset-box">'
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
        '<div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">Group 18 · He</div>'
        '</div>'
        f'<div class="pt-main-grid">{grp_html}'
    ]

    for e in ELEMENTS:
        num = int(e['number'])
        if (57 <= num <= 71) or (89 <= num <= 103):
            continue
        row = int(e.get('row', e.get('period', 1))) + 1
        col = int(e.get('column', 1))
        dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
        parts.append(_tile_html(e, col, row, selected=(num == selected_number), dimmed=dimmed))

    parts.append(
        '<div class="pt-series-stub" style="grid-column:3;grid-row:7;">57–71<br>La–Lu</div>'
        '<div class="pt-series-stub" style="grid-column:3;grid-row:8;">89–103<br>Ac–Lr</div>'
    )

    parts.append('</div><div class="pt-fblock-grid">')

    for idx, num in enumerate(range(57, 72)):
        e = ELEMENTS_BY_NUM.get(num)
        if e:
            dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
            parts.append(_tile_html(e, 4 + idx, 1, selected=(num == selected_number), dimmed=dimmed))

    for idx, num in enumerate(range(89, 104)):
        e = ELEMENTS_BY_NUM.get(num)
        if e:
            dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
            parts.append(_tile_html(e, 4 + idx, 2, selected=(num == selected_number), dimmed=dimmed))

    parts.append('</div></div></div>')
    st.html(''.join(parts))


@st.fragment
def periodic_table_workspace() -> None:
    c_search, c_cat, c_state, c_pick, c_reset = st.columns(
        [2.2, 1.6, 1.1, 2.0, 0.8], vertical_alignment='bottom'
    )
    with c_search:
        search_query = st.text_input('Search', placeholder='Name, symbol, or number...', key='pt_search')
    with c_cat:
        category_filter = st.selectbox('Element family', ['All families'] + CATEGORIES, key='pt_category')
    with c_state:
        state_filter = st.selectbox('State', ['All states', 'Gas', 'Liquid', 'Solid', 'Unknown'], key='pt_state')
    with c_pick:
        labels = list(LABEL_TO_NUM.keys())
        current_label = NUM_TO_LABEL.get(int(st.session_state.pt_selected), labels[0])
        picked = st.selectbox('Inspect element', options=labels, index=labels.index(current_label), key='pt_selector_frag')
        picked_num = LABEL_TO_NUM[picked]
        if picked_num != int(st.session_state.pt_selected):
            st.session_state.pt_selected = picked_num
            try:
                st.rerun(scope='fragment')
            except TypeError:
                st.rerun()
    with c_reset:
        st.button('Reset', use_container_width=True, on_click=_reset_filters)

    matched_nums = {int(e['number']) for e in search_elements(search_query)} if search_query.strip() else set(ELEMENTS_BY_NUM.keys())
    has_filter = len(matched_nums) < len(ELEMENTS) or category_filter != 'All families' or state_filter != 'All states'
    filtered_elements = [e for e in ELEMENTS if _matches_filters(e, matched_nums, category_filter, state_filter)]
    selected_num = int(st.session_state.pt_selected)

    st.caption(f'Showing {len(filtered_elements)} of {len(ELEMENTS)} matching elements · Highlighted: #{selected_num}.')

    if has_filter and filtered_elements:
        quick_labels = [f"{e['number']} {e['symbol']}" for e in filtered_elements[:18]]
        quick_map = {f"{e['number']} {e['symbol']}": int(e['number']) for e in filtered_elements[:18]}
        picked_quick = st.pills('Matching elements', quick_labels, key='pt_quick_pills')
        if picked_quick and quick_map[picked_quick] != selected_num:
            st.session_state.pt_selected = quick_map[picked_quick]
            selected_num = quick_map[picked_quick]
            try:
                st.rerun(scope='fragment')
            except TypeError:
                st.rerun()

    render_poster_chart(selected_num, matched_nums, category_filter, state_filter, has_filter)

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
            f'<div style="background:{bg};border:2px solid {border};border-radius:10px;padding:20px;text-align:center;color:#0f172a;">'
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
