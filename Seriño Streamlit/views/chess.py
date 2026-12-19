"""Chess Corner: history, rules, openings, tactics, legends and a searchable glossary."""

from pathlib import Path

import requests
import streamlit as st
from PIL import Image

from core.ui import setup_page

ROOT = Path(__file__).resolve().parent.parent
IMAGES_DIR = next((p for p in (ROOT / 'images', Path('images')) if p.exists()), ROOT / 'images')


from core.chess_data import GLOSSARY, OPENING_GROUPS, PHASES, PIECES, PLAYERS, RULES, TACTICS


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------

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

    left, right = st.columns(2, gap='large')
    with left:
        st.subheader('Basic Rules')
        for rule, explanation in RULES.items():
            with st.expander(rule):
                st.write(explanation)
    with right:
        st.subheader('Three Phases of Chess')
        for name, description in PHASES:
            with st.container(border=True):
                st.markdown(f'**{name}**')
                st.write(description)



def tab_openings():
    st.markdown(
        """
        <style>
        .opening-hero {
            padding: 25px;
            border-radius: 16px;
            border: 1px solid rgba(56, 189, 248, .25);
            background: linear-gradient(120deg,
                rgba(30, 64, 175, .22),
                rgba(8, 145, 178, .08));
            margin: 8px 0 22px 0;
        }
        .opening-hero-tag {
            color: #38bdf8;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
        }
        .opening-hero-title {
            font-size: 27px;
            font-weight: 800;
            margin: 8px 0;
        }
        .opening-hero-text {
            font-size: 14px;
            line-height: 1.7;
            opacity: .75;
        }
        .opening-card {
            min-height: 155px;
            padding: 18px;
            border: 1px solid rgba(148, 163, 184, .22);
            border-radius: 13px;
            background: rgba(100, 116, 139, .07);
            margin-bottom: 8px;
        }
        .opening-card-category {
            color: #38bdf8;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.3px;
            margin-bottom: 9px;
        }
        .opening-card-title {
            font-size: 17px;
            font-weight: 750;
            margin-bottom: 9px;
        }
        .opening-card-moves {
            font-family: monospace;
            font-size: 12px;
            opacity: .8;
            line-height: 1.6;
        }
        .opening-detail {
            border: 1px solid rgba(56, 189, 248, .3);
            border-radius: 15px;
            padding: 22px;
            background: rgba(14, 165, 233, .06);
            margin-top: 20px;
        }
        .opening-detail-label {
            color: #38bdf8;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.5px;
        }
        .opening-detail-title {
            font-size: 24px;
            font-weight: 800;
            margin: 7px 0 12px 0;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="opening-hero">
            <div class="opening-hero-tag">CHESS KNOWLEDGE CENTER</div>
            <div class="opening-hero-title">♟ Chess Opening Explorer</div>
            <div class="opening-hero-text">
                Discover classical and modern chess openings.
                Explore their starting moves, understand their ideas,
                and find the opening that matches your playing style.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Prepare the existing opening data.
    all_openings = []
    for category, caption, openings in OPENING_GROUPS:
        for name, moves, explanation in openings:
            all_openings.append({
                "category": category,
                "caption": caption,
                "name": name,
                "moves": moves,
                "explanation": explanation,
            })

    # Search and category filters.
    filter_col, search_col = st.columns([1, 2])

    with filter_col:
        categories = ["All Categories"] + [
            group[0] for group in OPENING_GROUPS
        ]
        selected_category = st.selectbox(
            "Opening category",
            categories,
            key="opening_category_filter",
        )

    with search_col:
        query = st.text_input(
            "Search openings",
            placeholder="Search by opening name or moves...",
            key="opening_search",
        ).strip().lower()

    filtered = [
        item for item in all_openings
        if (
            selected_category == "All Categories"
            or item["category"] == selected_category
        )
        and (
            not query
            or query in item["name"].lower()
            or query in item["moves"].lower()
            or query in item["explanation"].lower()
        )
    ]

    st.caption(
        f"Showing {len(filtered)} of {len(all_openings)} chess openings"
    )

    if not filtered:
        st.warning("No openings found. Try another search.")
        return

    # Opening selection.
    opening_lookup = {
        item["name"]: item for item in filtered
    }

    current_name = st.session_state.get("selected_chess_opening")

    if current_name not in opening_lookup:
        current_name = filtered[0]["name"]
        st.session_state["selected_chess_opening"] = current_name

    st.markdown("### Browse Openings")

    for start in range(0, len(filtered), 2):
        cols = st.columns(2, gap="medium")

        for col, item in zip(cols, filtered[start:start + 2]):
            with col:
                selected = item["name"] == current_name

                st.markdown(
                    f"""
                    <div class="opening-card">
                        <div class="opening-card-category">
                            {item["category"].upper()}
                        </div>
                        <div class="opening-card-title">
                            ♞ {item["name"]}
                        </div>
                        <div class="opening-card-moves">
                            {item["moves"]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                if st.button(
                    "✓ Selected" if selected else "Explore opening →",
                    key=f"opening_{item['name']}",
                    type="primary" if selected else "secondary",
                    width="stretch",
                ):
                    st.session_state["selected_chess_opening"] = item["name"]
                    st.rerun()

    # Selected opening details.
    selected_item = opening_lookup[
        st.session_state["selected_chess_opening"]
    ]

    st.markdown(
        f"""
        <div class="opening-detail">
            <div class="opening-detail-label">OPENING DETAILS</div>
            <div class="opening-detail-title">
                ♟ {selected_item["name"]}
            </div>
            <div style="font-size:12px;opacity:.7;">
                {selected_item["category"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### Starting Moves")
    st.code(selected_item["moves"], language=None)

    st.markdown("#### Opening Idea")
    st.write(selected_item["explanation"])

    st.caption(
        "Tip: Study the opening moves and understand the ideas behind "
        "them instead of memorizing moves alone."
    )


def tab_tactics():
    st.write('Common and advanced chess tactics, each with an explanation and a practical example.')
    for category, tactics in TACTICS.items():
        st.markdown(f'### {category}')
        render_cards([(name, None, f'{text}\n\n*Example: {example}*') for name, text, example in tactics])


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
    pills=['♔ ♕ ♖ ♗ ♘ ♙', '34 openings', '24 tactics', '15 legends', '100+ terms'],
)

basics, openings, tactics, players, glossary = st.tabs(
    ['♟️ Basics', '📖 Openings', '🧠 Tactics', '🏆 Legends', '📚 Glossary']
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
