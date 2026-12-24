"""Interactive Periodic Table of Elements inspired by the reference chart."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'Interactive reference with instant selection, filtering, IUPAC/CAS groups, and f-block rows.',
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


def _matches_filters(element: dict, matched_nums: set[int], category_filter: str, state_filter: str) -> bool:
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


def _inject_bulk_tile_css(selected_num: int, matched_nums: set[int], category_filter: str, state_filter: str, has_filter: bool) -> None:
    rules = [
        '<style>',
        '.st-key-pt_grid_host{background:#ffffff;border-radius:14px;padding:14px 16px 20px;overflow-x:auto;}',
        '.st-key-pt_grid_host [data-testid="stHorizontalBlock"]{flex-wrap:nowrap !important;min-width:1080px !important;gap:4px !important;}',
        '.st-key-pt_grid_host [data-testid="column"]{flex:1 1 0 !important;min-width:0 !important;}',
        '.st-key-pt_grid_host button{min-height:74px !important;padding:3px 2px !important;line-height:1.12 !important;border-radius:3px !important;overflow:hidden !important;}',
        '.st-key-pt_grid_host button p{font-size:7.6px !important;font-weight:700 !important;white-space:pre !important;overflow:hidden !important;text-overflow:ellipsis !important;max-width:100% !important;}',
    ]
    for e in ELEMENTS:
        num = int(e['number'])
        cat = e.get('category', 'Unknown')
        bg = CATEGORY_BG.get(cat, DEFAULT_BG)
        border = CATEGORY_BORDER.get(cat, DEFAULT_BORDER)
        fg = _state_color(e)
        dimmed = has_filter and not _matches_filters(e, matched_nums, category_filter, state_filter)
        sel = num == selected_num
        outline = '3px solid #0f172a' if sel else f'1px solid {border}'
        shadow = '0 0 0 2px #ffffff,0 0 0 5px #2563eb' if sel else 'none'
        op = '0.25' if dimmed else '1'
        rules.append(
            f'.st-key-pt_cell_{num} button{{background:{bg} !important;border:{outline} !important;box-shadow:{shadow} !important;opacity:{op} !important;}}'
            f'.st-key-pt_cell_{num} button p{{color:{fg} !important;}}'
        )
    rules.append('</style>')
    st.html(''.join(rules))


def _tile_button(element: dict) -> None:
    num = int(element['number'])
    short_name = str(element['name'])
    if len(short_name) > 10:
        short_name = short_name[:9] + '…'
    label = f"{num}\n{element['symbol']}\n{short_name}\n{element['mass']}"
    with st.container(key=f'pt_cell_{num}'):
        st.button(
            label,
            key=f'pt_btn_{num}',
            use_container_width=True,
            on_click=_select_element,
            args=(num,),
        )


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
    with c_reset:
        st.button('Reset', use_container_width=True, on_click=_reset_filters)

    matched_nums = {int(e['number']) for e in search_elements(search_query)} if search_query.strip() else set(ELEMENTS_BY_NUM.keys())
    has_filter = len(matched_nums) < len(ELEMENTS) or category_filter != 'All families' or state_filter != 'All states'
    filtered_elements = [e for e in ELEMENTS if _matches_filters(e, matched_nums, category_filter, state_filter)]
    selected_num = int(st.session_state.pt_selected)

    st.caption(f'Click any tile to inspect · Showing {len(filtered_elements)} of {len(ELEMENTS)} matching elements.')

    _inject_bulk_tile_css(selected_num, matched_nums, category_filter, state_filter, has_filter)

    with st.container(key='pt_grid_host'):
        p1_cols = st.columns(18, gap='small')
        with p1_cols[0]:
            if 1 in ELEMENTS_BY_NUM:
                _tile_button(ELEMENTS_BY_NUM[1])
        with p1_cols[17]:
            if 2 in ELEMENTS_BY_NUM:
                _tile_button(ELEMENTS_BY_NUM[2])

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
                        st.markdown('<div style="font-size:9px;text-align:center;padding-top:20px;color:#334155;">57–71<br>La–Lu</div>', unsafe_allow_html=True)
                    elif period == 7 and g == 3:
                        st.markdown('<div style="font-size:9px;text-align:center;padding-top:20px;color:#334155;">89–103<br>Ac–Lr</div>', unsafe_allow_html=True)
                    elif g in by_col:
                        _tile_button(by_col[g])

        st.markdown('**Lanthanides (57–71)**')
        la_cols = st.columns(18, gap='small')
        for idx, num in enumerate(range(57, 72)):
            if num in ELEMENTS_BY_NUM:
                with la_cols[2 + idx]:
                    _tile_button(ELEMENTS_BY_NUM[num])

        st.markdown('**Actinides (89–103)**')
        ac_cols = st.columns(18, gap='small')
        for idx, num in enumerate(range(89, 104)):
            if num in ELEMENTS_BY_NUM:
                with ac_cols[2 + idx]:
                    _tile_button(ELEMENTS_BY_NUM[num])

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
