"""Chess Corner: history, rules, openings, tactics, legends and a searchable glossary."""

from pathlib import Path
import re
import chess
import chess.svg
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
        .trainer-hero {
            padding: 25px;
            border-radius: 16px;
            background: linear-gradient(120deg,
                rgba(30,64,175,.25),
                rgba(8,145,178,.10));
            border: 1px solid rgba(56,189,248,.25);
            margin-bottom: 20px;
        }
        .trainer-tag {
            color: #38bdf8;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: 2px;
        }
        .trainer-title {
            font-size: 27px;
            font-weight: 800;
            margin: 8px 0;
        }
        .trainer-description {
            font-size: 14px;
            line-height: 1.7;
            opacity: .75;
        }
        .trainer-panel {
            padding: 18px;
            border-radius: 14px;
            border: 1px solid rgba(148,163,184,.22);
            background: rgba(100,116,139,.07);
            margin-bottom: 12px;
        }
        .trainer-label {
            color: #38bdf8;
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 1.5px;
        }
        .trainer-opening-name {
            font-size: 22px;
            font-weight: 800;
            margin: 6px 0;
        }
        .trainer-move {
            font-family: monospace;
            font-size: 13px;
            line-height: 1.8;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="trainer-hero">
            <div class="trainer-tag">CHESS LEARNING CENTER</div>
            <div class="trainer-title">♟ Interactive Opening Trainer</div>
            <div class="trainer-description">
                Explore famous chess openings, follow their moves on the
                board, and understand the ideas behind each position.
                Learn one move at a time.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Collect all existing opening data.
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

    if not all_openings:
        st.info("No chess openings are currently available.")
        return

    # Search and category selection.
    filter_col, search_col = st.columns([1, 2])

    with filter_col:
        categories = ["All Categories"] + [
            group[0] for group in OPENING_GROUPS
        ]

        category_filter = st.selectbox(
            "Opening category",
            categories,
            key="trainer_category",
        )

    with search_col:
        search = st.text_input(
            "Find an opening",
            placeholder="Search opening name...",
            key="trainer_search",
        ).strip().lower()

    filtered = [
        item for item in all_openings
        if (
            category_filter == "All Categories"
            or item["category"] == category_filter
        )
        and (
            not search
            or search in item["name"].lower()
            or search in str(item["moves"]).lower()
        )
    ]

    if not filtered:
        st.warning("No matching openings found.")
        return

    # Select an opening.
    opening_names = [item["name"] for item in filtered]

    selected_name = st.selectbox(
        "Select an opening",
        opening_names,
        key="trainer_selected_opening",
    )

    selected = next(
        item for item in filtered
        if item["name"] == selected_name
    )

    # Reset the board whenever the selected opening changes.
    if st.session_state.get("trainer_previous_opening") != selected_name:
        st.session_state["trainer_previous_opening"] = selected_name
        st.session_state["trainer_ply"] = 0

    # Convert the stored move notation into legal chess moves.
    def parse_opening_moves(move_text):
        board = chess.Board()
        positions = [board.copy()]
        parsed_moves = []
        errors = []

        notation = str(move_text or "")

        # Remove move numbers, comments, and common annotation symbols.
        notation = re.sub(r"\{[^}]*\}", " ", notation)
        notation = re.sub(r"\([^)]*\)", " ", notation)
        notation = re.sub(r"\d+\.(?:\.\.)?", " ", notation)

        tokens = notation.split()

        for token in tokens:
            token = token.strip()

            if not token or token in {
                "1-0", "0-1", "1/2-1/2", "*", "e.p."
            }:
                continue

            token = re.sub(r"[!?]+$", "", token)

            try:
                move = board.parse_san(token)
                parsed_moves.append(move)
                board.push(move)
                positions.append(board.copy())
            except ValueError:
                errors.append(token)
                break

        return positions, parsed_moves, errors

    positions, moves, errors = parse_opening_moves(selected["moves"])

    # Keep the current position within valid bounds.
    current_ply = st.session_state.get("trainer_ply", 0)
    current_ply = max(0, min(current_ply, len(moves)))
    st.session_state["trainer_ply"] = current_ply

    board = positions[current_ply]

    st.markdown("---")

    # Opening information.
    st.markdown(
        f"""
        <div class="trainer-panel">
            <div class="trainer-label">{selected["category"].upper()}</div>
            <div class="trainer-opening-name">{selected["name"]}</div>
            <div style="font-size:13px;opacity:.7;">
                {selected["caption"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Board and move information.
    board_col, info_col = st.columns([1.25, 1], gap="large")

    with board_col:
        st.markdown("### Chessboard")

        st.html(
            chess.svg.board(
                board=board,
                size=480,
                coordinates=True,
                colors={
                    "square light": "#f0d9b5",
                    "square dark": "#b58863",
                    "margin": "#202b3c",
                    "coord": "#dbeafe",
                },
            )
        )

        st.caption(
            f"Position {current_ply} of {len(moves)} moves"
        )

        # Board navigation.
        previous_col, restart_col, next_col = st.columns(3)

        with previous_col:
            if st.button(
                "← Previous",
                disabled=current_ply == 0,
                width="stretch",
            ):
                st.session_state["trainer_ply"] = current_ply - 1
                st.rerun()

        with restart_col:
            if st.button("↺ Restart", width="stretch"):
                st.session_state["trainer_ply"] = 0
                st.rerun()

        with next_col:
            if st.button(
                "Next →",
                disabled=current_ply >= len(moves),
                type="primary",
                width="stretch",
            ):
                st.session_state["trainer_ply"] = current_ply + 1
                st.rerun()

    with info_col:
        st.markdown("### Move Explorer")

        if current_ply == 0:
            st.info("Starting position. Begin exploring the opening.")
        else:
            last_move = moves[current_ply - 1]

            st.markdown(
                f"""
                <div class="trainer-panel">
                    <div class="trainer-label">LAST PLAYED MOVE</div>
                    <div class="trainer-opening-name">
                        {positions[current_ply - 1].san(last_move)}
                    </div>
                    <div style="font-size:12px;opacity:.7;">
                        {"White" if positions[current_ply - 1].turn else "Black"} played this move.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("#### Opening Move Sequence")

        if not moves:
            st.caption("No valid moves were found in the stored notation.")
        else:
            for index in range(0, len(moves), 2):
                move_number = index // 2 + 1
                white_move = positions[index].san(moves[index])

                if index + 1 < len(moves):
                    black_move = positions[index + 1].san(moves[index + 1])
                else:
                    black_move = "—"

                move_col, white_col, black_col = st.columns([0.6, 1, 1])

                with move_col:
                    st.caption(str(move_number) + ".")

                with white_col:
                    if st.button(
                        white_move,
                        key=f"white_move_{selected_name}_{index}",
                        type="primary" if current_ply == index + 1 else "secondary",
                        width="stretch",
                    ):
                        st.session_state["trainer_ply"] = index + 1
                        st.rerun()

                with black_col:
                    if index + 1 < len(moves):
                        if st.button(
                            black_move,
                            key=f"black_move_{selected_name}_{index}",
                            type="primary" if current_ply == index + 2 else "secondary",
                            width="stretch",
                        ):
                            st.session_state["trainer_ply"] = index + 2
                            st.rerun()
                    else:
                        st.caption("—")

    # Opening explanation.
    st.markdown("---")
    st.markdown("### ♟ Understanding the Opening")

    st.write(selected["explanation"])

    if current_ply == len(moves):
        st.success("You have reached the end of this opening's recorded move sequence!")

    if errors:
        st.warning(
            "The move sequence could not be fully replayed. "
            f"Check this notation in your chess data: {', '.join(errors)}"
        )

    with st.expander("View complete move notation"):
        st.code(str(selected["moves"]), language=None)

    st.caption(
        "Learning tip: Pay attention to center control, piece development, "
        "king safety, and how each move supports the overall position."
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
