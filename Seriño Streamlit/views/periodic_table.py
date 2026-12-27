
import streamlit as st
import streamlit.components.v1 as components

from core.ui import setup_page
from core.element_data import ELEMENTS, find_element, search_elements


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
# CATEGORY COLORS
# =========================================================

CATEGORY_COLORS = {
    "Alkali metal": "#E76F51",
    "Alkaline earth metal": "#E9A23B",
    "Transition metal": "#D6B84C",
    "Post-transition metal": "#6DA9D8",
    "Metalloid": "#5BB89A",
    "Nonmetal": "#58A6A6",
    "Halogen": "#8C83D8",
    "Noble gas": "#BD83D8",
    "Lanthanide": "#D982A6",
    "Actinide": "#BD7795",
    "Unknown": "#64748B",
}


# =========================================================
# ELEMENT CARD
# =========================================================

def element_card(element):

    number, symbol, name, mass, category, group, period = element

    color = CATEGORY_COLORS.get(category, "#64748B")

    return f"""
    <div class="element-card"
         style="--element-color:{color};"
         title="{name} | {category} | Atomic mass: {mass}">

        <div class="atomic-number">{number}</div>

        <div class="element-symbol">{symbol}</div>

        <div class="element-name">{name}</div>

        <div class="atomic-mass">{mass:g}</div>

    </div>
    """


# =========================================================
# PREPARE MAIN TABLE
# =========================================================

MAIN_GRID = {}

for element in ELEMENTS:

    number, symbol, name, mass, category, group, period = element

    if group is not None and period <= 7:
        MAIN_GRID[(period, group)] = element


def create_main_table():

    html = ""

    for period in range(1, 8):

        for group in range(1, 19):

            element = MAIN_GRID.get((period, group))

            if element:
                html += element_card(element)

            else:
                html += '<div class="empty-cell"></div>'

    return html


# =========================================================
# LANTHANIDES AND ACTINIDES
# =========================================================

LANTHANIDES = [
    element for element in ELEMENTS
    if element[5] == 8
]

ACTINIDES = [
    element for element in ELEMENTS
    if element[5] == 9
]


def create_f_block(elements, label):

    html = f'<div class="f-label">{label}</div>'

    for element in elements:
        html += element_card(element)

    html += '<div class="empty-cell"></div>'

    return html


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown("""
<div class="pt-header">

    <div class="pt-eyebrow">THE ENGINEER'S HUB · CHEMISTRY</div>

    <h1>Periodic Table of Elements</h1>

    <p>
        Explore the building blocks of matter.
        Discover the 118 known chemical elements.
    </p>

</div>
""", unsafe_allow_html=True)


# =========================================================
# SEARCH
# =========================================================

search = st.text_input(
    "Search elements",
    placeholder="Enter element name, symbol, or atomic number...",
    key="pt_search"
)

if search:

    results = search_elements(search)

    if results:

        st.markdown("### Search Results")

        columns = st.columns(min(len(results), 4))

        for index, element in enumerate(results[:8]):

            number, symbol, name, mass, category, group, period = element

            with columns[index % len(columns)]:

                st.markdown(
                    f"""
                    **{symbol} — {name}**

                    Atomic number: {number}

                    Atomic mass: {mass}

                    Category: {category}
                    """
                )

    else:

        st.warning("No matching element found.")


# =========================================================
# ELEMENT INFORMATION
# =========================================================

st.markdown("### Explore an Element")

element_options = [
    f"{e[0]} — {e[1]} — {e[2]}"
    for e in ELEMENTS
]

selected = st.selectbox(
    "Choose an element",
    element_options,
    key="pt_element_select"
)

selected_number = int(selected.split(" — ")[0])

selected_element = find_element(selected_number)

if selected_element:

    number, symbol, name, mass, category, group, period = selected_element

    color = CATEGORY_COLORS.get(category, "#64748B")

    st.markdown(
        f"""
        <div class="element-detail"
             style="--element-color:{color};">

            <div class="detail-number">
                ATOMIC NUMBER {number}
            </div>

            <div class="detail-symbol">{symbol}</div>

            <div class="detail-name">{name}</div>

            <div class="detail-category">{category}</div>

            <div class="detail-mass">
                Atomic mass: {mass} u
            </div>

            <div class="detail-position">
                Group: {group if group else "f-block"}
                &nbsp; · &nbsp;
                Period: {period}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# PERIODIC TABLE
# =========================================================

st.markdown("### The Periodic Table")

main_table = create_main_table()

lanthanide_row = create_f_block(
    LANTHANIDES,
    "Lanthanides"
)

actinide_row = create_f_block(
    ACTINIDES,
    "Actinides"
)


# =========================================================
# LEGEND
# =========================================================

legend = ""

for category, color in CATEGORY_COLORS.items():

    legend += f"""
    <div class="legend-item">
        <span class="legend-color"
              style="background:{color};"></span>
        <span>{category}</span>
    </div>
    """


# =========================================================
# STYLING
# =========================================================

html = f"""
<!DOCTYPE html>
<html>
<head>

<meta charset="UTF-8">

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    padding: 0;
    background: transparent;
    font-family: Arial, sans-serif;
    color: #f1f5f9;
}}

.periodic-container {{
    width: 100%;
    overflow-x: auto;
    overflow-y: visible;
    padding: 8px 2px 16px;
}}

.periodic-grid {{
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
    min-width: 930px;
    width: 100%;
}}

.element-card {{
    position: relative;
    min-width: 0;
    height: 82px;
    padding: 5px 3px;
    border: 1px solid var(--element-color);
    border-radius: 5px;
    background: color-mix(
        in srgb,
        var(--element-color) 17%,
        #111827
    );
    box-shadow: inset 0 3px 0 var(--element-color);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    align-items: center;
    text-align: center;
    transition: .18s ease;
}}

.element-card:hover {{
    transform: translateY(-3px);
    background: color-mix(
        in srgb,
        var(--element-color) 34%,
        #111827
    );
    box-shadow: 0 4px 12px #0005;
}}

.atomic-number {{
    width: 100%;
    text-align: left;
    font-size: 9px;
    color: #cbd5e1;
}}

.element-symbol {{
    font-size: clamp(15px, 1.5vw, 23px);
    font-weight: 800;
    line-height: 1;
    color: white;
}}

.element-name {{
    font-size: clamp(6px, .65vw, 9px);
    color: #e2e8f0;
    overflow-wrap: anywhere;
    line-height: 1.05;
}}

.atomic-mass {{
    font-size: 8px;
    color: #cbd5e1;
}}

.empty-cell {{
    height: 82px;
}}

.f-block {{
    margin-top: 12px;
    min-width: 930px;
}}

.f-row {{
    display: grid;
    grid-template-columns: repeat(18, minmax(0, 1fr));
    gap: 5px;
    margin-bottom: 6px;
}}

.f-label {{
    grid-column: span 2;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    text-align: right;
    padding-right: 8px;
    color: #cbd5e1;
    font-size: 10px;
    font-weight: bold;
}}

.legend {{
    display: flex;
    flex-wrap: wrap;
    gap: 10px 16px;
    margin-top: 18px;
    padding: 14px;
    border: 1px solid #334155;
    border-radius: 8px;
    background: #111827;
}}

.legend-item {{
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 10px;
    color: #cbd5e1;
}}

.legend-color {{
    width: 10px;
    height: 10px;
    border-radius: 2px;
}}

@media(max-width: 700px) {{

    .periodic-grid,
    .f-row {{
        min-width: 930px;
    }}

}}

</style>

</head>

<body>

<div class="periodic-container">

    <div class="periodic-grid">
        {main_table}
    </div>

    <div class="f-block">

        <div class="f-row">
            {lanthanide_row}
        </div>

        <div class="f-row">
            {actinide_row}
        </div>

    </div>

    <div class="legend">
        {legend}
    </div>

</div>

</body>
</html>
"""


# =========================================================
# DISPLAY
# =========================================================

components.html(
    html,
    height=790,
    scrolling=False
)


st.caption(
    "The Engineer's Hub · Periodic Table Reference · 118 Elements"
)
