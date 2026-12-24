"""Basic Periodic Table of Elements."""

import html
import streamlit as st

from core.element_data import ELEMENTS
from core.ui import setup_page


# ============================================================
# PAGE SETUP
# ============================================================

setup_page(
    'periodic_table',
    'Periodic Table of Elements',
    'A simple reference to all 118 chemical elements.',
    '⚛️',
)


# ============================================================
# CATEGORY COLORS
# ============================================================

CATEGORY_COLORS = {
    'Alkali metal': '#E57373',
    'Alkaline earth metal': '#FFB74D',
    'Transition metal': '#FFD54F',
    'Post-transition metal': '#64B5F6',
    'Metalloid': '#4DB6AC',
    'Nonmetal': '#81C784',
    'Halogen': '#9575CD',
    'Noble gas': '#BA68C8',
    'Lanthanide': '#F06292',
    'Actinide': '#EC407A',
}

DEFAULT_COLOR = '#90A4AE'


# ============================================================
# PERIODIC TABLE HTML
# ============================================================

def render_periodic_table():

    tiles = []

    for element in ELEMENTS:

        number = element['number']
        symbol = html.escape(str(element['symbol']))
        name = html.escape(str(element['name']))
        mass = html.escape(str(element['mass']))

        category = element.get('category', 'Unknown')
        color = CATEGORY_COLORS.get(category, DEFAULT_COLOR)

        # Use the original dataset's row and column positions.
        row = element.get('row', element.get('period', 1))
        column = element.get('column', 1)

        tiles.append(
            f"""
            <div class="element"
                 style="
                    grid-column: {column};
                    grid-row: {row};
                    background: {color}22;
                    border-color: {color};
                 ">

                <span class="atomic-number">{number}</span>

                <span class="symbol" style="color:{color};">
                    {symbol}
                </span>

                <span class="element-name">{name}</span>

                <span class="atomic-mass">{mass}</span>

            </div>
            """
        )

table_html = """
<style>
    .periodic-wrapper {
        width: 100%;
        overflow-x: auto;
    }

    .periodic-table {
        display: grid;
        grid-template-columns: 32px repeat(18, minmax(0, 1fr));
        grid-template-rows: 25px repeat(9, 105px);
        gap: 5px;
        width: 100%;
        min-width: 850px;
        box-sizing: border-box;
    }

    .axis-label {
        display: flex;
        align-items: center;
        justify-content: center;
        color: #AEB9C8;
        font-size: 12px;
        font-weight: 700;
    }

    .element {
        border: 1px solid;
        border-radius: 7px;
        padding: 5px 3px;
        min-width: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: space-between;
        text-align: center;
        box-sizing: border-box;
        overflow: hidden;
    }

    .atomic-number {
        align-self: flex-start;
        font-size: 10px;
        color: #AEB9C8;
    }

    .symbol {
        font-size: clamp(15px, 1.6vw, 23px);
        font-weight: 800;
        line-height: 1;
    }

    .element-name {
        font-size: clamp(7px, 0.7vw, 10px);
        color: var(--text-color);
        overflow-wrap: anywhere;
    }

    .atomic-mass {
        font-size: 9px;
        color: #AEB9C8;
    }

    .periodic-legend {
        display: flex;
        flex-wrap: wrap;
        gap: 12px 18px;
        margin-top: 18px;
        padding: 15px;
        border-top: 1px solid #66708555;
    }

    .legend-item {
        display: flex;
        align-items: center;
        gap: 7px;
        font-size: 12px;
        color: var(--text-color);
    }

    .legend-color {
        width: 11px;
        height: 11px;
        border-radius: 3px;
        flex-shrink: 0;
    }

    @media (max-width: 900px) {
        .periodic-table {
            grid-template-rows: 22px repeat(9, 75px);
            gap: 3px;
        }

        .element {
            padding: 3px 1px;
        }

        .element-name {
            display: none;
        }

        .atomic-mass {
            font-size: 7px;
        }
    }
</style>

<div class="periodic-wrapper">
<div class="periodic-table">

    <div class="axis-label" style="grid-column:1;grid-row:1;">
        P
    </div>
"""

# Group labels: 1–18
for group in range(1, 19):
    table_html += f"""
    <div class="axis-label"
         style="grid-column:{group + 1};grid-row:1;">
        {group}
    </div>
    """

# Period labels: 1–7
for period in range(1, 8):
    table_html += f"""
    <div class="axis-label"
         style="grid-column:1;grid-row:{period + 1};">
        {period}
    </div>
    """

# Shift element columns to accommodate the period labels.
for element in ELEMENTS:
    number = element['number']
    symbol = html.escape(str(element['symbol']))
    name = html.escape(str(element['name']))
    mass = html.escape(str(element['mass']))

    category = element.get('category', 'Unknown')
    color = CATEGORY_COLORS.get(category, DEFAULT_COLOR)

    row = element.get('row', element.get('period', 1))
    column = element.get('column', 1)

    table_html += f"""
    <div class="element"
         style="
            grid-column:{column + 1};
            grid-row:{row + 1};
            background:{color}22;
            border-color:{color};
         ">
        <span class="atomic-number">{number}</span>
        <span class="symbol" style="color:{color};">{symbol}</span>
        <span class="element-name">{name}</span>
        <span class="atomic-mass">{mass}</span>
    </div>
    """

table_html += """
</div>
</div>

<div class="periodic-legend">
"""

for category, color in CATEGORY_COLORS.items():
    table_html += f"""
    <div class="legend-item">
        <span class="legend-color" style="background:{color};"></span>
        {html.escape(category)}
    </div>
    """

table_html += "</div>"

st.html(table_html)


# ============================================================
# PAGE CONTENT
# ============================================================

st.subheader('Periodic Table')

st.caption(
    '118 elements · 18 groups · 7 periods'
)

render_periodic_table()


# ============================================================
# ELEMENT INFORMATION
# ============================================================

st.divider()

st.subheader('Element Information')

element_options = {
    f"{element['number']} — {element['name']} ({element['symbol']})":
    element
    for element in ELEMENTS
}

selected_label = st.selectbox(
    'Select an element',
    options=list(element_options.keys()),
    index=25 if len(ELEMENTS) > 25 else 0,
    key='basic_pt_element',
)

selected = element_options[selected_label]

color = CATEGORY_COLORS.get(
    selected.get('category', 'Unknown'),
    DEFAULT_COLOR,
)

left, right = st.columns([1, 2])

with left:
    st.html(
        f"""
        <div style="
            background:{color}22;
            border:2px solid {color};
            border-radius:12px;
            padding:22px;
            text-align:center;
        ">
            <div style="font-size:13px;color:#AEB9C8;">
                ATOMIC NUMBER {selected['number']}
            </div>

            <div style="
                font-size:64px;
                font-weight:800;
                color:{color};
            ">
                {html.escape(str(selected['symbol']))}
            </div>

            <div style="font-size:20px;font-weight:700;">
                {html.escape(str(selected['name']))}
            </div>

            <div style="font-size:13px;color:#AEB9C8;margin-top:8px;">
                {html.escape(str(selected['category']))}
            </div>
        </div>
        """
    )

with right:

    st.markdown('#### General Properties')

    st.write(f"**Element:** {selected['name']}")
    st.write(f"**Symbol:** {selected['symbol']}")
    st.write(f"**Atomic number:** {selected['number']}")
    st.write(f"**Atomic mass:** {selected['mass']} u")
    st.write(f"**Category:** {selected['category']}")
    st.write(f"**Period:** {selected['period']}")
    st.write(
        f"**Group:** {selected.get('group') or 'f-block'}"
    )

    if selected.get('state'):
        st.write(f"**Physical state:** {selected['state']}")


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption("THE ENGINEER'S HUB · PERIODIC TABLE OF ELEMENTS")
