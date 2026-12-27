
"""
THE ENGINEER'S HUB
Periodic Table of Elements

RSC-inspired interactive periodic table.
"""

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
# PAGE CSS
# =========================================================

st.markdown("""
<style>

/* =========================================
   MAIN PAGE
========================================= */

.block-container {
    max-width: 100% !important;
    padding-top: 1rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
    padding-bottom: 2rem !important;
}

[data-testid="stHorizontalBlock"] {
    gap: 3px !important;
}

[data-testid="stVerticalBlock"] {
    gap: 5px;
}

/* =========================================
   PAGE HEADER
========================================= */

.pt-title {
    font-size: 30px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    margin-bottom: 2px;
}

.pt-description {
    color: #9baec1;
    font-size: 13px;
    margin-bottom: 18px;
}

.pt-section-title {
    font-size: 17px;
    font-weight: 750;
    color: #e8f0f8;
    margin-top: 18px;
    margin-bottom: 8px;
}

/* =========================================
   GROUP NUMBERS
========================================= */

.pt-group-label {
    text-align: center;
    color: #8193a8;
    font-size: 10px;
    font-weight: 700;
    padding: 3px 0;
}

/* =========================================
   PERIOD LABELS
========================================= */

.pt-period-label {
    color: #8193a8;
    font-size: 10px;
    font-weight: 700;
    text-align: center;
    padding-top: 30px;
}

/* =========================================
   ELEMENT BUTTONS
========================================= */

.st-key-pt-element-1 button,
.st-key-pt-element-2 button,
.st-key-pt-element-3 button,
.st-key-pt-element-4 button,
.st-key-pt-element-5 button,
.st-key-pt-element-6 button,
.st-key-pt-element-7 button,
.st-key-pt-element-8 button,
.st-key-pt-element-9 button,
.st-key-pt-element-10 button,
.st-key-pt-element-11 button,
.st-key-pt-element-12 button,
.st-key-pt-element-13 button,
.st-key-pt-element-14 button,
.st-key-pt-element-15 button,
.st-key-pt-element-16 button,
.st-key-pt-element-17 button,
.st-key-pt-element-18 button,
.st-key-pt-element-19 button,
.st-key-pt-element-20 button,
.st-key-pt-element-21 button,
.st-key-pt-element-22 button,
.st-key-pt-element-23 button,
.st-key-pt-element-24 button,
.st-key-pt-element-25 button,
.st-key-pt-element-26 button,
.st-key-pt-element-27 button,
.st-key-pt-element-28 button,
.st-key-pt-element-29 button,
.st-key-pt-element-30 button,
.st-key-pt-element-31 button,
.st-key-pt-element-32 button,
.st-key-pt-element-33 button,
.st-key-pt-element-34 button,
.st-key-pt-element-35 button,
.st-key-pt-element-36 button,
.st-key-pt-element-37 button,
.st-key-pt-element-38 button,
.st-key-pt-element-39 button,
.st-key-pt-element-40 button,
.st-key-pt-element-41 button,
.st-key-pt-element-42 button,
.st-key-pt-element-43 button,
.st-key-pt-element-44 button,
.st-key-pt-element-45 button,
.st-key-pt-element-46 button,
.st-key-pt-element-47 button,
.st-key-pt-element-48 button,
.st-key-pt-element-49 button,
.st-key-pt-element-50 button,
.st-key-pt-element-51 button,
.st-key-pt-element-52 button,
.st-key-pt-element-53 button,
.st-key-pt-element-54 button,
.st-key-pt-element-55 button,
.st-key-pt-element-56 button,
.st-key-pt-element-57 button,
.st-key-pt-element-58 button,
.st-key-pt-element-59 button,
.st-key-pt-element-60 button,
.st-key-pt-element-61 button,
.st-key-pt-element-62 button,
.st-key-pt-element-63 button,
.st-key-pt-element-64 button,
.st-key-pt-element-65 button,
.st-key-pt-element-66 button,
.st-key-pt-element-67 button,
.st-key-pt-element-68 button,
.st-key-pt-element-69 button,
.st-key-pt-element-70 button,
.st-key-pt-element-71 button,
.st-key-pt-element-72 button,
.st-key-pt-element-73 button,
.st-key-pt-element-74 button,
.st-key-pt-element-75 button,
.st-key-pt-element-76 button,
.st-key-pt-element-77 button,
.st-key-pt-element-78 button,
.st-key-pt-element-79 button,
.st-key-pt-element-80 button,
.st-key-pt-element-81 button,
.st-key-pt-element-82 button,
.st-key-pt-element-83 button,
.st-key-pt-element-84 button,
.st-key-pt-element-85 button,
.st-key-pt-element-86 button,
.st-key-pt-element-87 button,
.st-key-pt-element-88 button,
.st-key-pt-element-89 button,
.st-key-pt-element-90 button,
.st-key-pt-element-91 button,
.st-key-pt-element-92 button,
.st-key-pt-element-93 button,
.st-key-pt-element-94 button,
.st-key-pt-element-95 button,
.st-key-pt-element-96 button,
.st-key-pt-element-97 button,
.st-key-pt-element-98 button,
.st-key-pt-element-99 button,
.st-key-pt-element-100 button,
.st-key-pt-element-101 button,
.st-key-pt-element-102 button,
.st-key-pt-element-103 button,
.st-key-pt-element-104 button,
.st-key-pt-element-105 button,
.st-key-pt-element-106 button,
.st-key-pt-element-107 button,
.st-key-pt-element-108 button,
.st-key-pt-element-109 button,
.st-key-pt-element-110 button,
.st-key-pt-element-111 button,
.st-key-pt-element-112 button,
.st-key-pt-element-113 button,
.st-key-pt-element-114 button,
.st-key-pt-element-115 button,
.st-key-pt-element-116 button,
.st-key-pt-element-117 button,
.st-key-pt-element-118 button {
    min-height: 73px !important;
    height: 73px !important;
    padding: 3px 0 !important;
    border-radius: 5px !important;
    border: 1px solid rgba(255,255,255,0.24) !important;
    color: #ffffff !important;
    font-size: 10px !important;
    line-height: 1.15 !important;
    white-space: pre-line !important;
    transition: filter .15s ease, border .15s ease;
}

[data-testid="stButton"] button:hover {
    filter: brightness(1.18);
    border: 2px solid white !important;
}

[data-testid="stButton"] button p {
    font-size: 10px !important;
    font-weight: 600 !important;
    line-height: 1.2 !important;
    white-space: pre-line !important;
}

/* =========================================
   EMPTY TABLE SPACES
========================================= */

.pt-empty {
    height: 73px;
    width: 100%;
}

/* =========================================
   LEGEND
========================================= */

.pt-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 12px 18px;
    padding: 12px 0;
}

.pt-legend-item {
    display: flex;
    align-items: center;
    gap: 7px;
    color: #cbd5e1;
    font-size: 11px;
}

.pt-legend-color {
    height: 11px;
    width: 11px;
    border-radius: 3px;
}

/* =========================================
   ELEMENT INFORMATION
========================================= */

.pt-detail {
    border: 1px solid #34465b;
    border-radius: 12px;
    padding: 22px;
    background: linear-gradient(
        145deg,
        #192a3c,
        #101c2b
    );
}

.pt-detail-symbol {
    font-size: 76px;
    font-weight: 850;
    line-height: 1.1;
}

.pt-detail-name {
    font-size: 23px;
    font-weight: 750;
    color: white;
}

.pt-detail-number {
    font-size: 12px;
    color: #94a3b8;
    letter-spacing: 1px;
}

.pt-detail-category {
    display: inline-block;
    padding: 5px 11px;
    border-radius: 20px;
    color: white;
    font-size: 11px;
    margin-top: 12px;
}

.pt-property {
    background: #17283a;
    border: 1px solid #34465b;
    border-radius: 9px;
    padding: 12px;
    min-height: 75px;
}

.pt-property-label {
    font-size: 10px;
    color: #93a6ba;
}

.pt-property-value {
    color: white;
    font-size: 19px;
    font-weight: 750;
    margin-top: 5px;
}

/* =========================================
   MOBILE / SMALL SCREENS
========================================= */

@media (max-width: 900px) {

    .block-container {
        min-width: 1000px !important;
    }

}

</style>
""", unsafe_allow_html=True)


# =========================================================
# SESSION STATE
# =========================================================

if "pt_selected" not in st.session_state:
    st.session_state.pt_selected = 26

if "pt_search_query" not in st.session_state:
    st.session_state.pt_search_query = ""


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="pt-title">⚛️ Periodic Table</div>

<div class="pt-description">
Explore the chemical elements and discover their properties,
classifications, atomic structures and positions.
</div>
""", unsafe_allow_html=True)


# =========================================================
# SEARCH AND CONTROLS
# =========================================================

search_col, reset_col = st.columns([5, 1])

with search_col:

    search_query = st.text_input(
        "Search elements",
        placeholder="Enter element name, symbol or atomic number...",
        key="pt_search_query"
    )

with reset_col:

    st.write("")

    if st.button(
        "Reset",
        use_container_width=True
    ):
        st.session_state.pt_search_query = ""
        st.session_state.pt_selected = 26
        st.rerun()


# =========================================================
# FILTERS
# =========================================================

filter1, filter2, filter3, filter4 = st.columns(4)

with filter1:

    classification = st.selectbox(
        "Classification",
        ["All"] + list(CATEGORY_COLORS.keys()),
        key="pt_classification"
    )

with filter2:

    selected_block = st.selectbox(
        "Block",
        ["All", "s", "p", "d", "f"],
        key="pt_block"
    )

with filter3:

    selected_period = st.selectbox(
        "Period",
        ["All", "1", "2", "3", "4", "5", "6", "7",
         "Lanthanides", "Actinides"],
        key="pt_period"
    )

with filter4:

    selected_state = st.selectbox(
        "Physical State",
        ["All", "Solid", "Liquid", "Gas", "Unknown"],
        key="pt_state"
    )


# =========================================================
# ELEMENT FILTERING
# =========================================================

visible_elements = ELEMENTS.copy()

if search_query:

    matches = search_elements(search_query)

    match_numbers = {
        element["number"] for element in matches
    }

    visible_elements = [
        element for element in visible_elements
        if element["number"] in match_numbers
    ]


if classification != "All":

    visible_elements = [
        element for element in visible_elements
        if element["category"] == classification
    ]


if selected_block != "All":

    visible_elements = [
        element for element in visible_elements
        if element["block"] == selected_block
    ]


if selected_period != "All":

    if selected_period == "Lanthanides":
        visible_elements = [
            element for element in visible_elements
            if element["row"] == 8
        ]

    elif selected_period == "Actinides":
        visible_elements = [
            element for element in visible_elements
            if element["row"] == 9
        ]

    else:
        visible_elements = [
            element for element in visible_elements
            if element["period"] == int(selected_period)
        ]


if selected_state != "All":

    visible_elements = [
        element for element in visible_elements
        if element["state"] == selected_state
    ]


visible_numbers = {
    element["number"] for element in visible_elements
}


# =========================================================
# TABLE COLORS
# =========================================================

BLOCK_COLORS = {
    "s": "#5B91C7",
    "p": "#62A99C",
    "d": "#C6A45F",
    "f": "#AB84C5",
}

STATE_COLORS = {
    "Solid": "#7893AA",
    "Liquid": "#D98C68",
    "Gas": "#6FAEBA",
    "Unknown": "#9299A3",
}


def get_element_color(element):

    return element["color"]


# =========================================================
# TABLE DISPLAY
# =========================================================

st.markdown(
    '<div class="pt-section-title">PERIODIC TABLE OF ELEMENTS</div>',
    unsafe_allow_html=True
)

st.caption(
    f"Displaying {len(visible_numbers)} of 118 elements"
)


# =========================================================
# GROUP NUMBERS
# =========================================================

group_columns = st.columns(18, gap="small")

for group in range(1, 19):

    with group_columns[group - 1]:

        st.markdown(
            f'<div class="pt-group-label">{group}</div>',
            unsafe_allow_html=True
        )


# =========================================================
# TABLE COORDINATES
# =========================================================

MAIN_TABLE = {

    1: {
        1: 1,
        18: 2,
    },

    2: {
        1: 3,
        2: 4,
        13: 5,
        14: 6,
        15: 7,
        16: 8,
        17: 9,
        18: 10,
    },

    3: {
        1: 11,
        2: 12,
        13: 13,
        14: 14,
        15: 15,
        16: 16,
        17: 17,
        18: 18,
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
        1: 55,
        2: 56,
        3: 57,
        **{
            group: number
            for group, number in enumerate(
                range(72, 87), 4
            )
        }
    },

    7: {
        1: 87,
        2: 88,
        3: 89,
        **{
            group: number
            for group, number in enumerate(
                range(104, 119), 4
            )
        }
    },
}


# =========================================================
# ELEMENT CELL FUNCTION
# =========================================================

def render_empty_cell():

    st.markdown(
        '<div class="pt-empty"></div>',
        unsafe_allow_html=True
    )


def render_element(number):

    element = ELEMENTS[number - 1]

    color = get_element_color(element)

    selected = (
        st.session_state.pt_selected == number
    )

    # Change color depending on selected view.

    if view_mode == "Classification":
        color = element["color"]

    elif view_mode == "Block":
        color = BLOCK_COLORS[element["block"]]

    elif view_mode == "Physical State":
        color = STATE_COLORS[element["state"]]

    elif view_mode == "Atomic Number":
        color = "#527FA6"

    # Filtered elements remain in their correct positions,
    # but are displayed with reduced emphasis.

    if number not in visible_numbers:
        color = "#263444"

    border = (
        "3px solid #FFFFFF"
        if selected
        else "1px solid rgba(255,255,255,0.24)"
    )

    # Streamlit container key creates a stable CSS selector.

    with st.container(key=f"pt-element-{number}"):

        st.markdown(
            f"""
            <style>
            .st-key-pt-element-{number} button {{
                background: {color} !important;
                border: {border} !important;
                opacity: {1 if number in visible_numbers else 0.35};
            }}
            </style>
            """,
            unsafe_allow_html=True
        )

        label = (
            f"{element['number']}\n"
            f"{element['symbol']}\n"
            f"{element['name']}"
        )

        if st.button(
            label,
            key=f"pt_select_{number}",
            use_container_width=True,
            disabled=number not in visible_numbers,
            help=(
                f"{element['name']} | "
                f"{element['category']} | "
                f"Atomic mass: {element['mass']}"
            )
        ):

            st.session_state.pt_selected = number
            st.rerun()


# =========================================================
# MAIN PERIODIC TABLE
# =========================================================

for period in range(1, 8):

    columns = st.columns(18, gap="small")

    for group in range(1, 19):

        with columns[group - 1]:

            number = MAIN_TABLE[period].get(group)

            if number is None:
                render_empty_cell()

            else:
                render_element(number)


# =========================================================
# LANTHANIDES
# =========================================================

st.markdown(
    '<div class="pt-section-title">LANTHANIDES</div>',
    unsafe_allow_html=True
)

lanthanide_columns = st.columns(18, gap="small")

for column in range(1, 19):

    with lanthanide_columns[column - 1]:

        if 4 <= column <= 17:

            number = 58 + column - 4
            render_element(number)

        else:
            render_empty_cell()


# =========================================================
# ACTINIDES
# =========================================================

st.markdown(
    '<div class="pt-section-title">ACTINIDES</div>',
    unsafe_allow_html=True
)

actinide_columns = st.columns(18, gap="small")

for column in range(1, 19):

    with actinide_columns[column - 1]:

        if 4 <= column <= 17:

            number = 90 + column - 4
            render_element(number)

        else:
            render_empty_cell()


# =========================================================
# VIEW MODE
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="pt-section-title">TABLE DISPLAY OPTIONS</div>',
    unsafe_allow_html=True
)

view_mode = st.radio(
    "Choose element display mode",
    [
        "Classification",
        "Block",
        "Physical State",
        "Atomic Number",
    ],
    horizontal=True,
    key="pt_view_mode",
    label_visibility="collapsed"
)

# The selected mode controls cell colors on the next rerun.
# Refresh when changing the display mode.


# =========================================================
# CLASSIFICATION LEGEND
# =========================================================

st.markdown("---")

st.markdown(
    '<div class="pt-section-title">CLASSIFICATION LEGEND</div>',
    unsafe_allow_html=True
)

legend_columns = st.columns(4)

legend_items = list(CATEGORY_COLORS.items())

for index, (category, color) in enumerate(legend_items):

    with legend_columns[index % 4]:

        st.markdown(
            f"""
            <div style="
                display:flex;
                align-items:center;
                gap:8px;
                margin:7px 0;
                font-size:11px;
                color:#CBD5E1;
            ">
                <span style="
                    width:12px;
                    height:12px;
                    border-radius:3px;
                    background:{color};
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

st.markdown(
    '<div class="pt-section-title">ELEMENT INFORMATION</div>',
    unsafe_allow_html=True
)


selected_element = find_element(
    st.session_state.pt_selected
)


if selected_element:

    element = selected_element

    color = element["color"]

    left, right = st.columns([1, 2])

    # =====================================
    # ELEMENT CARD
    # =====================================

    with left:

        st.markdown(
            f"""
            <div class="pt-detail"
                 style="border-top:5px solid {color};">

                <div class="pt-detail-number">
                    ATOMIC NUMBER {element['number']}
                </div>

                <div class="pt-detail-symbol"
                     style="color:{color};">
                    {element['symbol']}
                </div>

                <div class="pt-detail-name">
                    {element['name']}
                </div>

                <div class="pt-detail-category"
                     style="background:{color};">
                    {element['category']}
                </div>

                <hr style="border-color:#34465b;">

                <div style="
                    color:#94a3b8;
                    font-size:11px;
                ">
                    RELATIVE ATOMIC MASS
                </div>

                <div style="
                    color:white;
                    font-size:25px;
                    font-weight:800;
                    margin-top:5px;
                ">
                    {element['mass']}
                </div>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.link_button(
            "Official RSC Element Page ↗",
            f"https://periodic-table.rsc.org/element/{element['number']}",
            use_container_width=True
        )

    # =====================================
    # ELEMENT PROPERTIES
    # =====================================

    with right:

        st.markdown("#### Atomic Properties")

        properties = [
            ("Atomic Number", element["number"]),
            ("Symbol", element["symbol"]),
            ("Atomic Mass", element["mass"]),
            ("Group", element["group"]),
            ("Period", element["period"]),
            ("Block", element["block"].upper()),
            ("Classification", element["category"]),
            ("Physical State", element["state"]),
        ]

        for start in range(0, len(properties), 4):

            property_columns = st.columns(4)

            for index, (label, value) in enumerate(
                properties[start:start + 4]
            ):

                with property_columns[index]:

                    st.markdown(
                        f"""
                        <div class="pt-property">
                            <div class="pt-property-label">
                                {label}
                            </div>

                            <div class="pt-property-value">
                                {value}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

        st.write("")

        st.markdown("#### Element Classification")

        st.markdown(
            f"""
            <div style="
                background:#17283a;
                border:1px solid #34465b;
                border-radius:9px;
                padding:13px;
                color:#d5e2ef;
                font-size:13px;
            ">
                <span style="
                    display:inline-block;
                    width:10px;
                    height:10px;
                    background:{color};
                    border-radius:3px;
                    margin-right:8px;
                "></span>

                {element['category']}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.caption(
            "The local database currently contains the basic "
            "element information. For detailed scientific "
            "properties, use the official RSC reference."
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px;
        color:#718096;
        font-size:11px;
    ">
        ⚛️ THE ENGINEER'S HUB

        <br>

        PERIODIC TABLE OF ELEMENTS

        <br>

        118 ELEMENTS · INTERACTIVE CHEMISTRY REFERENCE
    </div>
    """,
    unsafe_allow_html=True
)
