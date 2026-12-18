"""Home: dashboard that launches every tool. Personal information lives on the Profile page."""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

from core.assistant import open_assistant
from core.chess_data import GLOSSARY, OPENING_GROUPS
from core.ui import greeting, setup_page

setup_page(
    'home', "Welcome to The Engineer's Hub", f'{greeting()}! Engineering tools, a chess corner, a Pokédex, '
    'and a helpful assistant, all in one place.', '⚙️',
)

TOOLS = [
    ('📏', 'Unit Converter', 'Length, mass, pressure, energy, power, temperature and more, with live results.',
     'views/unit_converter.py', '#06b6d4'),
    ('💱', 'Currency Converter', 'Reference exchange rates for 15 major currencies.',
     'views/currency_converter.py', '#22c55e'),
    ('🧮', 'BMI Calculator', 'Body Mass Index with a visual scale and healthy-weight range.',
     'views/bmi_calculator.py', '#f97316'),
]
INTERESTS = [
    ('♟️', 'Chess Corner', 'Openings, tactics, legends and a searchable glossary.', 'views/chess.py', '#f59e0b'),
    ('⚡', 'Pokémon Encyclopedia', 'A Pokédex with artwork, stats, type matchups and evolutions.',
     'views/pokemon.py', '#ef4444'),
]


@st.fragment(run_every='1s')
def clock_tile():
    now = datetime.now(ZoneInfo('Asia/Manila'))
    st.metric('Philippine Time', now.strftime('%I:%M:%S %p'), now.strftime('%a, %b %d, %Y'),
              delta_color='off', delta_arrow='off')


def card_grid(items, columns):
    for start in range(0, len(items), columns):
        cols = st.columns(columns, gap='medium')
        for col, (icon, title, text, path, color) in zip(cols, items[start:start + columns]):
            with col:
                with st.container(border=True):
                    st.markdown(
                        f'<div class="hub-card-bar" style="--c:{color}"></div>'
                        f'<div class="hub-card-icon">{icon}</div>'
                        f'<div class="hub-card-title">{title}</div>'
                        f'<div class="hub-card-text">{text}</div>',
                        unsafe_allow_html=True,
                    )
                    st.page_link(path, label='Open', icon=':material/arrow_forward:', width='stretch')


c1, c2, c3, c4 = st.columns(4)
with c1:
    clock_tile()
c2.metric('Tools', len(TOOLS))
c3.metric('Chess openings', sum(len(group[2]) for group in OPENING_GROUPS))
c4.metric('Glossary terms', sum(len(terms) for terms in GLOSSARY.values()))

st.write('')
with st.container(border=True):
    left, right = st.columns([3, 1], vertical_alignment='center')
    left.markdown(
        '**💬 Need a hand?**  \nThe site assistant is always one tap away (the chat button in the corner). Ask it to open a '
        'page, convert units or currency, check BMI, define a chess term, or look up a Pokémon.'
    )
    if right.button('Open the assistant', type='primary', width='stretch'):
        open_assistant('home')

st.write('')
st.subheader('Engineering & Utility Tools')
card_grid(TOOLS, 3)

st.subheader('Personal Interests')
card_grid(INTERESTS, 2)

st.write('')
with st.container(border=True):
    left, right = st.columns([3, 1], vertical_alignment='center')
    left.markdown('**Who built this?**  \nLearn about the developer, education and contact details on the Profile page.')
    right.page_link('views/profile.py', label='View Profile', icon=':material/person:', width='stretch')
