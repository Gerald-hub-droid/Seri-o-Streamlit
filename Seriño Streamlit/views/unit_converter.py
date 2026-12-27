"""Unit Converter: live conversion with a table of the same value in every unit."""

import pandas as pd
import streamlit as st

from core.tools import TEMPERATURES, UNITS, convert, short_name
from core.ui import result_card, setup_page

CATEGORY_ICONS = {
    'Length': '📐', 'Mass': '⚖️', 'Area': '⬛', 'Volume': '🧪', 'Speed': '🏎️', 'Time': '⏱️',
    'Pressure': '🌡️', 'Energy': '⚡', 'Power': '🔌', 'Temperature': '🔥',
}


def swap_units(from_key, to_key):
    st.session_state[from_key], st.session_state[to_key] = st.session_state[to_key], st.session_state[from_key]


setup_page(
    'unit',
    'Unit Converter',
    'Convert engineering and everyday measurements instantly.',
    '📏',
    header=False,
    pills=['Live results', '10 categories', 'Swap units'],
)

categories = list(UNITS) + ['Temperature']
st.session_state.setdefault('uc_category', 'Length')
st.session_state.setdefault('uc_value', 1.0)
left, right = st.columns([1, 1.25], gap='large')

with left:
    with st.container(border=True):
        st.markdown('#### Input')
        category = st.selectbox('Measurement category', categories, key='uc_category',
                                format_func=lambda c: f'{CATEGORY_ICONS[c]}  {c}')
        value = st.number_input('Value', key='uc_value', format='%g')
        options = TEMPERATURES if category == 'Temperature' else list(UNITS[category])
        from_key, to_key = f'uc_from_{category}', f'uc_to_{category}'
        st.session_state.setdefault(from_key, options[0])
        st.session_state.setdefault(to_key, options[1])
        source = st.selectbox('From', options, key=from_key)
        target = st.selectbox('To', options, key=to_key)
        st.button('⇄  Swap units', on_click=swap_units, args=(from_key, to_key), width='stretch')

with right:
    result = convert(category, value, source, target)
    result_card(f'{value:g} {source}', f'{result:,.6g}', short_name(target), f'{value:g} {source} = {result:,.6f} {target}')
    st.write('')
    st.markdown(f'##### The same value in every {category.lower()} unit')
    names = TEMPERATURES if category == 'Temperature' else list(UNITS[category])
    table = pd.DataFrame({'Unit': names, 'Value': [f'{convert(category, value, source, u):,.6g}' for u in names]})
    st.dataframe(table, hide_index=True, width='stretch')
