"""Chess Corner: history, rules, openings, tactics, legends and a searchable glossary."""

import re
from pathlib import Path

import requests
import streamlit as st
from PIL import Image

from core.chess_data import GLOSSARY, OPENING_GROUPS, PHASES, PIECES, PLAYERS, RULES, TACTICS
from core.ui import setup_page

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = next((p for p in (ROOT / "assets", Path("assets")) if p.exists()), ROOT / "assets")
IMAGES_DIR = next((p for p in (ROOT / "images", Path("images")) if p.exists()), ROOT / "images")

BASIC_RULE_FILES = {
    "Check": "check.png",
    "Checkmate": "checkmate.png",
    "Stalemate": "stalemate.png",
    "Castling": "castling.png",
    "En Passant": "en_passant.png",
    "Promotion": "promotion.png",
}

OPENING_GROUP_FOLDERS = {
    "Open Games": "1_open_games",
    "Semi-Open Games": "2_semi_open_games",
    "Closed Games": "3_closed_games",
    "Indian Defenses": "4_indian_defenses",
    "Flank Openings": "5_flank_openings",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _slugify(name: str) -> str:
    cleaned = (
        name.lower()
        .replace("'", "")
        .replace("’", "")
        .replace("ü", "u")
        .replace("é", "e")
    )
    cleaned = re.sub(r"[^a-z0-9]+", "_", cleaned).strip("_")
    return f"{cleaned}.png"


def _resolve_asset(*parts: str) -> Path | None:
    path = ASSETS_DIR.joinpath(*parts)
    return path if path.exists() else None


def _render_local_image(path: Path | None, caption: str | None = None, width: int | str = "stretch") -> bool:
    if path is None or not path.exists():
        return False
    with Image.open(path) as img:
        st.image(img.convert("RGB"), caption=caption, width=width)
    return True


@st.cache_data(ttl=86400)
def get_wikimedia_image(search_term):
    try:
        response = requests.get(
            "https://commons.wikimedia.org/w/api.php",
            params={
                "action": "query",
                "generator": "search",
                "gsrsearch": f"filetype:bitmap {search_term}",
                "gsrnamespace": 6,
                "gsrlimit": 1,
                "prop": "imageinfo",
                "iiprop": "url",
                "iiurlwidth": 900,
                "format": "json",
            },
            headers={"User-Agent": "TheEngineersHub/1.0"},
            timeout=15,
        )
        response.raise_for_status()
        for page in response.json().get("query", {}).get("pages", {}).values():
            info = page.get("imageinfo", [])
            if info:
                return info[0].get("thumburl", info[0].get("url"))
    except requests.RequestException:
        return None
    return None


def chess_image(search_term, caption=None):
    image_url = get_wikimedia_image(search_term)
    if image_url:
        st.image(image_url, caption=caption, width="stretch")
    else:
        st.caption("Image currently unavailable.")


def render_cards(items, columns=2):
    """items: list of (title, line, text, image_path). Renders bordered cards in a grid."""
    for start in range(0, len(items), columns):
        cols = st.columns(columns)
        for col, (title, line, text, image_path) in zip(cols, items[start : start + columns]):
            with col:
                with st.container(border=True):
                    st.markdown(f"**{title}**")
                    if line:
                        st.markdown(line)
                    _render_local_image(image_path, width="stretch")
                    st.write(text)


# ---------------------------------------------------------------------------
# Tabs
# ---------------------------------------------------------------------------

def tab_basics():
    st.subheader("What is Chess?")
    col1, col2 = st.columns([1.4, 1], gap="large")
    with col1:
        st.write(
            "Chess is a two-player strategy board game played on an 8 × 8 board consisting of 64 squares.\n\n"
            "Each player begins with 16 pieces. The objective is to checkmate the opponent's king.\n\n"
            "Chess develops logical thinking, patience, planning, concentration, and problem-solving skills."
        )
        st.subheader("History")
        st.write(
            "Chess originated from an ancient Indian strategy game called Chaturanga, which developed around "
            "the 6th century.\n\nIt spread through Persia and the Islamic world before reaching Europe. "
            "Over time, its rules developed into the modern game."
        )
    with col2:
        chess_image("wooden chess board chess pieces", "A traditional chess set")

    st.subheader("The Six Chess Pieces")
    for start in range(0, len(PIECES), 3):
        cols = st.columns(3)
        for col, (symbol, name, text) in zip(cols, PIECES[start : start + 3]):
            with col:
                with st.container(border=True):
                    st.markdown(
                        f"<div style='text-align:center;font-size:56px;line-height:1.1'>{symbol}</div>",
                        unsafe_allow_html=True,
                    )
                    st.markdown(f"<div style='text-align:center'><b>{name}</b></div>", unsafe_allow_html=True)
                    st.caption(text)

    left, right = st.columns(2, gap="large")
    with left:
        st.subheader("Basic Rules")
        for rule, explanation in RULES.items():
            with st.expander(rule):
                rule_file = BASIC_RULE_FILES.get(rule) or _slugify(rule)
                _render_local_image(_resolve_asset("basic_rules", rule_file), width="stretch")
                st.write(explanation)
    with right:
        st.subheader("Three Phases of Chess")
        for name, description in PHASES:
            with st.container(border=True):
                st.markdown(f"**{name}**")
                st.write(description)


def tab_openings():
    st.write(
        "Chess openings are the first moves of a game. They help players control the center, develop their "
        "pieces, protect their king, and prepare for the middle game."
    )
    for title, caption, openings in OPENING_GROUPS:
        st.markdown(f"### {title}")
        st.caption(caption)

        # Handles both "Open Games" and "1. Open Games"
        normalized = re.sub(r"^\d+\.\s*", "", title).strip()
        folder = OPENING_GROUP_FOLDERS.get(normalized) or _slugify(normalized).removesuffix(".png")

        cards = []
        for entry in openings:
            name, moves, text = entry[:3]
            filename = entry[3] if len(entry) > 3 and entry[3] else _slugify(name)
            img_path = _resolve_asset("openings", folder, filename)
            cards.append((name, f"**Starting moves:** `{moves}`", text, img_path))
        render_cards(cards)


def tab_tactics():
    st.write("Common and advanced chess tactics, each with an explanation and a practical example.")
    for category, tactics in TACTICS.items():
        st.markdown(f"### {category}")
        render_cards(
            [(name, None, f"{text}\n\n*Example: {example}*", None) for name, text, example in tactics]
        )


def tab_players():
    st.write(
        "Fifteen of the most influential and accomplished chess players in history. This editorial ranking "
        "considers world championship achievements, playing strength, longevity, and historical influence."
    )
    for name, country, achievement, description, image_name in PLAYERS:
        with st.container(border=True):
            col1, col2 = st.columns([1, 3], gap="large")
            with col1:
                image_path = IMAGES_DIR / image_name
                if image_path.exists():
                    st.image(Image.open(image_path).convert("RGB"), width="stretch")
                else:
                    st.caption(f"Image missing: {image_name}")
            with col2:
                st.markdown(f"### {name}")
                st.markdown(f"**Country:** {country}  \n**Achievement:** {achievement}")
                st.write(description)

    st.markdown("### ⭐ Honorable Mention")
    with st.container(border=True):
        col1, col2 = st.columns([1, 3], gap="large")
        with col1:
            hikaru = IMAGES_DIR / "hikaru_nakamura.jpg"
            if hikaru.exists():
                st.image(str(hikaru), width="stretch")
            else:
                st.caption("Image missing: hikaru_nakamura.jpg")
        with col2:
            st.markdown("### Hikaru Nakamura")
            st.markdown(
                "**Country:** United States  \n**Known for:** Elite blitz and bullet chess, online chess "
                "influence, and strong classical performances."
            )
            st.write(
                "Hikaru Nakamura is one of the strongest modern chess grandmasters. His achievements in "
                "speed chess and his influence on online chess make him an important figure in "
                "contemporary chess history."
            )
    st.caption("Note: This is an editorial historical ranking, not an official FIDE ranking. Player positions are subjective.")


def tab_glossary():
    st.write("Discover the language of chess through strategic, positional, analytical, and competitive terms.")
    search_term = st.text_input("🔍 Search terminology", placeholder="Search a term or definition...")
    total = sum(len(terms) for terms in GLOSSARY.values())
    st.caption(f"{total} glossary entries across {len(GLOSSARY)} categories.")
    query = search_term.strip().lower()
    found = False
    for category, terms in GLOSSARY.items():
        matches = [(t, m) for t, m in terms if query in t.lower() or query in m.lower()]
        if matches:
            found = True
            with st.expander(f"{category} ({len(matches)} terms)", expanded=bool(query)):
                for term, meaning in matches:
                    st.markdown(f"**{term}**")
                    st.write(meaning)
    if query and not found:
        st.warning("No matching terminology found. Try another keyword.")

    st.subheader("Further Reading")
    st.markdown(
        "- [FIDE – International Chess Federation](https://www.fide.com/)\n"
        "- [History of Chess](https://en.wikipedia.org/wiki/History_of_chess)\n"
        "- [Chess](https://en.wikipedia.org/wiki/Chess)\n"
        "- [Wikimedia Commons – Chess](https://commons.wikimedia.org/wiki/Category:Chess)"
    )


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

setup_page(
    "chess",
    "Chess Corner",
    "Explore the history, rules, openings, tactics and legends of chess.",
    "♟️",
    pills=["♔ ♕ ♖ ♗ ♘ ♙", "34 openings", "24 tactics", "15 legends", "100+ terms"],
)

basics, openings, tactics, players, glossary = st.tabs(
    ["♟️ Basics", "📖 Openings", "🧠 Tactics", "🏆 Legends", "📚 Glossary"]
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
