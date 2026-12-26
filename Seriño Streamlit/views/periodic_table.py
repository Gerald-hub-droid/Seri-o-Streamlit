from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import streamlit as st

from core.element_data import (
    ACTINIDES,
    CATEGORY_LABELS,
    ELEMENT_BY_NUMBER,
    ELEMENTS,
    LANTHANIDES,
    Element,
)

PT_CSS = """
<style>
.pt-grid {
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
    margin-bottom: 12px;
}
.pt-f-row {
    display: grid;
    grid-template-columns: repeat(14, minmax(0, 1fr));
    gap: 5px;
    margin-bottom: 10px;
}
.pt-tile {
    border-radius: 6px;
    padding: 6px 5px;
    min-height: 76px;
    border: 1px solid rgba(148, 163, 184, 0.25);
    background: rgba(15, 23, 42, 0.85);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.pt-tile--selected {
    outline: 2px solid #ffffff;
    outline-offset: -2px;
}
.pt-spacer {
    min-height: 76px;
}
.pt-num { font-size: 0.65rem; opacity: 0.82; line-height: 1; }
.pt-sym { font-size: 1.05rem; font-weight: 700; line-height: 1.1; text-align: center; }
.pt-name { font-size: 0.58rem; text-align: center; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.pt-mass { font-size: 0.54rem; text-align: center; opacity: 0.72; }
.pt-cat-reactive-nonmetal { border-color: #2dd4bf; background: rgba(13, 148, 136, 0.22); }
.pt-cat-noble-gas { border-color: #c084fc; background: rgba(147, 51, 234, 0.22); }
.pt-cat-alkali-metal { border-color: #fb923c; background: rgba(234, 88, 12, 0.22); }
.pt-cat-alkaline-earth-metal { border-color: #facc15; background: rgba(202, 138, 4, 0.22); }
.pt-cat-metalloid { border-color: #84cc16; background: rgba(101, 163, 13, 0.22); }
.pt-cat-halogen { border-color: #818cf8; background: rgba(79, 70, 229, 0.22); }
.pt-cat-post-transition-metal { border-color: #34d399; background: rgba(5, 150, 105, 0.22); }
.pt-cat-transition-metal { border-color: #60a5fa; background: rgba(37, 99, 235, 0.22); }
.pt-cat-lanthanide { border-color: #f472b6; background: rgba(219, 39, 119, 0.22); }
.pt-cat-actinide { border-color: #fb7185; background: rgba(225, 29, 72, 0.22); }
.pt-cat-unknown { border-color: #94a3b8; background: rgba(71, 85, 105, 0.28); }
.pt-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    font-size: 0.78rem;
    margin-top: 8px;
}
.pt-legend-item { display: inline-flex; align-items: center; gap: 6px; }
.pt-swatch { width: 12px; height: 12px; border-radius: 3px; display: inline-block; }
</style>
"""


def _render_element_tile(el: Element, selected_num: Optional[int]) -> str:
    selected_cls = " pt-tile--selected" if el.number == selected_num else ""
    return (
        f'<div class="pt-tile pt-cat-{el.category}{selected_cls}">'
        f'<div class="pt-num">{el.number}</div>'
        f'<div class="pt-sym">{el.symbol}</div>'
        f'<div class="pt-name">{el.name}</div>'
        f'<div class="pt-mass">{el.mass}</div>'
        f"</div>"
    )


def _matches_filter(el: Element, query: str, category: str) -> bool:
    if category != "all" and el.category != category:
        return False
    if not query:
        return True
    q = query.strip().lower()
    return (
        q in el.name.lower()
        or q in el.symbol.lower()
        or q == str(el.number)
    )


def render() -> None:
    st.markdown(PT_CSS, unsafe_allow_html=True)

    if "pt_selected_number" not in st.session_state:
        st.session_state.pt_selected_number = 57

    col_search, col_cat, col_pick = st.columns([2, 2, 2])
    with col_search:
        query = st.text_input("Search element", placeholder="Name, symbol, or atomic number")
    with col_cat:
        cat_options = ["all"] + list(CATEGORY_LABELS.keys())
        category = st.selectbox(
            "Category",
            options=cat_options,
            format_func=lambda k: "All categories" if k == "all" else CATEGORY_LABELS[k],
        )
    with col_pick:
        all_numbers = [el.number for el in ELEMENTS + LANTHANIDES + ACTINIDES]
        selected_num = st.selectbox(
            "Inspect element",
            options=all_numbers,
            index=all_numbers.index(st.session_state.pt_selected_number)
            if st.session_state.pt_selected_number in all_numbers
            else 0,
            format_func=lambda n: f"{n} · {ELEMENT_BY_NUMBER[n].symbol} — {ELEMENT_BY_NUMBER[n].name}",
        )
        st.session_state.pt_selected_number = selected_num

    main_lookup: Dict[Tuple[int, int], Element] = {
        (el.row, el.col): el for el in ELEMENTS
    }
    grid_parts: List[str] = ['<div class="pt-grid">']
    for row in range(1, 8):
        for col in range(1, 19):
            el = main_lookup.get((row, col))
            if el is None:
                grid_parts.append('<div class="pt-spacer"></div>')
            elif _matches_filter(el, query, category):
                grid_parts.append(_render_element_tile(el, selected_num))
            else:
                grid_parts.append('<div class="pt-tile" style="opacity:0.2;">'
                                f'<div class="pt-num">{el.number}</div>'
                                f'<div class="pt-sym">{el.symbol}</div>'
                                "</div>")
    grid_parts.append("</div>")
    st.markdown("".join(grid_parts), unsafe_allow_html=True)

    st.caption("LANTHANIDES · 58–71")
    lan_parts = ['<div class="pt-f-row">']
    for el in LANTHANIDES:
        lan_parts.append(_render_element_tile(el, selected_num))
    lan_parts.append("</div>")
    st.markdown("".join(lan_parts), unsafe_allow_html=True)

    st.caption("ACTINIDES · 90–103")
    act_parts = ['<div class="pt-f-row">']
    for el in ACTINIDES:
        act_parts.append(_render_element_tile(el, selected_num))
    act_parts.append("</div>")
    st.markdown("".join(act_parts), unsafe_allow_html=True)

    selected = ELEMENT_BY_NUMBER[selected_num]
    st.info(
        f"**{selected.number} · {selected.name} ({selected.symbol})** — "
        f"{CATEGORY_LABELS[selected.category]} · Mass: {selected.mass} · "
        f"State: {selected.state} · {selected.summary}"
    )

    legend_html = ['<div class="pt-legend">']
    for key, label in CATEGORY_LABELS.items():
        legend_html.append(
            f'<span class="pt-legend-item">'
            f'<span class="pt-swatch pt-cat-{key}"></span>{label}'
            f"</span>"
        )
    legend_html.append("</div>")
    st.markdown("".join(legend_html), unsafe_allow_html=True)
    st.caption(
        "Lanthanides (58–71) and actinides (90–103) are displayed in separate rows below "
        "57 La and 89 Ac to match the Royal Society of Chemistry layout."
    )
