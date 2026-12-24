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

    st.html(
        f"""
        <style>
        .pt-poster-shell {{
            background: #ffffff;
            color: #111827;
            border-radius: 14px 14px 0 0;
            padding: 20px 18px 10px;
            box-shadow: 0 14px 36px rgba(2, 6, 23, 0.35);
        }}
        .pt-poster-title {{
            text-align: center;
            font-size: clamp(1.35rem, 2.5vw, 2.15rem);
            font-weight: 900;
            letter-spacing: -0.02em;
            color: #0f172a;
            margin: 0 0 12px;
        }}
        .pt-grp-row {{
            display: grid;
            grid-template-columns: repeat(18, minmax(0, 1fr));
            gap: 4px;
            margin-bottom: 8px;
        }}
        .pt-grp-hdr {{ text-align: center; line-height: 1.2; color: #111827; }}
        .pt-grp-num {{ display: block; font-size: 11px; font-weight: 800; }}
        .pt-grp-cas {{ display: block; font-size: 8.5px; font-weight: 700; color: #334155; }}
        .pt-top-band {{
            display: grid;
            grid-template-columns: 1fr 14fr 1fr;
            gap: 8px;
            align-items: center;
        }}
        .pt-key-legend-box {{
            display: grid;
            grid-template-columns: 1fr 1.15fr;
            gap: 10px;
            align-items: center;
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            padding: 8px 12px;
        }}
        .pt-key-strip {{ display: flex; align-items: center; justify-content: center; gap: 8px; }}
        .pt-key-left, .pt-key-right {{ font-size: 8.5px; font-weight: 700; color: #1e293b; line-height: 1.55; white-space: nowrap; }}
        .pt-key-left {{ text-align: right; }}
        .pt-key-right {{ text-align: left; }}
        .pt-key-sample {{
            width: 68px; border: 1.5px solid #64748b; background: #f1f5f9;
            border-radius: 4px; padding: 3px; text-align: center; flex-shrink: 0;
        }}
        .pt-key-sample .s-num {{ font-size: 8px; font-weight: 700; }}
        .pt-key-sample .s-sym {{ font-size: 17px; font-weight: 900; line-height: 1.05; }}
        .pt-key-sample .s-name {{ font-size: 7.5px; font-weight: 700; }}
        .pt-key-sample .s-mass {{ font-size: 6.5px; color: #334155; }}
        .pt-legend-strip {{ display: flex; flex-direction: column; gap: 4px; font-size: 8.2px; }}
        .pt-legend-row {{ display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; }}
        .pt-state-tag {{ font-weight: 800; }}
        .pt-chip {{ display: inline-flex; align-items: center; gap: 4px; font-weight: 600; white-space: nowrap; }}
        .pt-chip i {{ display: inline-block; width: 9px; height: 9px; border: 1px solid; border-radius: 2px; }}

        .st-key-pt_grid_host {{
            background: #ffffff;
            border-radius: 0 0 14px 14px;
            padding: 6px 18px 20px;
            overflow-x: auto;
        }}
        .st-key-pt_grid_host [data-testid="stHorizontalBlock"] {{
            flex-wrap: nowrap !important;
            min-width: 1080px !important;
            gap: 4px !important;
        }}
        .st-key-pt_grid_host [data-testid="column"] {{
            flex: 1 1 0 !important;
            min-width: 0 !important;
        }}
        </style>
        <div class="pt-poster-shell">
            <h2 class="pt-poster-title">Periodic Table of the Elements</h2>
            <div class="pt-grp-row">{grp_html}</div>
            <div class="pt-top-band">
                <div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">1 · H</div>
                <div class="pt-key-legend-box">
                    <div class="pt-key-strip">
                        <div class="pt-key-left">Atomic Number &rarr;<br>Name &rarr;<br>Shells &rarr;</div>
                        <div class="pt-key-sample">
                            <div class="s-num">1</div><div class="s-sym">H</div>
                            <div class="s-name">Hydrogen</div><div class="s-mass">1.008</div>
                        </div>
                        <div class="pt-key-right">&larr; Symbol<br>&larr; Atomic Weight</div>
                    </div>
                    <div class="pt-legend-strip">
                        <div class="pt-legend-row">
                            <strong>State:</strong>
                            <span class="pt-state-tag" style="color:{STATE_COLORS['gas']};">GAS</span>
                            <span class="pt-state-tag" style="color:{STATE_COLORS['liquid']};">LIQUID</span>
                            <span class="pt-state-tag" style="color:{STATE_COLORS['solid']};">SOLID</span>
                            <span class="pt-state-tag" style="color:{STATE_COLORS['unknown']};">UNK</span>
                        </div>
                        <div class="pt-legend-row">{chips_html}</div>
                    </div>
                </div>
                <div style="font-size:10px;font-weight:700;color:#475569;text-align:center;">2 · He</div>
            </div>
        </div>
        """
    )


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
        f'<style>'
        f'.st-key-pt_cell_{key_scope}_{num} button {{'
        f'background:{bg} !important;border:{outline} !important;'
        f'box-shadow:{shadow} !important;opacity:{opacity} !important;'
