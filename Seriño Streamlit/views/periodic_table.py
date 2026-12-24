"""Interactive Periodic Table of Elements inspired by the reference chart."""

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
    "Alkali metal": "#f3a4a8",
    "Alkaline earth metal": "#f7d58b",
    "Transition metal": "#9fd2e6",
    "Post-transition metal": "#c5b8e8",
    "Metalloid": "#e4b393",
    "Nonmetal": "#a5df9d",
    "Reactive nonmetal": "#a5df9d",
    "Halogen": "#a5df9d",
    "Noble gas": "#f3b7d8",
    "Lanthanide": "#89d4cb",
    "Actinide": "#97d39c",
}

CATEGORY_BORDER = {
    "Alkali metal": "#d9777e",
    "Alkaline earth metal": "#d8af56",
    "Transition metal": "#69a9c4",
    "Post-transition metal": "#9684cc",
    "Metalloid": "#c48a63",
    "Nonmetal": "#6bb862",
    "Reactive nonmetal": "#6bb862",
    "Halogen": "#6bb862",
    "Noble gas": "#d682b2",
    "Lanthanide": "#55aca2",
    "Actinide": "#62ad68",
}

DEFAULT_BG = "#cbd5e1"
DEFAULT_BORDER = "#94a3b8"

STATE_COLORS = {
    "gas": "#c62828",
    "liquid": "#1565c0",
    "solid": "#111827",
    "unknown": "#374151",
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

LABEL_TO_NUM = {
    f"{element['number']} — {element['name']} ({element['symbol']})":
        int(element["number"])
    for element in ELEMENTS
}

NUM_TO_LABEL = {
    number: label
    for label, number in LABEL_TO_NUM.items()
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


def _state_color(element: dict) -> str:
    return STATE_COLORS[_state_bucket(element)]


def _matches_filters(
    element: dict,
    matched_nums: set[int],
    category_filter: str,
    state_filter: str,
) -> bool:
    number = int(element["number"])

    if number not in matched_nums:
        return False

    if (
        category_filter != "All families"
        and element.get("category") != category_filter
    ):
        return False

    if (
        state_filter != "All states"
        and _state_bucket(element) != state_filter.lower()
    ):
        return False

    return True


def _reset_filters() -> None:
    st.session_state.pt_search = ""
    st.session_state.pt_category = "All families"
    st.session_state.pt_state = "All states"


def _tile_html(
    element: dict,
    col: int,
    row: int,
    selected: bool = False,
) -> str:
    number = int(element["number"])
    symbol = html.escape(str(element["symbol"]))
    name = html.escape(str(element["name"]))
    mass = html.escape(str(element["mass"]))
    shells = html.escape(_shells_text(element))

    category = element.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
    name_color = _state_color(element)

    classes = "pt-tile"

    if selected:
        classes += " is-selected"

    shells_html = (
        f'<span class="pt-shells">{shells}</span>'
        if shells
        else ""
    )

    return (
        f'<div class="{classes}" '
        f'style="grid-column:{col};grid-row:{row};'
        f'background:{background};border-color:{border};">'
        f'<span class="pt-num">{number}</span>'
        f'<span class="pt-sym">{symbol}</span>'
        f'<span class="pt-name" style="color:{name_color};">'
        f"{name}</span>"
        f'<span class="pt-mass">{mass}</span>'
        f"{shells_html}"
        f"</div>"
    )


def render_poster_chart(selected_number: int) -> None:
    st.markdown(
        """
        <style>
        .pt-axis {
            text-align: center;
            font-size: 11px;
            font-weight: 800;
            color: var(--text-color);
            padding: 5px 0;
        }

        .pt-group {
            font-size: 10px;
            text-align: center;
            font-weight: 800;
            line-height: 1.2;
        }

        .pt-group small {
            font-size: 8px;
            opacity: 0.7;
        }

        div[class*="st-key-pt_btn_"] button {
            min-height: 88px;
            height: 88px;
            padding: 3px 1px;
            border-radius: 5px;
            white-space: pre-line;
            line-height: 1.25;
            font-size: 10px;
            font-weight: 700;
        }

        div[class*="st-key-pt_btn_"] button p {
            font-size: 10px;
            line-height: 1.25;
        }

        div[class*="st-key-pt_btn_"] button:hover {
            border: 2px solid #2563eb;
            transform: translateY(-2px);
        }

        .pt-legend {
            display: flex;
            flex-wrap: wrap;
            gap: 10px 16px;
            padding: 14px 0;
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
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Group labels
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

    # Main periodic table
    for period in range(1, 8):
        period_elements = {
            int(element.get("column", 1)): element
            for element in ELEMENTS
            if int(element.get("row", element.get("period", 1))) == period
            and not (
                57 <= int(element["number"]) <= 71
                or 89 <= int(element["number"]) <= 103
            )
        }

        columns = st.columns(18, gap="small")

        for group, column in enumerate(columns, start=1):
            element = period_elements.get(group)

            with column:
                if element is None:
                    st.empty()
                    continue

                number = int(element["number"])
                symbol = element["symbol"]
                name = element["name"]
                mass = element["mass"]

                category = element.get("category", "Unknown")
                background = CATEGORY_BG.get(category, DEFAULT_BG)
                border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

                is_selected = number == selected_number

                st.markdown(
                    f"""
                    <style>
                    div[class*="st-key-pt_btn_{number}"] button {{
                        background: {background} !important;
                        border: {"3px solid #2563eb" if is_selected else f"1px solid {border}"} !important;
                        color: #111827 !important;
                    }}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                with st.container(key=f"pt_btn_{number}"):
                    if st.button(
                        f"{number}\n{symbol}\n{name}\n{mass}",
                        key=f"element_select_{number}",
                        use_container_width=True,
                    ):
                        st.session_state.pt_selected = number
                        st.rerun()

    # Lanthanides and actinides
    st.markdown("")

    for series_name, start, end in [
        ("Lanthanides", 57, 71),
        ("Actinides", 89, 103),
    ]:
        st.caption(series_name)

        columns = st.columns(18, gap="small")

        for index, number in enumerate(range(start, end + 1)):
            element = ELEMENTS_BY_NUM.get(number)

            if not element:
                continue

            category = element.get("category", "Unknown")
            background = CATEGORY_BG.get(category, DEFAULT_BG)
            border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)

            is_selected = number == selected_number

            with columns[index + 3]:
                st.markdown(
                    f"""
                    <style>
                    div[class*="st-key-pt_btn_{number}"] button {{
                        background: {background} !important;
                        border: {"3px solid #2563eb" if is_selected else f"1px solid {border}"} !important;
                        color: #111827 !important;
                    }}
                    </style>
                    """,
                    unsafe_allow_html=True,
                )

                with st.container(key=f"pt_btn_{number}"):
                    if st.button(
                        f"{number}\n{element['symbol']}\n{element['name']}\n{element['mass']}",
                        key=f"element_select_{number}",
                        use_container_width=True,
                    ):
                        st.session_state.pt_selected = number
                        st.rerun()

    # Category legend
    st.markdown("### Element Categories")

    legend_html = '<div class="pt-legend">'

    for label, background, border in LEGEND_ITEMS:
        legend_html += f"""
        <div class="pt-legend-item">
            <span class="pt-legend-color"
                style="background:{background};border:1px solid {border};">
            </span>
            {html.escape(label)}
        </div>
        """

    legend_html += "</div>"

    st.html(legend_html)


@st.fragment
def periodic_table_workspace() -> None:
    c_search, c_cat, c_state, c_pick, c_reset = st.columns(
        [2.2, 1.6, 1.1, 2.0, 0.8],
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

    with c_pick:
        labels = list(LABEL_TO_NUM.keys())
        current_label = NUM_TO_LABEL.get(
            int(st.session_state.pt_selected),
            labels[0],
        )

        picked = st.selectbox(
            "Inspect element",
            options=labels,
            index=labels.index(current_label),
            key="pt_selector_frag",
        )

        picked_num = LABEL_TO_NUM[picked]

        if picked_num != int(st.session_state.pt_selected):
            st.session_state.pt_selected = picked_num

            try:
                st.rerun(scope="fragment")
            except TypeError:
                st.rerun()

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
        matched_nums = set(ELEMENTS_BY_NUM.keys())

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
        if filtered_elements:
            matches = ", ".join(
                f"{element['number']} {element['symbol']}"
                for element in filtered_elements
            )
            st.caption(f"Matching elements: {matches}")
        else:
            st.caption("Matching elements: None")

    render_poster_chart(selected_num)

    st.divider()
    st.subheader("Element Information")

    selected = find_element(selected_num) or ELEMENTS_BY_NUM[selected_num]

    category = selected.get("category", "Unknown")
    background = CATEGORY_BG.get(category, DEFAULT_BG)
    border = CATEGORY_BORDER.get(category, DEFAULT_BORDER)
    name_color = _state_color(selected)
    shells_str = _shells_text(selected)

    left, right = st.columns([1, 2], vertical_alignment="top")

    with left:
        st.html(
            f'<div style="background:{background};'
            f"border:2px solid {border};"
            f"border-radius:10px;padding:20px;"
            f'text-align:center;color:#0f172a;">'
            f'<div style="font-size:12px;font-weight:700;">'
            f'ATOMIC NUMBER {selected["number"]}</div>'
            f'<div style="font-size:60px;font-weight:900;line-height:1.05;">'
            f'{html.escape(str(selected["symbol"]))}</div>'
            f'<div style="font-size:20px;font-weight:800;color:{name_color};">'
            f'{html.escape(str(selected["name"]))}</div>'
            f'<div style="font-size:13px;font-weight:600;margin-top:6px;">'
            f'{html.escape(str(selected["mass"]))} u</div>'
            f'<div style="font-size:12px;margin-top:6px;">'
            f"{html.escape(str(category))}</div>"
            "</div>"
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

        st.write(
            f'**Group:** {f"{group} ({cas_label})" if group else "f-block"}'
        )

        if shells_str:
            st.write(f"**Electrons per shell:** {shells_str}")

        if selected.get("state"):
            st.write(f'**Physical state:** {selected["state"]}')


periodic_table_workspace()

st.divider()
st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
