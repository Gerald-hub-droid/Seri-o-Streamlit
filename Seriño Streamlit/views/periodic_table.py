
import streamlit as st

from core.ui import setup_page
from core.element_data import (
    ELEMENTS,
    CATEGORY_COLORS,
    find_element,
    search_elements,
)


# =========================================================
# PAGE SETUP
# =========================================================

setup_page(
    "periodic_table",
    "Periodic Table of Elements",
    "Explore all 118 chemical elements and their properties.",
    "⚛️",
)


# =========================================================
# PAGE STYLE
# =========================================================

st.markdown("""
<style>
/* Main container */
.block-container {
    max-width: 100% !important;
    padding-top: 1.2rem !important;
    padding-left: 1.2rem !important;
    padding-right: 1.2rem !important;
}

/* Element cells */
div[data-testid="stHorizontalBlock"] {
    gap: 3px !important;
}

.element-cell button {
    min-height: 83px !important;
    height: 83px !important;
    padding: 3px 1px !important;
    border-radius: 7px !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
    background: #172536 !important;
    color: white !important;
    font-size: 11px !important;
    line-height: 1.15 !important;
    transition: all .15s ease;
}

.element-cell button:hover {
    border: 2px solid white !important;
    background: #263c54 !important;
    transform: translateY(-2px);
}

.element-cell button:focus {
    border: 2px solid #38bdf8 !important;
    color: white !important;
}

.element-cell button p {
    font-size: 11px !important;
}

/* Selected element */
.selected-element {
    border: 2px solid #38bdf8 !important;
}

/* Headings */
.pt-heading {
    color: white;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 3px;
}

.pt-subtitle {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Element detail */
.element-detail {
    border: 1px solid #334155;
    background: linear-gradient(135deg, #172536, #0d1726);
    padding: 22px;
    border-radius: 14px;
    margin-top: 15px;
}

.element-symbol {
    font-size: 70px;
    font-weight: 800;
    line-height: 1;
    margin: 12px 0;
}

.element-name {
    font-size: 23px;
    font-weight: 750;
    color: white;
}

.element-number {
    font-size: 14px;
    color: #94a3b8;
}

.element-category {
    font-size: 12px;
    padding: 5px 10px;
    border-radius: 20px;
    display: inline-block;
    color: #fff;
    margin-top: 8px;
}

.pt-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 9px 15px;
    padding: 15px 0;
}

.pt-legend-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 11px;
    color: #cbd5e1;
}

.pt-dot {
    width: 10px;
    height: 10px;
    border-radius: 3px;
    display: inline-block;
}

.pt-section {
    font-size: 15px;
    color: #cbd5e1;
    font-weight: 700;
    margin: 15px 0 7px 0;
}

.pt-stat {
    background: #172536;
    border: 1px solid #334155;
    border-radius: 10px;
    padding: 12px;
    min-height: 75px;
}

.pt-stat-label {
    color: #94a3b8;
    font-size: 11px;
}

.pt-stat-value {
    color: white;
    font-size: 19px;
    font-weight: 750;
}

@media (max-width: 900px) {
    .block-container {
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "pt_selected_element" not in st.session_state:
    st.session_state.pt_selected_element = 26

if "pt_search" not in st.session_state:
    st.session_state.pt_search = ""


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="pt-heading">⚛️ Periodic Table</div>
<div class="pt-subtitle">
    Explore the elements, discover their classifications,
    and examine their atomic information.
</div>
""", unsafe_allow_html=True)


# =========================================================
# ELEMENT LOOKUP
# =========================================================

left, right = st.columns([3, 1])

with left:
    search = st.text_input(
        "Search elements",
        placeholder="Search by name, symbol, or atomic number...",
        key="pt_search"
    )

with right:
    view_mode = st.selectbox(
        "Table view",
        [
            "Classification",
            "Block",
            "Physical State",
            "Atomic Number"
        ]
    )


# =========================================================
# FILTERS
# =========================================================

filter_col1, filter_col2, filter_col3 = st.columns(3)

with filter_col1:
    category_filter = st.selectbox(
        "Classification",
        ["All classifications"] + list(CATEGORY_COLORS.keys())
    )

with filter_col2:
    block_filter = st.selectbox(
        "Block",
        ["All blocks", "s", "p", "d", "f"]
    )

with filter_col3:
    state_filter = st.selectbox(
        "Physical state at 20°C",
        ["All states", "Solid", "Liquid", "Gas", "Unknown"]
    )


# =========================================================
# ELEMENT FILTERING
# =========================================================

visible_elements = ELEMENTS.copy()

if search:
    visible_numbers = {
        element["number"]
        for element in search_elements(search)
    }
    visible_elements = [
        e for e in visible_elements
        if e["number"] in visible_numbers
    ]

if category_filter != "All classifications":
    visible_elements = [
        e for e in visible_elements
        if e["category"] == category_filter
    ]

if block_filter != "All blocks":
    visible_elements = [
        e for e in visible_elements
        if e["block"] == block_filter
    ]

if state_filter != "All states":
    visible_elements = [
        e for e in visible_elements
        if e["state"] == state_filter
    ]

visible_numbers = {
    element["number"] for element in visible_elements
}


# =========================================================
# TABLE VIEW COLORS
# =========================================================

BLOCK_COLORS = {
    "s": "#4285c5",
    "p": "#38a69a",
    "d": "#d6a84f",
    "f": "#bd83d8",
}

STATE_COLORS = {
    "Solid": "#64748b",
    "Liquid": "#e76f51",
    "Gas": "#38a6c9",
    "Unknown": "#8b83a8",
}


def get_cell_color(element):
    if view_mode == "Classification":
        return CATEGORY_COLORS[element["category"]]

    if view_mode == "Block":
        return BLOCK_COLORS[element["block"]]

    if view_mode == "Physical State":
        return STATE_COLORS[element["state"]]

    return "#334155"


def get_cell_text(element):
    return (
        f"{element['number']}\\n"
        f"{element['symbol']}\\n"
        f"{element['name'][:9]}"
    )


# =========================================================
# PERIODIC TABLE GRID
# =========================================================

st.markdown(
    '<div class="pt-section">ELEMENTS</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Showing {len(visible_elements)} of 118 elements. "
    "Select an element to view its information."
)


# Main periodic table positions.
# Each row has exactly 18 groups.

TABLE_ROWS = {
    1: {1: 1, 18: 2},

    2: {
        1: 3, 2: 4,
        13: 5, 14: 6, 15: 7,
        16: 8, 17: 9, 18: 10
    },

    3: {
        1: 11, 2: 12,
        13: 13, 14: 14, 15: 15,
        16: 16, 17: 17, 18: 18
    },

    4: {
        group: number
        for group, number in enumerate(range(19, 37), 1)
    },

    5: {
        group: number
        for group, number in enumerate(range(37, 55), 1)
    },

    6: {
        1: 55, 2: 56, 3: 57,
        **{
            group: number
            for group, number in enumerate(range(72, 87), 4)
        }
    },

    7: {
        1: 87, 2: 88, 3: 89,
        **{
            group: number
            for group, number in enumerate(range(104, 119), 4)
        }
    }
}


def render_period_row(period, positions):

    columns = st.columns(18, gap="small")

    for group in range(1, 19):

        with columns[group - 1]:

            number = positions.get(group)

            if number is None:
                st.markdown(
                    "<div style='height:83px;'></div>",
                    unsafe_allow_html=True
                )
                continue

            element = ELEMENTS[number - 1]

            if number not in visible_numbers:
                st.markdown(
                    "<div style='height:83px;'></div>",
                    unsafe_allow_html=True
                )
                continue

            color = get_cell_color(element)

            selected = (
                st.session_state.pt_selected_element == number
            )

            label = (
                f"{number}\n"
                f"{element['symbol']}\n"
                f"{element['name'][:9]}"
            )

            st.markdown(
                f"""
                <style>
                div[data-testid="stVerticalBlock"]:has(
                    button[key="pt_{number}"]
                ) {{
                    border-radius: 8px;
                }}
                </style>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <style>
                div.element-{number} + div button {{
                    background: {color} !important;
                    border: {"2px solid white" if selected else "1px solid rgba(255,255,255,.3)"} !important;
                    color: white !important;
                    border-radius: 7px !important;
                    min-height: 83px !important;
                    height: 83px !important;
                    font-size: 11px !important;
                    font-weight: 700 !important;
                    white-space: pre-line !important;
                    padding: 2px !important;
                }}
                </style>
                <div class="element-{number}"></div>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                label,
                key=f"pt_{number}",
                use_container_width=True,
                help=f"{element['name']} — {element['category']}"
            ):
                st.session_state.pt_selected_element = number
                st.rerun()


for period in range(1, 8):
    render_period_row(period, TABLE_ROWS[period])


# =========================================================
# LANTHANIDES AND ACTINIDES
# =========================================================

st.markdown(
    '<div class="pt-section">LANTHANIDES</div>',
    unsafe_allow_html=True
)

lanthanide_columns = st.columns(18, gap="small")

for index in range(18):
    with lanthanide_columns[index]:

        if index == 0:
            st.markdown(
                "<div style='height:83px;'></div>",
                unsafe_allow_html=True
            )
        elif index == 1:
            st.markdown(
                "<div style='height:83px;'></div>",
                unsafe_allow_html=True
            )
        elif index == 2:
            st.markdown(
                "<div style='height:83px;'></div>",
                unsafe_allow_html=True
            )
        elif index >= 3 and index <= 16:

            number = 58 + (index - 3)
            element = ELEMENTS[number - 1]

            if number in visible_numbers:

                color = get_cell_color(element)

                st.markdown(
                    f"""
                    <style>
                    div.element-f-{number} + div button {{
                        background: {color} !important;
                        color: white !important;
                        border: 1px solid rgba(255,255,255,.3) !important;
                        border-radius: 7px !important;
                        min-height: 83px !important;
                        height: 83px !important;
                        font-size: 11px !important;
                        font-weight: 700 !important;
                        white-space: pre-line !important;
                    }}
                    </style>
                    <div class="element-f-{number}"></div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    f"{number}\n{element['symbol']}\n{element['name'][:9]}",
                    key=f"pt_{number}",
                    use_container_width=True
                ):
                    st.session_state.pt_selected_element = number
                    st.rerun()
            else:
                st.markdown(
                    "<div style='height:83px;'></div>",
                    unsafe_allow_html=True
                )

        else:
            st.markdown(
                "<div style='height:83px;'></div>",
                unsafe_allow_html=True
            )


st.markdown(
    '<div class="pt-section">ACTINIDES</div>',
    unsafe_allow_html=True
)

actinide_columns = st.columns(18, gap="small")

for index in range(18):
    with actinide_columns[index]:

        if index < 3 or index > 16:
            st.markdown(
                "<div style='height:83px;'></div>",
                unsafe_allow_html=True
            )

        else:
            number = 90 + (index - 3)
            element = ELEMENTS[number - 1]

            if number in visible_numbers:

                color = get_cell_color(element)

                st.markdown(
                    f"""
                    <style>
                    div.element-a-{number} + div button {{
                        background: {color} !important;
                        color: white !important;
                        border: 1px solid rgba(255,255,255,.3) !important;
                        border-radius: 7px !important;
                        min-height: 83px !important;
                        height: 83px !important;
                        font-size: 11px !important;
                        font-weight: 700 !important;
                        white-space: pre-line !important;
                    }}
                    </style>
                    <div class="element-a-{number}"></div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    f"{number}\n{element['symbol']}\n{element['name'][:9]}",
                    key=f"pt_{number}",
                    use_container_width=True
                ):
                    st.session_state.pt_selected_element = number
                    st.rerun()
            else:
                st.markdown(
                    "<div style='height:83px;'></div>",
                    unsafe_allow_html=True
                )


# =========================================================
# LEGEND
# =========================================================

st.markdown("---")
st.markdown("### Element Classification")

legend_items = list(CATEGORY_COLORS.items())

legend_columns = st.columns(5)

for index, (category, color) in enumerate(legend_items):

    with legend_columns[index % 5]:
        st.markdown(
            f"""
            <div style="
                display:flex;
                align-items:center;
                gap:8px;
                margin:6px 0;
                color:#cbd5e1;
                font-size:12px;
            ">
                <span style="
                    width:12px;
                    height:12px;
                    border-radius:3px;
                    background:{color};
                    display:inline-block;
                "></span>
                {category}
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# SELECTED ELEMENT
# =========================================================

st.markdown("---")
st.markdown("## Element Explorer")

selected = find_element(
    st.session_state.pt_selected_element
)

if selected:

    color = CATEGORY_COLORS[selected["category"]]

    detail_left, detail_right = st.columns([1, 2])

    with detail_left:

        st.markdown(
            f"""
            <div class="element-detail"
                 style="text-align:center; border-top:5px solid {color};">

                <div class="element-number">
                    ATOMIC NUMBER {selected['number']}
                </div>

                <div class="element-symbol" style="color:{color};">
                    {selected['symbol']}
                </div>

                <div class="element-name">
                    {selected['name']}
                </div>

                <div class="element-category"
                     style="background:{color};">
                    {selected['category']}
                </div>

                <hr style="border-color:#334155;">

                <div style="font-size:13px;color:#94a3b8;">
                    Relative Atomic Mass
                </div>

                <div style="font-size:25px;color:white;font-weight:800;">
                    {selected['mass']}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"[View official RSC element page](https://periodic-table.rsc.org/element/{selected['number']})"
        )

    with detail_right:

        st.markdown("### Atomic Information")

        info1, info2, info3 = st.columns(3)

        with info1:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Atomic Number</div>
                    <div class="pt-stat-value">{selected['number']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with info2:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Period</div>
                    <div class="pt-stat-value">{selected['period']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with info3:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Group</div>
                    <div class="pt-stat-value">
                        {selected['group'] if selected['group'] else '—'}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        info4, info5, info6 = st.columns(3)

        with info4:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Block</div>
                    <div class="pt-stat-value">{selected['block'].upper()}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with info5:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Physical State</div>
                    <div class="pt-stat-value">{selected['state']}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with info6:
            st.markdown(
                f"""
                <div class="pt-stat">
                    <div class="pt-stat-label">Atomic Mass</div>
                    <div class="pt-stat-value" style="font-size:16px;">
                        {selected['mass']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("### Element Classification")

        st.write(selected["category"])

        st.markdown("### Electron Configuration")

        st.caption(
            "For detailed electron configuration, melting point, "
            "boiling point, density, isotopes, history, and uses, "
            "visit the official RSC element reference."
        )

        st.link_button(
            "Explore Full Element Properties ↗",
            f"https://periodic-table.rsc.org/element/{selected['number']}",
            use_container_width=True
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748b;
        font-size:11px;
        padding:12px;
    ">
        THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS<br>
        118 Chemical Elements · Interactive Element Explorer
    </div>
    """,
    unsafe_allow_html=True
)
