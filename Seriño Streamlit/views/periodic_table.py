"""Modern interactive Periodic Table of Elements."""

import html
import streamlit as st

from core.element_data import ELEMENTS, find_element, search_elements
from core.ui import setup_page


setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Interactive reference with IUPAC/CAS group labels, state-colored names, and f-block rows.",
    "⚛️",
)

GROUP_LABELS = {
    1: "IA", 2: "IIA", 3: "IIIB", 4: "IVB",
    5: "VB", 6: "VIB", 7: "VIIB", 8: "VIIIB",
    9: "VIIIB", 10: "VIIIB", 11: "IB", 12: "IIB",
    13: "IIIA", 14: "IVA", 15: "VA", 16: "VIA",
    17: "VIIA", 18: "VIIIA",
}

GROUP_GUIDE_CLASS = {
    1: "pt-guide-short",
    2: "pt-guide-p2",
    3: "pt-guide-p4",
    4: "pt-guide-p4",
    5: "pt-guide-p4",
    6: "pt-guide-p4",
    7: "pt-guide-p4",
    8: "pt-guide-p4",
    9: "pt-guide-p4",
    10: "pt-guide-p4",
    11: "pt-guide-p4",
    12: "pt-guide-p4",
    13: "pt-guide-p2",
    14: "pt-guide-p2",
    15: "pt-guide-p2",
    16: "pt-guide-p2",
    17: "pt-guide-p2",
    18: "pt-guide-short",
}

FIRST_IN_GROUP = {
    1: 1, 2: 4, 3: 21, 4: 22, 5: 23, 6: 24, 7: 25, 8: 26, 9: 27,
    10: 28, 11: 29, 12: 30, 13: 5, 14: 6, 15: 7, 16: 8, 17: 9, 18: 2,
}

ARROW_TARGET_NUMBERS = set(FIRST_IN_GROUP.values())

CATEGORY_BG = {
    "Alkali metal": "#F7B7BC",
    "Alkaline earth metal": "#F7DC94",
    "Transition metal": "#AED6EA",
    "Post-transition metal": "#CEC0EE",
    "Metalloid": "#EABFA0",
    "Nonmetal": "#B8E5B3",
    "Reactive nonmetal": "#B8E5B3",
    "Halogen": "#A9DFBE",
    "Noble gas": "#F0B9DA",
    "Lanthanide": "#A4DED6",
    "Actinide": "#BCE0A3",
}

CATEGORY_BORDER = {
    "Alkali metal": "#CE6D76",
    "Alkaline earth metal": "#C7A049",
    "Transition metal": "#5E9FBE",
    "Post-transition metal": "#8E77C2",
    "Metalloid": "#B6825B",
    "Nonmetal": "#64A55D",
    "Reactive nonmetal": "#64A55D",
    "Halogen": "#5BA572",
    "Noble gas": "#C578A6",
    "Lanthanide": "#54A79C",
    "Actinide": "#72A252",
}

DEFAULT_BG = "#D6DEE7"
DEFAULT_BORDER = "#8C9BAA"

STATE_COLORS = {
    "gas": "#B91C1C",
    "liquid": "#1D4ED8",
    "solid": "#0F172A",
    "unknown": "#475569",
}

CATEGORIES = [
    "Alkali metal",
    "Alkaline earth metal",
    "Transition metal",
    "Post-transition metal",
    "Metalloid",
    "Nonmetal",
    "Halogen",
    "Noble gas",
    "Lanthanide",
    "Actinide",
]

LEGEND_ITEMS = [
    ("Alkali metals", "Alkali metal"),
    ("Alkaline earth metals", "Alkaline earth metal"),
    ("Transition metals", "Transition metal"),
    ("Post-transition metals", "Post-transition metal"),
    ("Metalloids", "Metalloid"),
    ("Reactive nonmetals", "Reactive nonmetal"),
    ("Halogens", "Halogen"),
    ("Noble gases", "Noble gas"),
    ("Lanthanides", "Lanthanide"),
    ("Actinides", "Actinide"),
    ("Unknown", "Unknown"),
]

ELEMENTS_BY_NUM = {int(el["number"]): el for el in ELEMENTS}

st.session_state.setdefault("pt_selected", 26 if 26 in ELEMENTS_BY_NUM else min(ELEMENTS_BY_NUM))
st.session_state.setdefault("pt_search", "")
st.session_state.setdefault("pt_category", "All families")
st.session_state.setdefault("pt_state", "All states")


def _shells_text(element: dict) -> str:
    shells = element.get("shells") or element.get("electron_shells")
    if isinstance(shells, (list, tuple)) and shells:
        return "-".join(str(v) for v in shells)
    return str(element.get("shells_text") or "")


def _state_bucket(element: dict) -> str:
    raw = str(element.get("state") or "solid").strip().lower()
    if "gas" in raw:
        return "gas"
    if "liq" in raw:
        return "liquid"
    if "unk" in raw:
        return "unknown"
    return "solid"


def _state_color(element: dict) -> str:
    return STATE_COLORS[_state_bucket(element)]


def _matches_filters(
    element: dict,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
) -> bool:
    num = int(element["number"])
    if num not in matched_nums:
        return False
    if category_filter != "All families" and element.get("category") != category_filter:
        return False
    if state_filter != "All states" and _state_bucket(element) != state_filter.lower():
        return False
    return True


def _reset_filters():
    st.session_state.pt_search = ""
    st.session_state.pt_category = "All families"
    st.session_state.pt_state = "All states"


def _format_mass(mass) -> str:
    text = str(mass).strip()
    if text.endswith("u"):
        return text
    try:
        val = float(text)
        return f"{val:.2f} u" if len(text) > 6 else f"{text} u"
    except ValueError:
        return f"{text[:6]} u"


def _element_label(element: dict) -> str:
    name = str(element["name"]).strip()
    return f"{element['number']}\n{element['symbol']}\n{name}\n{_format_mass(element['mass'])}"


@st.cache_data(show_spinner=False)
def _base_periodic_table_css() -> str:
    css = """
    <style>
    .stMainBlockContainer,[data-testid='stAppViewBlockContainer'],
    [data-testid='stAppViewContainer'] .main .block-container{
        max-width:100% !important;width:100% !important;
        padding-left:10px !important;padding-right:10px !important;
    }
    .pt-banner{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;
        background:linear-gradient(135deg,#F8FAFC 0%,#EEF2F7 100%);color:#0F172A;border:1px solid #CBD5E1;
        border-radius:14px 14px 0 0;padding:16px 20px 12px 20px;box-shadow:0 10px 26px rgba(2,6,23,0.22);}
    .pt-banner-title{font-size:21px;font-weight:900;letter-spacing:-0.03em;line-height:1.1;color:#0F172A;}
    .pt-banner-sub{font-size:12px;color:#475569;margin-top:3px;}
    .pt-selected-pill{font-size:12px;font-weight:800;color:#0F172A;background:#FFFFFF;border:1.5px solid #2563EB;
        border-radius:999px;padding:5px 12px;}
    .pt-group-hdr{position:relative;text-align:center;font-size:10px;font-weight:800;color:#E2E8F0;line-height:1.15;
        padding:4px 0 6px 0;min-height:34px;display:flex;flex-direction:column;justify-content:flex-end;}
    .pt-group-hdr span{display:block;font-size:8px;font-weight:600;color:#94A3B8;margin-top:1px;}
    .pt-group-hdr::after{content:"";position:absolute;left:50%;top:100%;width:1.5px;height:var(--guide-h,12px);
        transform:translateX(-50%);
        background:linear-gradient(180deg,rgba(96,165,250,0.85) 0%,rgba(148,163,184,0.45) 100%);
        pointer-events:none;z-index:2;}
    .pt-group-hdr.pt-guide-short{--guide-h:12px;}
    .pt-group-hdr.pt-guide-p2{--guide-h:132px;}
    .pt-group-hdr.pt-guide-p3{--guide-h:248px;}
    .pt-group-hdr.pt-guide-p4{--guide-h:364px;}
    [data-testid='stVerticalBlock'] [data-testid='stHorizontalBlock']:has(div[class*='st-key-pt_btn_']){
        gap:2px !important;margin-bottom:4px !important;align-items:flex-start !important;
    }
    div[class*='st-key-pt_btn_']{width:100%;margin:0 !important;padding:0 !important;}
    div[class*='st-key-pt_btn_'] [data-testid='stButton']{width:100%;margin:0 !important;}
    div[class*='st-key-pt_btn_'] [data-testid='stButton'] button{
        min-height:112px !important;height:112px !important;width:100% !important;padding:5px 2px !important;
        border-radius:4px !important;white-space:pre-line !important;overflow:hidden !important;
        box-sizing:border-box !important;
    }
    div[class*='st-key-pt_btn_'] [data-testid='stButton'] button p{
        white-space:pre-line !important;overflow-wrap:anywhere !important;word-break:break-word !important;
        line-height:1.12 !important;font-size:8.3px !important;font-weight:700 !important;
        margin:0 !important;text-align:center !important;max-width:100% !important;
    }
    div[class*='st-key-pt_btn_'] [data-testid='stButton'] button p::first-line{
        font-family:inherit !important;font-size:9px !important;font-weight:900 !important;
    }
    div[class*='st-key-pt_btn_'] [data-testid='stButton'] button:disabled{opacity:0.22 !important;}
    .pt-fblock-arrow{min-height:112px;height:112px;border-radius:4px;
        border:1px solid rgba(148,163,184,0.45);background:linear-gradient(180deg,#1E293B 0%,#0F172A 100%);
        color:#F8FAFC;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;}
    .pt-fblock-range{font-size:8.5px;font-weight:800;color:#93C5FD;}
    .pt-fblock-sub{font-size:7.8px;font-weight:700;color:#E2E8F0;}
    .pt-fblock-spacer{height:18px;width:100%;}
    .pt-legend-panel{margin-top:10px;padding:14px 18px;border:1px solid #CBD5E1;border-radius:0 0 14px 14px;
        background:#F8FAFC;color:#0F172A;}
    .pt-legend-title{font-size:10.5px;font-weight:900;letter-spacing:0.09em;text-transform:uppercase;color:#334155;margin-bottom:9px;}
    .pt-legend-grid{display:flex;flex-wrap:wrap;gap:7px 14px;}
    .pt-legend-item{display:inline-flex;align-items:center;gap:6px;font-size:10.5px;font-weight:600;color:#1E293B;}
    .pt-legend-swatch{width:12px;height:12px;border-radius:3px;border:1px solid rgba(15,23,42,0.25);}
    .pt-state-legend{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:11px;padding-top:9px;border-top:1px solid #E2E8F0;}
    .pt-state-dot{width:8px;height:8px;border-radius:50%;display:inline-block;}
    .pt-table-note{font-size:10.5px;color:#64748B;margin-left:auto;}
    .pt-meta-pills{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 14px 0;}
    .pt-meta-pill{font-size:12px;font-weight:600;padding:5px 11px;border-radius:999px;
        background:rgba(148,163,184,0.14);border:1px solid rgba(148,163,184,0.26);}
    .pt-filter-chips{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:10px;}
    .pt-filter-chip{font-size:11px;font-weight:700;padding:3px 8px;border-radius:6px;
        background:rgba(37,99,235,0.16);border:1px solid rgba(96,165,250,0.35);}
    </style>
    """
    buckets: dict[tuple[str, str], list[int]] = {}
    for number, element in ELEMENTS_BY_NUM.items():
        buckets.setdefault((element.get("category", "Unknown"), _state_bucket(element)), []).append(number)

    rules = [css]
    for (category, bucket), numbers in buckets.items():
        bg = CATEGORY_BG.get(category, DEFAULT_BG)
        border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
        fg = STATE_COLORS.get(bucket, STATE_COLORS["unknown"])
        btn_sel = ",".join(f".st-key-pt_btn_{n} [data-testid='stButton'] button" for n in numbers)
        p_sel = ",".join(f".st-key-pt_btn_{n} [data-testid='stButton'] button p" for n in numbers)
        rules.append(
            f"<style>{btn_sel}{{background:{bg} !important;border:1px solid {border} !important;color:{fg} !important;}}"
            f"{p_sel}{{color:{fg} !important;}}</style>"
        )

    arrow_sels = ",".join(f".st-key-pt_btn_{n}" for n in sorted(ARROW_TARGET_NUMBERS))
    if arrow_sels:
        rules.append(
            f"<style>{arrow_sels}{{position:relative;}}"
            f"{arrow_sels}::before{{content:'▾';position:absolute;top:-13px;left:50%;"
            f"transform:translateX(-50%);font-size:11px;line-height:1;color:#60A5FA;"
            f"pointer-events:none;z-index:5;}}</style>"
        )
    return "".join(rules)


def _periodic_table_css(selected_number: int):
    st.markdown(_base_periodic_table_css(), unsafe_allow_html=True)
    st.markdown(
        f"<style>.st-key-pt_btn_{selected_number} [data-testid='stButton'] button{{"
        f"border:2px solid #1D4ED8 !important;box-shadow:0 0 0 2px #FFFFFF,0 0 0 3px #1D4ED8 !important;}}</style>",
        unsafe_allow_html=True,
    )


def _render_element_button(element: dict, visible_numbers: set[int]):
    number = int(element["number"])
    with st.container(key=f"pt_btn_{number}"):
        if st.button(
            _element_label(element),
            key=f"element_select_{number}",
            use_container_width=True,
            disabled=number not in visible_numbers,
            help=f"#{number} {element['name']} ({element['symbol']}) · {_format_mass(element['mass'])}",
        ):
            st.session_state.pt_selected = number
            try:
                st.rerun(scope="fragment")
            except TypeError:
                st.rerun()


def _render_group_header(group: int):
    guide_cls = GROUP_GUIDE_CLASS.get(group, "pt-guide-short")
    st.markdown(
        f'<div class="pt-group-hdr {guide_cls}">{group}<span>{GROUP_LABELS[group]}</span></div>',
        unsafe_allow_html=True,
    )


def render_poster_chart(selected_number: int, visible_numbers: set[int]):
    _periodic_table_css(selected_number)
    selected_elem = ELEMENTS_BY_NUM.get(selected_number, {})
    selected_label = f"#{selected_number} · {selected_elem.get('symbol', '')} {selected_elem.get('name', '')}".strip()

    st.html(
        f"""
        <div class="pt-banner">
            <div>
                <div class="pt-banner-title">PERIODIC TABLE OF ELEMENTS</div>
                <div class="pt-banner-sub">IUPAC &amp; CAS groups · State-coded element names · Lanthanide &amp; Actinide rows</div>
            </div>
            <div class="pt-selected-pill">{html.escape(selected_label)}</div>
        </div>
        """
    )

    for period in range(1, 4):
        period_elements = {
            int(el.get("column", 1)): el
            for el in ELEMENTS
            if int(el.get("row", el.get("period", 1))) == period
        }
        columns = st.columns(18, gap="small", vertical_alignment="top")
        for group, column in enumerate(columns, start=1):
            with column:
                if period == 1 and group in (1, 18):
                    _render_group_header(group)
                elif period == 2 and group in (2, 13, 14, 15, 16, 17):
                    _render_group_header(group)
                if (el := period_elements.get(group)) is not None:
                    _render_element_button(el, visible_numbers)

    group_hdr_cols = st.columns(18, gap="small", vertical_alignment="top")
    for group in range(3, 13):
        with group_hdr_cols[group - 1]:
            _render_group_header(group)

    for period in range(4, 8):
        period_elements = {
            int(el.get("column", 1)): el
            for el in ELEMENTS
            if int(el.get("row", el.get("period", 1))) == period
            and not (57 <= int(el["number"]) <= 71 or 89 <= int(el["number"]) <= 103)
        }
        columns = st.columns(18, gap="small", vertical_alignment="top")
        for group, column in enumerate(columns, start=1):
            with column:
                if (el := period_elements.get(group)) is not None:
                    _render_element_button(el, visible_numbers)
                elif period == 6 and group == 3:
                    st.markdown('<div class="pt-fblock-arrow"><span class="pt-fblock-range">57–71</span><span class="pt-fblock-sub">Lanthanides</span></div>', unsafe_allow_html=True)
                elif period == 7 and group == 3:
                    st.markdown('<div class="pt-fblock-arrow"><span class="pt-fblock-range">89–103</span><span class="pt-fblock-sub">Actinides</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="pt-fblock-spacer"></div>', unsafe_allow_html=True)

    lan_cols = st.columns(18, gap="small", vertical_alignment="top")
    for idx, number in enumerate(range(57, 72)):
        if (el := ELEMENTS_BY_NUM.get(number)):
            with lan_cols[2 + idx]:
                _render_element_button(el, visible_numbers)

    act_cols = st.columns(18, gap="small", vertical_alignment="top")
    for idx, number in enumerate(range(89, 104)):
        if (el := ELEMENTS_BY_NUM.get(number)):
            with act_cols[2 + idx]:
                _render_element_button(el, visible_numbers)

    legend = ['<div class="pt-legend-panel"><div class="pt-legend-title">Element Classification &amp; State Key</div><div class="pt-legend-grid">']
    for label, category in LEGEND_ITEMS:
        bg = DEFAULT_BG if category == "Unknown" else CATEGORY_BG.get(category, DEFAULT_BG)
        border = DEFAULT_BORDER if category == "Unknown" else CATEGORY_BORDER.get(category, DEFAULT_BORDER)
        legend.append(f'<div class="pt-legend-item"><span class="pt-legend-swatch" style="background:{bg};border-color:{border};"></span>{html.escape(label)}</div>')
    legend.append(
        '</div><div class="pt-state-legend">'
        '<div class="pt-legend-item"><span class="pt-state-dot" style="background:#B91C1C;"></span>Gas</div>'
        '<div class="pt-legend-item"><span class="pt-state-dot" style="background:#1D4ED8;"></span>Liquid</div>'
        '<div class="pt-legend-item"><span class="pt-state-dot" style="background:#0F172A;"></span>Solid</div>'
        '<div class="pt-legend-item"><span class="pt-state-dot" style="background:#475569;"></span>Unknown</div>'
        '<span class="pt-table-note">Name color = physical state · Mass in u · Click any active tile to inspect</span>'
        '</div></div>'
    )
    st.html("".join(legend))


def render_element_information(selected: dict):
    category = selected.get("category", "Unknown")
    bg = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
    name_color = _state_color(selected)
    shells = _shells_text(selected)
    group = selected.get("group")
    cas_label = GROUP_LABELS.get(group, "") if group else ""
    group_display = f"{group} ({cas_label})" if group else "f-block"
    state_display = str(selected.get("state") or "Unknown").capitalize()

    left, right = st.columns([1, 2], vertical_alignment="top")
    with left:
        st.html(
            f"""
            <div style="background:linear-gradient(160deg,{bg} 0%,#FFFFFF 185%);border:2px solid {border};
                border-radius:16px;padding:24px 16px;text-align:center;color:#0F172A;">
                <div style="font-size:11px;font-weight:800;letter-spacing:0.12em;opacity:0.75;">ATOMIC NUMBER {selected["number"]}</div>
                <div style="font-size:68px;font-weight:900;line-height:1.05;margin:8px 0 4px 0;">{html.escape(str(selected["symbol"]))}</div>
                <div style="font-size:21px;font-weight:850;color:{name_color};">{html.escape(str(selected["name"]))}</div>
                <div style="font-size:13px;font-weight:700;margin-top:6px;opacity:0.85;">{html.escape(_format_mass(selected["mass"]))}</div>
            </div>
            """
        )
    with right:
        st.markdown("#### General Properties")
        props = [
            ("Element", selected["name"]),
            ("Symbol", selected["symbol"]),
            ("Atomic number", selected["number"]),
            ("Atomic mass", _format_mass(selected["mass"])),
            ("Category", category),
            ("Period", selected.get("period", "—")),
            ("Group", group_display),
            ("Physical state", state_display),
        ]
        if shells:
            props.append(("Electrons per shell", shells))
        col_a, col_b = st.columns(2)
        for idx, (label, value) in enumerate(props):
            (col_a if idx % 2 == 0 else col_b).markdown(f"**{label}:** {value}")


@st.fragment
def periodic_table_workspace():
    c_search, c_cat, c_state, c_reset = st.columns([2.2, 1.6, 1.1, 0.8], vertical_alignment="bottom")
    with c_search:
        search_query = st.text_input("Search", placeholder="Name, symbol, or atomic number...", key="pt_search")
    with c_cat:
        category_filter = st.selectbox("Element family", ["All families"] + CATEGORIES, key="pt_category")
    with c_state:
        state_filter = st.selectbox("Physical state", ["All states", "Gas", "Liquid", "Solid", "Unknown"], key="pt_state")
    with c_reset:
        st.button("Reset", use_container_width=True, on_click=_reset_filters)

    matched_nums = (
        {int(el["number"]) for el in search_elements(search_query)}
        if search_query.strip()
        else set(ELEMENTS_BY_NUM)
    )
    filtered = [el for el in ELEMENTS if _matches_filters(el, matched_nums, category_filter, state_filter)]
    visible_numbers = {int(el["number"]) for el in filtered}
    selected_num = int(st.session_state.pt_selected)

    st.caption(f"Showing {len(filtered)} of {len(ELEMENTS)} elements · Selected element: #{selected_num}")
    render_poster_chart(selected_num, visible_numbers)

    st.divider()
    st.subheader("Element Information")
    selected = find_element(selected_num) or ELEMENTS_BY_NUM[selected_num]
    render_element_information(selected)


periodic_table_workspace()
st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
