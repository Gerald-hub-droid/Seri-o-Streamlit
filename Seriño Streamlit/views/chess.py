"""Chess Corner: history, rules, openings, tactics, legends and a searchable glossary."""

import re
import unicodedata
from pathlib import Path

import requests
import streamlit as st
from PIL import Image

from core.ui import setup_page

ROOT = Path(__file__).resolve().parent.parent


def find_folder(markers):
    """Find the folder holding the given files/subfolders; checks images/ and assets/ (and nested chess/ folders)."""
    candidates = [ROOT / 'images', ROOT / 'assets' / 'images', ROOT / 'assets', ROOT / 'images' / 'chess',
                  ROOT / 'assets' / 'chess', Path('images'), Path('assets'), Path('assets/images')]
    for folder in candidates:
        if folder.is_dir() and any((folder / marker).exists() for marker in markers):
            return folder
    return ROOT / 'images'


DIAGRAMS_DIR = find_folder(('basic_rules', 'openings', 'starting_position.png'))   # rule / opening / start diagrams
IMAGES_DIR = find_folder(('magnus_carlsen.jpg', 'hikaru_nakamura.jpg', 'garry_kasparov.jpg'))  # player photos


from core.chess_data import GLOSSARY, OPENING_GROUPS, PHASES, PIECES, PLAYERS, RULES, TACTICS


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def slug(text):
    """'King's Gambit' -> 'kings_gambit', '1. Open Games' -> '1_open_games' (matches the image file names)."""
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn').lower().replace("'", '').replace('’', '')
    return re.sub(r'[^a-z0-9]+', '_', text).strip('_')


@st.cache_data(ttl=86400)
def get_wikimedia_image(search_term):
    try:
        response = requests.get(
            'https://commons.wikimedia.org/w/api.php',
            params={
                'action': 'query', 'generator': 'search', 'gsrsearch': f'filetype:bitmap {search_term}',
                'gsrnamespace': 6, 'gsrlimit': 1, 'prop': 'imageinfo', 'iiprop': 'url',
                'iiurlwidth': 900, 'format': 'json',
            },
            headers={'User-Agent': 'TheEngineersHub/1.0'}, timeout=15,
        )
        response.raise_for_status()
        for page in response.json().get('query', {}).get('pages', {}).values():
            info = page.get('imageinfo', [])
            if info:
                return info[0].get('thumburl', info[0].get('url'))
    except requests.RequestException:
        return None
    return None


def chess_image(search_term, caption=None):
    image_url = get_wikimedia_image(search_term)
    if image_url:
        st.image(image_url, caption=caption, width='stretch')
    else:
        st.caption('Image currently unavailable.')


def render_cards(items, columns=2):
    """items: list of (title, line, text). Renders bordered cards in a grid."""
    for start in range(0, len(items), columns):
        cols = st.columns(columns)
        for col, (title, line, text) in zip(cols, items[start:start + columns]):
            with col:
                with st.container(border=True):
                    st.markdown(f'**{title}**')
                    if line:
                        st.markdown(line)
                    st.write(text)


def render_chess_hero():
    """Show a chess-study-room hero with a decorative starting-position board."""
    black_back = '♜♞♝♛♚♝♞♜'
    white_back = '♖♘♗♕♔♗♘♖'
    board_rows = [
        (black_back, False),
        ('♟' * 8, False),
        ('', False),
        ('', False),
        ('', False),
        ('', False),
        ('♙' * 8, True),
        (white_back, True),
    ]
    squares = []
    for rank, (pieces, is_white) in enumerate(board_rows):
        for file_index in range(8):
            piece = pieces[file_index] if pieces else ''
            shade = 'light' if (rank + file_index) % 2 == 0 else 'dark'
            side = 'white-piece' if is_white else 'black-piece'
            squares.append(
                f'<span class="chess-square {shade} {side}">{piece}</span>'
            )

    openings_count = sum(len(group[2]) for group in OPENING_GROUPS)
    tactics_count = sum(len(group) for group in TACTICS.values())
    glossary_count = sum(len(terms) for terms in GLOSSARY.values())
    st.html(f"""
    <style>
        .chess-hero {{
            display: grid;
            grid-template-columns: minmax(0, 1.15fr) minmax(240px, .85fr);
            align-items: center;
            gap: clamp(20px, 5vw, 64px);
            position: relative;
            overflow: hidden;
            padding: clamp(22px, 4vw, 44px);
            margin: 0 0 22px;
            border: 1px solid rgba(167, 139, 250, .28);
            border-radius: 22px;
            background:
                radial-gradient(ellipse at 80% 50%, rgba(167,139,250,.15), transparent 48%),
                linear-gradient(135deg, #111c33, #101a30 60%, #171936);
            box-shadow: 0 18px 42px rgba(2, 6, 23, .28);
        }}
        .chess-hero-copy {{ position: relative; z-index: 1; }}
        .chess-hero-kicker {{
            color: #c4b5fd; font-size: .72rem; font-weight: 800;
            letter-spacing: .17em; text-transform: uppercase;
        }}
        .chess-hero h1 {{
            margin: 12px 0 10px; color: #f8fafc;
            font-size: clamp(2rem, 4.5vw, 3.5rem); font-weight: 850;
            line-height: 1.03; letter-spacing: -.045em;
        }}
        .chess-hero h1 span {{ color: #a78bfa; }}
        .chess-hero-copy p {{
            max-width: 510px; margin: 0; color: #b9c6dc;
            font-size: 1rem; line-height: 1.7;
        }}
        .chess-hero-stats {{
            display: flex; flex-wrap: wrap; gap: 8px; margin-top: 22px;
        }}
        .chess-hero-stat {{
            padding: 7px 10px; border: 1px solid #33415f; border-radius: 9px;
            color: #dbeafe; background: rgba(8, 15, 30, .55);
            font-size: .75rem; white-space: nowrap;
        }}
        .chess-hero-stat strong {{ color: #67e8f9; }}
        .chess-board-wrap {{
            justify-self: center; width: min(100%, 310px); padding: 9px;
            border: 1px solid rgba(226, 232, 240, .25); border-radius: 13px;
            background: linear-gradient(145deg, #d4aa71, #9c704c);
            box-shadow: 0 18px 36px rgba(0,0,0,.35), 0 0 45px rgba(167,139,250,.14);
            transform: rotate(1.5deg);
        }}
        .chess-board {{
            display: grid; grid-template-columns: repeat(8, minmax(0, 1fr));
            overflow: hidden; border: 1px solid rgba(31, 41, 55, .5);
            border-radius: 5px; aspect-ratio: 1;
        }}
        .chess-square {{
            display: flex; align-items: center; justify-content: center;
            aspect-ratio: 1; font-family: "DejaVu Sans", "Noto Sans Symbols 2", sans-serif;
            font-size: clamp(17px, 3vw, 31px); line-height: 1;
        }}
        .chess-square.light {{ background: #ead9b8; }}
        .chess-square.dark {{ background: #ad835f; }}
        .chess-square.white-piece {{ color: #fffdf5; text-shadow: 0 1px 2px #1f2937, 1px 2px 2px #1f2937; }}
        .chess-square.black-piece {{ color: #172033; text-shadow: 0 1px 1px rgba(255,255,255,.5); }}
        @media (max-width: 680px) {{
            .chess-hero {{ grid-template-columns: 1fr; }}
            .chess-board-wrap {{ width: min(78vw, 280px); }}
        }}
        @media (prefers-reduced-motion: reduce) {{
            .chess-board-wrap {{ transform: none; }}
        }}
    </style>
    <section class="chess-hero">
        <div class="chess-hero-copy">
            <div class="chess-hero-kicker">The Engineer's Hub · Strategy Room</div>
            <h1>Think ahead.<br><span>Play with purpose.</span></h1>
            <p>Learn the language of chess, explore famous openings, and spot the ideas behind decisive tactics—from the first move to checkmate.</p>
            <div class="chess-hero-stats">
                <span class="chess-hero-stat"><strong>{openings_count}</strong> openings</span>
                <span class="chess-hero-stat"><strong>{tactics_count}</strong> tactics</span>
                <span class="chess-hero-stat"><strong>{len(PLAYERS)}</strong> player profiles</span>
                <span class="chess-hero-stat"><strong>{glossary_count}</strong> glossary terms</span>
            </div>
        </div>
        <div class="chess-board-wrap" role="img" aria-label="Chess board showing the starting position">
            <div class="chess-board">{''.join(squares)}</div>
        </div>
    </section>
    """)


# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------

def render_openings(group_title, openings):
    """Two cards per row: board diagram on the left, name / moves / idea on the right."""
    folder = DIAGRAMS_DIR / 'openings' / slug(group_title)
    for start in range(0, len(openings), 2):
        cols = st.columns(2, gap='medium')
        for col, (name, moves, text) in zip(cols, openings[start:start + 2]):
            with col:
                with st.container(border=True):
                    image = folder / f'{slug(name)}.png'
                    if image.exists():
                        left, right = st.columns([1, 1.1], gap='medium')
                        left.image(str(image), width='stretch')
                        right.markdown(f'**{name}**')
                        right.markdown(f'`{moves}`')
                        right.write(text)
                    else:
                        st.markdown(f'**{name}**')
                        st.markdown(f'**Starting moves:** `{moves}`')
                        st.write(text)


def tab_basics():
    st.subheader('What is Chess?')
    col1, col2 = st.columns([1.4, 1], gap='large')
    with col1:
        st.write(
            "Chess is a two-player strategy board game played on an 8 × 8 board consisting of 64 squares.\n\n"
            "Each player begins with 16 pieces. The objective is to checkmate the opponent's king.\n\n"
            'Chess develops logical thinking, patience, planning, concentration, and problem-solving skills.'
        )
        st.subheader('History')
        st.write(
            'Chess originated from an ancient Indian strategy game called Chaturanga, which developed around '
            'the 6th century.\n\nIt spread through Persia and the Islamic world before reaching Europe. '
            'Over time, its rules developed into the modern game.'
        )
    with col2:
        start_image = DIAGRAMS_DIR / 'starting_position.png'
        if start_image.exists():
            st.image(str(start_image), width='stretch')
        else:
            chess_image('wooden chess board chess pieces', 'A traditional chess set')

    st.subheader('The Six Chess Pieces')
    for start in range(0, len(PIECES), 3):
        cols = st.columns(3)
        for col, (symbol, name, text) in zip(cols, PIECES[start:start + 3]):
            with col:
                with st.container(border=True):
                    st.markdown(f"<div style='text-align:center;font-size:56px;line-height:1.1'>{symbol}</div>",
                                unsafe_allow_html=True)
                    st.markdown(f"<div style='text-align:center'><b>{name}</b></div>", unsafe_allow_html=True)
                    st.caption(text)

    st.subheader('Basic Rules')
    rules = list(RULES.items())
    for start in range(0, len(rules), 3):
        cols = st.columns(3, gap='medium')
        for col, (rule, explanation) in zip(cols, rules[start:start + 3]):
            with col:
                with st.container(border=True):
                    image = DIAGRAMS_DIR / 'basic_rules' / f'{slug(rule)}.png'
                    if image.exists():
                        st.image(str(image), width='stretch')
                    else:
                        st.markdown(f'**{rule}**')
                        st.write(explanation)

    st.subheader('Three Phases of Chess')
    cols = st.columns(3, gap='medium')
    for col, (name, description) in zip(cols, PHASES):
        with col:
            with st.container(border=True):
                st.markdown(f'**{name}**')
                st.write(description)


def tab_openings():
    st.write(
        'Chess openings are the first moves of a game. They help players control the center, develop their '
        'pieces, protect their king, and prepare for the middle game.'
    )
    for title, caption, openings in OPENING_GROUPS:
        st.markdown(f'### {title}')
        st.caption(caption)
        render_openings(title, openings)


def tab_tactics():
    st.write('Common and advanced chess tactics, each with an explanation and a practical example.')
    for category, tactics in TACTICS.items():
        st.markdown(f'### {category}')
        image_folder = DIAGRAMS_DIR / 'tactics' / slug(category)
        for start in range(0, len(tactics), 2):
            cols = st.columns(2, gap='medium')
            for col, (name, text, example) in zip(cols, tactics[start:start + 2]):
                with col:
                    with st.container(border=True):
                        image_name = re.sub(r'^\d+\.\s*', '', name)
                        image = image_folder / f'{slug(image_name)}.png'
                        if image.exists():
                            st.image(str(image), width='stretch')
                        st.markdown(f'**{name}**')
                        st.write(text)
                        st.markdown(f'*Example: {example}*')


def tab_players():
    st.write(
        'Fifteen of the most influential and accomplished chess players in history. This editorial ranking '
        'considers world championship achievements, playing strength, longevity, and historical influence.'
    )
    for name, country, achievement, description, image_name in PLAYERS:
        with st.container(border=True):
            col1, col2 = st.columns([1, 3], gap='large')
            with col1:
                image_path = IMAGES_DIR / image_name
                if image_path.exists():
                    st.image(Image.open(image_path).convert('RGB'), width='stretch')
                else:
                    st.caption(f'Image missing: {image_name}')
            with col2:
                st.markdown(f'### {name}')
                st.markdown(f'**Country:** {country}  \n**Achievement:** {achievement}')
                st.write(description)

    st.markdown('### ⭐ Honorable Mention')
    with st.container(border=True):
        col1, col2 = st.columns([1, 3], gap='large')
        with col1:
            hikaru = IMAGES_DIR / 'hikaru_nakamura.jpg'
            if hikaru.exists():
                st.image(str(hikaru), width='stretch')
            else:
                st.caption('Image missing: hikaru_nakamura.jpg')
        with col2:
            st.markdown('### Hikaru Nakamura')
            st.markdown('**Country:** United States  \n**Known for:** Elite blitz and bullet chess, online chess '
                        'influence, and strong classical performances.')
            st.write('Hikaru Nakamura is one of the strongest modern chess grandmasters. His achievements in '
                     'speed chess and his influence on online chess make him an important figure in '
                     'contemporary chess history.')
    st.caption('Note: This is an editorial historical ranking, not an official FIDE ranking. Player positions are subjective.')


def tab_glossary():
    st.write('Discover the language of chess through strategic, positional, analytical, and competitive terms.')
    search_term = st.text_input('🔍 Search terminology', placeholder='Search a term or definition...')
    total = sum(len(terms) for terms in GLOSSARY.values())
    st.caption(f'{total} glossary entries across {len(GLOSSARY)} categories.')
    query = search_term.strip().lower()
    found = False
    for category, terms in GLOSSARY.items():
        matches = [(t, m) for t, m in terms if query in t.lower() or query in m.lower()]
        if matches:
            found = True
            with st.expander(f'{category} ({len(matches)} terms)', expanded=bool(query)):
                for term, meaning in matches:
                    st.markdown(f'**{term}**')
                    st.write(meaning)
    if query and not found:
        st.warning('No matching terminology found. Try another keyword.')

    st.subheader('Further Reading')
    st.markdown(
        '- [FIDE – International Chess Federation](https://www.fide.com/)\n'
        '- [History of Chess](https://en.wikipedia.org/wiki/History_of_chess)\n'
        '- [Chess](https://en.wikipedia.org/wiki/Chess)\n'
        '- [Wikimedia Commons – Chess](https://commons.wikimedia.org/wiki/Category:Chess)'
    )


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

setup_page(
    'chess', 'Chess Corner', 'Explore the history, rules, openings, tactics and legends of chess.', '♟️',
    header=False,
)

render_chess_hero()
st.html("""
<style>
    .st-key-chess-study-room [data-testid="stTabs"] [role="tablist"] {
        gap: 7px; border-bottom: 1px solid #263657;
    }
    .st-key-chess-study-room [data-testid="stTabs"] button[role="tab"] {
        min-height: 43px; padding: 0 14px; border: 1px solid transparent;
        border-radius: 10px 10px 0 0; color: #a8b8d6; font-weight: 700;
    }
    .st-key-chess-study-room [data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
        border-color: #3b4567; border-bottom-color: #a78bfa;
        color: #f5f3ff; background: linear-gradient(180deg, #211d3d, #151d35);
    }
    .st-key-chess-study-room [data-testid="stTabs"] button[role="tab"]:hover {
        color: #e0e7ff; background: rgba(167, 139, 250, .08);
    }
    .st-key-chess-study-room [data-testid="stVerticalBlockBorderWrapper"] {
        border-color: rgba(148, 163, 184, .2);
        border-radius: 13px;
        background: rgba(15, 23, 42, .42);
    }
</style>
""")

with st.container(key="chess-study-room"):
    basics, openings, tactics, players, glossary = st.tabs(
        ['♟️ Learn', '📖 Openings', '🧠 Tactics', '🏆 Players', '📚 Glossary']
    )
    with basics:
        tab_basics()
    with openings:
        tab_openings()
    with tactics:
        tab_tactics()
    with players:
        tab_players()
    with glossary:
        tab_glossary()
