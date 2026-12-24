"""Interactive periodic table with a modern, poster-inspired layout."""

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
    1: "IA",
    2: "IIA",
    3: "IIIB",
    4: "IVB",
    5: "VB",
    6: "VIB",
    7: "VIIB",
    8: "VIIIB",
    9: "VIIIB",
    10: "VIIIB",
    11: "IB",
    12: "IIB",
    13: "IIIA",
    14: "IVA",
    15: "VA",
    16: "VIA",
    17: "VIIA",
    18: "VIIIA",
}

CATEGORY_BG = {
    "Alkali metal": "#fee2e2",
    "Alkaline earth metal": "#fef3c7",
    "Transition metal": "#dbeafe",
    "Post-transition metal": "#ede9fe",
    "Metalloid": "#ffedd5",
    "Nonmetal": "#dcfce7",
    "Reactive nonmetal": "#dcfce7",
    "Halogen": "#dcfce7",
    "Noble gas": "#fce7f3",
    "Lanthanide": "#ccfbf1",
    "Actinide": "#d9f5e5",
}

CATEGORY_BORDER = {
    "Alkali metal": "#f87171",
    "Alkaline earth metal": "#fbbf24",
    "Transition metal": "#60a5fa",
    "Post-transition metal": "#a78bfa",
    "Metalloid": "#fb923c",
    "Nonmetal": "#4ade80",
    "Reactive nonmetal": "#4ade80",
    "Halogen": "#4ade80",
    "Noble gas": "#f472b6",
    "Lanthanide": "#2dd4bf",
    "Actinide": "#4ade80",
}

DEFAULT_BG = "#f1f5f9"
DEFAULT_BORDER = "#94a3b8"

STATE_COLORS = {
    "gas": "#b91c1c",
    "liquid": "#1d4ed8",
    "solid": "#0f172a",
    "unknown": "#475569",
}

LEGEND_ITEMS = [
    (
        "Alkali metals",
        CATEGORY_BG["Alkali metal"],
        CATEGORY_BORDER["Alkali metal"],
    ),
    (
        "Alkaline earth metals",
        CATEGORY_BG["Alkaline earth metal"],
        CATEGORY_BORDER["Alkaline earth metal"],
    ),
    (
        "Transition metals",
        CATEGORY_BG["Transition metal"],
        CATEGORY_BORDER["Transition metal"],
    ),
    (
        "Post-transition metals",
        CATEGORY_BG["Post-transition metal"],
        CATEGORY_BORDER["Post-transition metal"],
    ),
    (
        "Metalloids",
        CATEGORY_BG["Metalloid"],
        CATEGORY_BORDER["Metalloid"],
    ),
    (
        "Reactive nonmetals",
        CATEGORY_BG["Reactive nonmetal"],
        CATEGORY_BORDER["Reactive nonmetal"],
    ),
    (
        "Noble gases",
        CATEGORY_BG["Noble gas"],
        CATEGORY_BORDER["Noble gas"],
    ),
    (
        "Lanthanides",
        CATEGORY_BG["Lanthanide"],
        CATEGORY_BORDER["Lanthanide"],
    ),
    (
        "Actinides",
        CATEGORY_BG["Actinide"],
        CATEGORY_BORDER["Actinide"],
    ),
    (
        "Unknown chemical properties",
        DEFAULT_BG,
        DEFAULT_BORDER,
    ),
]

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

ELEMENTS_BY_NUM = {
    int(element["number"]): element
    for element in ELEMENTS
}


st.session_state.setdefault(
    "pt_selected",
    26 if 26 in ELEMENTS_BY_NUM else next(iter(ELEMENTS_BY_NUM)),
)
st.session_state.setdefault("pt_search", "")
st.session_state.setdefault("pt_category", "All families")
st.session_state.setdefault("pt_state", "All states")


def _shells_text(element: dict) -> str:
    shells = element.get("shells") or element.get("electron_shells")

    if isinstance(shells, (list, tuple)) and shells:
        return "-".join(str(value) for value in shells)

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


def _matches_filters(
    element: dict,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
) -> bool:
    return (
        int(element["number"]) in matched_nums
        and (
            category_filter == "All families"
            or element.get("category") == category_filter
        )
        and (
            state_filter == "All states"
            or _state_bucket(element) == state_filter.lower()
        )
    )


def _reset_filters() -> None:
    st.session_state.pt_search = ""
    st.session_state.pt_category = "All families"
    st.session_state.pt_state = "All states"


def _element_button(element: dict, selected_number: int) -> None:
    number = int(element["number"])
    symbol = str(element["symbol"])
    name = str(element["name"])
    mass = str(element["mass"])

    category = element.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

    selected_style = (
        "outline: 3px solid #2563eb; outline-offset: 2px;"
        if number == selected_number
        else ""
    )

    shells = _shells_text(element)
    shells_line = f"  \n{shells}" if shells else ""

    st.markdown(
        f"""
        <style>
        .st-key-pt_btn_{number} button {{
            background: {background} !important;
            border: 1px solid {border} !important;
            color: #0f172a !important;
            {selected_style}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )

    with st.container(key=f"pt_btn_{number}"):
        if st.button(
            f"{number}  \n**{symbol}**  \n{name}  \n{mass}{shells_line}",
            key=f"element_select_{number}",
            help=(
                f"{name} ({symbol}) · Atomic number {number} · "
                f"{category} · {_state_bucket(element).title()}"
            ),
            use_container_width=True,
        ):
            st.session_state.pt_selected = number

            try:
                st.rerun(scope="fragment")
            except TypeError:
                st.rerun()


def render_poster_chart(selected_number: int) -> None:
    st.markdown(
        """
        <style>
        .pt-heading {
            text-align: center;
            padding: 22px 8px 12px;
        }

        .pt-eyebrow {
            font-size: 10px;
            font-weight: 800;
            letter-spacing: .18em;
            text-transform: uppercase;
            color: #94a3b8;
        }

        .pt-heading h2 {
            margin: 6px 0;
            font-size: clamp(1.7rem, 3vw, 2.6rem);
            font-weight: 800;
            letter-spacing: -.04em;
        }

        .pt-subtitle {
            font-size: 12px;
            color: #94a3b8;
        }

        .pt-key {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 12px;
            margin: 10px auto 20px;
            font-size: 10px;
            color: #94a3b8;
        }

        .pt-key-label {
            display: grid;
            grid-template-rows: repeat(5, 16px);
            align-items: center;
        }

        .pt-key-left {
            text-align: right;
        }

        .pt-key-right {
            text-align: left;
        }

        .pt-example {
            display: grid;
            grid-template-rows: repeat(5, 16px);
            align-items: center;
            width: 72px;
            padding: 5px;
            border: 1px solid #94a3b8;
            border-radius: 8px;
            text-align: center;
            background: #f8fafc;
            color: #0f172a;
        }

        .pt-example strong {
            font-size: 19px;
            line-height: 1;
        }

        .pt-group {
            text-align: center;
            font-size: 11px;
            font-weight: 800;
            line-height: 1.25;
            padding: 4px 0 8px;
        }

        .pt-group small {
            font-size: 8px;
            color: #94a3b8;
        }

        div[class*="st-key-pt_btn_"] button {
            height: 96px;
            min-height: 96px;
            padding: 4px 1px;
            border-radius: 7px;
            transition:
                transform .15s ease,
                box-shadow .15s ease;
        }

        div[class*="st-key-pt_btn_"] button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 14px rgba(15, 23, 42, .18);
        }

        div[class*="st-key-pt_btn_"] button:focus-visible {
            outline: 3px solid #2563eb;
            outline-offset: 2px;
        }

        div[class*="st-key-pt_btn_"] button p {
            color: #0f172a;
            font-size: clamp(7px, .7vw, 10px);
            line-height: 1.35;
            overflow-wrap: anywhere;
            text-align: center;
        }

        div[class*="st-key-pt_btn_"] button strong {
            font-size: clamp(14px, 1.3vw, 20px);
            line-height: 1.2;
        }

        .pt-series-stub {
            height: 96px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            border: 1px dashed #94a3b8;
            border-radius: 7px;
            color: #94a3b8;
            font-size: 10px;
            text-align: center;
        }

        .pt-series-label {
            font-size: 11px;
            font-weight: 800;
            letter-spacing: .08em;
            text-transform: uppercase;
            color: #94a3b8;
            margin: 20px 0 6px;
        }

        .pt-legend {
            display: flex;
            flex-wrap: wrap;
            gap: 9px 16px;
            padding: 8px 0 16px;
        }

        .pt-legend-item {
            display: flex;
            align-items: center;
            gap: 6px;
            font-size: 11px;
        }

        .pt-legend-color {
            width: 12px;
            height: 12px;
            border-radius: 3px;
            flex-shrink: 0;
        }

        @media (prefers-reduced-motion: reduce) {
            div[class*="st-key-pt_btn_"] button {
                transition: none;
            }
        }
        </style>

        <div class="pt-heading">
            <div class="pt-eyebrow">
                The elements · An interactive reference
            </div>

            <h2>Periodic Table of the Elements</h2>

            <div class="pt-subtitle">
                Select an element to explore its properties
            </div>
        </div>

        <div class="pt-key">
            <div class="pt-key-label pt-key-left">
                <span>Atomic number →</span>
                <span></span>
                <span>Name →</span>
                <span></span>
                <span>Shells →</span>
            </div>

            <div class="pt-example">
                <span>1</span>
                <strong>H</strong>
                <span>Hydrogen</span>
                <span>1.008</span>
                <span>1</span>
            </div>

            <div class="pt-key-label pt-key-right">
                <span></span>
                <span>← Symbol</span>
                <span></span>
                <span>← Atomic weight</span>
                <span></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    group_columns = st.columns(18, gap="small")

    for group, column in enumerate(group_columns, start=1):
        with column:
            st.markdown(
                f"""
                <div class="pt-group">
                    {group}<br>
                    <small>{GROUP_LABELS[group]}</small>
                </div>
                """,
                unsafe_allow_html=True,
            )

    for period in range(1, 8):
        period_elements = {
            int(element.get("column", 1)): element
            for element in ELEMENTS
            if (
                int(element.get("row", element.get("period", 1)))
                == period
            )
            and not (
                57 <= int(element["number"]) <= 71
                or 89 <= int(element["number"]) <= 103
            )
        }

        columns = st.columns(18, gap="small")

        for group, column in enumerate(columns, start=1):
            with column:
                element = period_elements.get(group)

                if element is not None:
                    _element_button(element, selected_number)

                elif group == 3 and period in (6, 7):
                    label = (
                        "57–71<br>La–Lu"
                        if period == 6
                        else "89–103<br>Ac–Lr"
                    )

                    st.markdown(
                        f'<div class="pt-series-stub">{label}</div>',
                        unsafe_allow_html=True,
                    )

                else:
                    st.empty()

    for series_name, start, end in [
        ("Lanthanides", 57, 71),
        ("Actinides", 89, 103),
    ]:
        st.markdown(
            f'<div class="pt-series-label">{series_name}</div>',
            unsafe_allow_html=True,
        )

        columns = st.columns(18, gap="small")

        for index, number in enumerate(range(start, end + 1)):
            element = ELEMENTS_BY_NUM.get(number)

            if element:
                with columns[index + 3]:
                    _element_button(element, selected_number)

    st.markdown("#### Element Categories")

    legend = '<div class="pt-legend">' + "".join(
        f'<div class="pt-legend-item">'
        f'<span class="pt-legend-color" '
        f'style="background:{background};'
        f'border:1px solid {border};"></span>'
        f"{html.escape(label)}"
        f"</div>"
        for label, background, border in LEGEND_ITEMS
    ) + "</div>"

    st.markdown(legend, unsafe_allow_html=True)


@st.fragment
def periodic_table_workspace() -> None:
    c_search, c_cat, c_state, c_reset = st.columns(
        [2.2, 1.6, 1.1, 0.8],
        vertical_alignment="bottom",
    )

    with c_search:
        search_query = st.text_input(
            "Search",
            placeholder="Name, symbol, or number...",
            key="pt_search",
        )

    with c_cat:
        category_filter = st.selectbox(
            "Element family",
            ["All families"] + CATEGORIES,
            key="pt_category",
        )

    with c_state:
        state_filter = st.selectbox(
            "State",
            ["All states", "Gas", "Liquid", "Solid", "Unknown"],
            key="pt_state",
        )

    with c_reset:
        st.button(
            "Reset",
            use_container_width=True,
            on_click=_reset_filters,
        )

    if search_query.strip():
        matched_nums = {
            int(element["number"])
            for element in search_elements(search_query)
        }
    else:
        matched_nums = set(ELEMENTS_BY_NUM)

    has_filter = (
        bool(search_query.strip())
        or category_filter != "All families"
        or state_filter != "All states"
    )

    filtered_elements = [
        element
        for element in ELEMENTS
        if _matches_filters(
            element,
            matched_nums,
            category_filter,
            state_filter,
        )
    ]

    selected_num = int(st.session_state.pt_selected)

    st.caption(
        f"Showing {len(filtered_elements)} of {len(ELEMENTS)} "
        f"matching elements · Highlighted: #{selected_num}."
    )

    if has_filter:
        matches = ", ".join(
            f"{element['number']} {element['symbol']}"
            for element in filtered_elements
        )

        st.caption(f"Matching elements: {matches or 'None'}")

    render_poster_chart(selected_num)

    st.divider()
    st.subheader("Element Information")

    selected = (
        find_element(selected_num)
        or ELEMENTS_BY_NUM[selected_num]
    )

    category = selected.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
    name_color = STATE_COLORS[_state_bucket(selected)]
    shells = _shells_text(selected)

    left, right = st.columns(
        [1, 2],
        vertical_alignment="top",
    )

    with left:
        st.html(
            f'<div style="'
            f"background:{background};"
            f"border:2px solid {border};"
            f"border-radius:12px;"
            f"padding:20px;"
            f"text-align:center;"
            f'color:#0f172a;">'
            f'<div style="font-size:12px;font-weight:700;">'
            f'ATOMIC NUMBER {selected["number"]}'
            f"</div>"
            f'<div style="font-size:60px;font-weight:900;'
            f'line-height:1.05;">'
            f'{html.escape(str(selected["symbol"]))}'
            f"</div>"
            f'<div style="font-size:20px;font-weight:800;'
            f'color:{name_color};">'
            f'{html.escape(str(selected["name"]))}'
            f"</div>"
            f'<div style="font-size:13px;font-weight:600;'
            f'margin-top:6px;">'
            f'{html.escape(str(selected["mass"]))} u'
            f"</div>"
            f'<div style="font-size:12px;margin-top:6px;">'
            f"{html.escape(str(category))}"
            f"</div>"
            f"</div>"
        )

    with right:
        st.markdown("#### General Properties")
        st.write(f'**Element:** {selected["name"]}')
        st.write(f'**Symbol:** {selected["symbol"]}')
        st.write(f'**Atomic number:** {selected["number"]}')
        st.write(f'**Atomic mass:** {selected["mass"]} u')
        st.write(f"**Category:** {category}")
        st.write(f'**Period:** {selected["period"]}')

        group = selected.get("group")
        cas_label = GROUP_LABELS.get(group, "") if group else ""

        group_display = (
            f"{group} ({cas_label})"
            if group
            else "f-block"
        )

        st.write(f"**Group:** {group_display}")

        if shells:
            st.write(f"**Electrons per shell:** {shells}")

        if selected.get("state"):
            st.write(f'**Physical state:** {selected["state"]}')


periodic_table_workspace()

st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
