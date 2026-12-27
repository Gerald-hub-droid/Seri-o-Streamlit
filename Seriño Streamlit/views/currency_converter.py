"""Currency Converter using published reference exchange rates (Frankfurter)."""

import streamlit as st

from core.tools import CURRENCIES, get_exchange_rate
from core.ui import result_card, setup_page


def swap_currencies():
    st.session_state.cc_from, st.session_state.cc_to = st.session_state.cc_to, st.session_state.cc_from


setup_page(
    'currency',
    'Currency Converter',
    'Convert between 15 major currencies using reference exchange rates.',
    '💱',
    header=False,
    pills=['15 currencies', 'Hourly cached rates', 'Swap'],
)

names = list(CURRENCIES)
st.session_state.setdefault('cc_from', names[0])
st.session_state.setdefault('cc_to', names[1])
st.session_state.setdefault('cc_amount', 100.0)

left, right = st.columns([1, 1.25], gap='large')
with left:
    with st.container(border=True):
        st.markdown('#### Input')
        amount = st.number_input('Amount', min_value=0.01, key='cc_amount', format='%g')
        source = st.selectbox('From currency', names, key='cc_from')
        target = st.selectbox('To currency', names, key='cc_to')
        st.button('⇄  Swap currencies', on_click=swap_currencies, width='stretch')

with right:
    base, destination = CURRENCIES[source], CURRENCIES[target]
    if base == destination:
        result_card(f'{amount:,.2f} {base}', f'{amount:,.2f}', destination, 'Same currency selected.')
    else:
        try:
            with st.spinner('Getting exchange rate...'):
                rate, rate_date = get_exchange_rate(base, destination)
            result_card(f'{amount:,.2f} {base} =', f'{amount * rate:,.2f}', destination,
                        f'Reference rate date: {rate_date}')
            st.write('')
            c1, c2 = st.columns(2)
            c1.metric(f'1 {base}', f'{rate:,.6f} {destination}')
            c2.metric(f'1 {destination}', f'{1 / rate:,.6f} {base}')
            st.caption('Rates are published reference rates, not live trading prices.')
        except Exception:
            st.error('Unable to retrieve exchange rates. Check your internet connection and try again.')
