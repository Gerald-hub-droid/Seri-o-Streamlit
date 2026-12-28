
import html
import random
import re

import requests
import streamlit as st

from core.ui import setup_page


# ============================================================
# CONFIGURATION
# ============================================================

API = "https://pokeapi.co/api/v2"
SPRITES = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon"

QUICK_PICKS = [
    "Pikachu", "Charizard", "Mewtwo",
    "Eevee", "Gengar", "Lucario",
]

TYPE_COLORS = {
    "normal": "#A8A77A",
    "fire": "#EE8130",
    "water": "#6390F0",
    "electric": "#D9A90E",
    "grass": "#7AC74C",
    "ice": "#4FB9B5",
    "fighting": "#C22E28",
    "poison": "#A33EA1",
    "ground": "#B8923A",
    "flying": "#8F7CE0",
    "psychic": "#F95587",
    "bug": "#A6B91A",
    "rock": "#B6A136",
    "ghost": "#735797",
    "dragon": "#6F35FC",
    "dark": "#705746",
    "steel": "#8E8EAA",
    "fairy": "#D685AD",
}

STAT_LABELS = {
    "hp": "HP",
    "attack": "Attack",
    "defense": "Defense",
    "special-attack": "Sp. Atk",
    "special-defense": "Sp. Def",
    "speed": "Speed",
}


# ============================================================
# DESIGN SYSTEM
# ============================================================

PK_CSS = r"""
<style>

/* ---------------------------------------------------------
   GLOBAL
--------------------------------------------------------- */

:root {
    --dex-red: #D1452C;
    --dex-blue: #4C68C3;
    --dex-ink: #14181E;
    --dex-muted: #78808D;
    --dex-bg: #F0F3F9;
    --dex-white: #FFFFFF;
    --dex-green: #97AF73;
    --dex-border: #E5E9F0;
    --dex-radius: 22px;
    --dex-type: var(--tc, #D1452C);
}

.pk-root {
    color: var(--dex-ink);
    font-family: inherit;
}

.pk-root * {
    box-sizing: border-box;
}

/* ---------------------------------------------------------
   INTRODUCTION
--------------------------------------------------------- */

.pk-intro {
    position: relative;
    overflow: hidden;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 25px;
    padding: 30px 34px;
    margin: 8px 0 22px;
    border-radius: 24px;
    background: #14181E;
    color: white;
    min-height: 190px;
}

.pk-intro-copy {
    position: relative;
    z-index: 2;
    max-width: 570px;
}

.pk-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    color: #F28B76;
    font-size: .7rem;
    font-weight: 800;
    letter-spacing: .16em;
    text-transform: uppercase;
}

.pk-eyebrow:before {
    content: "";
    width: 23px;
    height: 2px;
    background: #D1452C;
}

.pk-intro h2 {
    margin: 12px 0 8px;
    color: #FFFFFF;
    font-size: clamp(1.8rem, 4vw, 2.7rem);
    font-weight: 850;
    letter-spacing: -.055em;
    line-height: 1.08;
}

.pk-intro h2 span {
    color: #F16A50;
}

.pk-intro p {
    max-width: 490px;
    color: #AEB6C4;
    font-size: .88rem;
    line-height: 1.7;
    margin: 0;
}

.pk-intro-art {
    position: absolute;
    right: 5%;
    top: 50%;
    width: 205px;
    height: 205px;
    transform: translateY(-50%);
    opacity: .14;
    object-fit: contain;
    filter: grayscale(1);
    pointer-events: none;
}

.pk-intro-count {
    display: flex;
    gap: 9px;
    flex-wrap: wrap;
    margin-top: 17px;
}

.pk-intro-count span {
    color: #DDE3ED;
    background: rgba(255,255,255,.07);
    border: 1px solid rgba(255,255,255,.12);
    padding: 7px 11px;
    border-radius: 9px;
    font-size: .72rem;
}

.pk-intro-count b {
    color: #F28B76;
}

/* ---------------------------------------------------------
   RED SEARCH STATION
--------------------------------------------------------- */

.pk-search-station {
    padding: 17px 20px 15px;
    border-radius: 17px;
    background: linear-gradient(115deg, #B93427, #D1452C 65%, #E45C3F);
    margin-bottom: 20px;
    box-shadow: 0 9px 22px rgba(209,69,44,.15);
}

.pk-search-heading {
    color: white;
    font-size: .9rem;
    font-weight: 850;
    margin-bottom: 3px;
}

.pk-search-caption {
    color: rgba(255,255,255,.76);
    font-size: .74rem;
    margin-bottom: 12px;
}

.st-key-pk-search-box div[data-baseweb="input"] > div {
    background: white !important;
    border: 0 !important;
    border-radius: 11px !important;
    min-height: 43px;
}

.st-key-pk-search-box input {
    color: #14181E !important;
}

.st-key-pk-search-box label {
    color: white !important;
}

.pk-search-station button {
    border-radius: 10px !important;
    font-weight: 750 !important;
}

.pk-favorites-title {
    margin: 15px 0 7px;
    color: rgba(255,255,255,.8);
    font-size: .65rem;
    letter-spacing: .13em;
    font-weight: 800;
    text-transform: uppercase;
}

/* ---------------------------------------------------------
   SECTION LABELS
--------------------------------------------------------- */

.pk-section-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    margin: 22px 0 12px;
}

.pk-section-heading h3 {
    margin: 0;
    font-size: 1rem;
    font-weight: 850;
    color: #14181E;
    letter-spacing: -.025em;
}

.pk-section-heading span {
    color: #9099A7;
    font-size: .7rem;
    font-weight: 700;
}

/* ---------------------------------------------------------
   MAIN POKEDEX LAYOUT
--------------------------------------------------------- */

.pk-main {
    display: grid;
    grid-template-columns: minmax(250px, .88fr) minmax(0, 1.5fr);
    gap: 19px;
    align-items: stretch;
}

.pk-card {
    background: white;
    border: 1px solid #E6EAF0;
    border-radius: 21px;
    overflow: hidden;
    box-shadow: 0 5px 18px rgba(20,24,30,.035);
}

/* ---------------------------------------------------------
   LEFT POKEMON DISPLAY
--------------------------------------------------------- */

.pk-showcase {
    position: relative;
    overflow: hidden;
    padding: 20px 20px 18px;
    background:
        radial-gradient(circle at 50% 36%, var(--tc-light, #F9E5DF), transparent 56%),
        #FFFFFF;
    border: 1px solid #E6EAF0;
    border-radius: 21px;
    text-align: center;
}

.pk-showcase:before {
    content: "";
    position: absolute;
    top: 72px;
    left: 50%;
    width: 220px;
    height: 220px;
    transform: translateX(-50%);
    border: 1px solid rgba(20,24,30,.045);
    border-radius: 50%;
}

.pk-showcase:after {
    content: "";
    position: absolute;
    top: 90px;
    left: 50%;
    width: 175px;
    height: 175px;
    transform: translateX(-50%);
    border: 1px dashed rgba(20,24,30,.07);
    border-radius: 50%;
}

.pk-showcase-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: relative;
    z-index: 2;
}

.pk-number {
    color: #858D9B;
    font-size: .85rem;
    font-weight: 850;
    letter-spacing: .06em;
}

.pk-number strong {
    color: var(--tc);
}

.pk-generation {
    padding: 6px 10px;
    background: rgba(20,24,30,.055);
    border-radius: 8px;
    color: #69717D;
    font-size: .66rem;
    font-weight: 800;
}

.pk-artwork-wrap {
    position: relative;
    display: grid;
    place-items: center;
    min-height: 265px;
    z-index: 1;
}

.pk-artwork {
    display: block;
    position: relative;
    width: 100%;
    max-width: 290px;
    height: 265px;
    object-fit: contain;
    filter: drop-shadow(0 15px 12px rgba(20,24,30,.16));
    transition: transform .3s ease, filter .3s ease;
}

.pk-artwork:hover {
    transform: translateY(-7px) scale(1.045);
    filter: drop-shadow(0 21px 15px rgba(20,24,30,.2));
}

.pk-name {
    position: relative;
    z-index: 2;
    color: #14181E;
    font-size: clamp(1.6rem, 3vw, 2.05rem);
    font-weight: 900;
    letter-spacing: -.055em;
    line-height: 1.1;
    margin-top: 2px;
}

.pk-genus {
    color: #858D9B;
    font-size: .79rem;
    margin: 6px 0 13px;
}

.pk-types {
    display: flex;
    justify-content: center;
    gap: 7px;
    flex-wrap: wrap;
}

.pk-type {
    display: inline-flex;
    align-items: center;
    padding: 6px 13px;
    border-radius: 8px;
    color: white;
    font-size: .68rem;
    font-weight: 850;
    letter-spacing: .035em;
    text-transform: uppercase;
}

.pk-vitals {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    margin-top: 21px;
    position: relative;
    z-index: 2;
}

.pk-vital {
    padding: 11px 5px;
    background: #F2F4F8;
    border-radius: 12px;
}

.pk-vital span {
    display: block;
    color: #89919E;
    font-size: .61rem;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: .07em;
}

.pk-vital b {
    display: block;
    margin-top: 5px;
    color: #20252D;
    font-size: .88rem;
    font-weight: 850;
}

/* ---------------------------------------------------------
   RIGHT INFORMATION PANEL
--------------------------------------------------------- */

.pk-information {
    display: flex;
    flex-direction: column;
    gap: 13px;
    min-width: 0;
}

.pk-info-panel {
    background: white;
    border: 1px solid #E6EAF0;
    border-radius: 17px;
    padding: 18px;
    box-shadow: 0 5px 18px rgba(20,24,30,.025);
}

.pk-panel-heading {
    display: flex;
    align-items: center;
    gap: 9px;
    margin-bottom: 13px;
    color: #171C24;
    font-size: .88rem;
    font-weight: 850;
}

.pk-panel-heading:before {
    content: "";
    width: 4px;
    height: 17px;
    border-radius: 5px;
    background: var(--tc);
}

.pk-entry {
    color: #626B78;
    font-size: .83rem;
    line-height: 1.8;
    margin: 0;
}

.pk-detail-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 15px 20px;
}

.pk-detail-item {
    min-width: 0;
}

.pk-detail-label {
    color: #9199A6;
    font-size: .64rem;
    font-weight: 800;
    letter-spacing: .07em;
    text-transform: uppercase;
}

.pk-detail-value {
    margin-top: 4px;
    color: #303640;
    font-size: .78rem;
    font-weight: 750;
    overflow-wrap: anywhere;
}

/* ---------------------------------------------------------
   BASE STATS
--------------------------------------------------------- */

.pk-stat-list {
    display: flex;
    flex-direction: column;
    gap: 12px;
}

.pk-stat-row {
    display: grid;
    grid-template-columns: 76px 31px minmax(0,1fr);
    align-items: center;
    gap: 9px;
}

.pk-stat-name {
    color: #68717E;
    font-size: .71rem;
    font-weight: 750;
}

.pk-stat-value {
    color: #252B34;
    font-size: .73rem;
    font-weight: 900;
    text-align: right;
}

.pk-stat-track {
    height: 8px;
    overflow: hidden;
    border-radius: 20px;
    background: #EDF0F5;
}

.pk-stat-fill {
    height: 100%;
    border-radius: inherit;
    transition: width .7s ease;
}

.pk-stat-total {
    display: flex;
    justify-content: space-between;
    padding-top: 12px;
    margin-top: 4px;
    border-top: 1px solid #E9EDF2;
    color: #6E7785;
    font-size: .74rem;
    font-weight: 800;
}

.pk-stat-total b {
    color: #14181E;
}

/* ---------------------------------------------------------
   TYPE MATCHUPS
--------------------------------------------------------- */

.pk-match-row {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin: 11px 0;
}

.pk-match-label {
    width: 78px;
    flex-shrink: 0;
    padding-top: 5px;
    color: #7C8592;
    font-size: .7rem;
    font-weight: 800;
}

.pk-match-chips {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
}

.pk-match-chip {
    display: inline-flex;
    align-items: center;
    gap: 4px;
    padding: 6px 9px;
    border-radius: 7px;
    color: white;
    font-size: .65rem;
    font-weight: 850;
    text-transform: uppercase;
}

.pk-match-chip small {
    font-size: .62rem;
}

/* ---------------------------------------------------------
   EVOLUTION
--------------------------------------------------------- */

.pk-evolution-panel {
    margin-top: 21px;
    padding: 22px;
    background: white;
    border: 1px solid #E6EAF0;
    border-radius: 21px;
    box-shadow: 0 5px 18px rgba(20,24,30,.03);
}

.pk-evolution {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 13px;
    flex-wrap: wrap;
}

.pk-evo-card {
    width: 145px;
    min-height: 180px;
    padding: 13px 10px;
    border-radius: 15px;
    background: #F5F6F9;
    border: 1px solid #E8EBF0;
    text-align: center;
    transition: transform .2s ease, box-shadow .2s ease;
}

.pk-evo-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 23px rgba(20,24,30,.09);
}

.pk-evo-card.now {
    background: #FFF3EF;
    border: 1px solid var(--tc);
    box-shadow: 0 0 0 2px rgba(209,69,44,.07);
}

.pk-evo-card img {
    width: 100px;
    height: 100px;
    object-fit: contain;
}

.pk-evo-name {
    color: #242A33;
    font-size: .8rem;
    font-weight: 850;
}

.pk-evo-id {
    color: #969EAA;
    font-size: .66rem;
    margin-top: 3px;
}

.pk-evo-how {
    color: var(--tc);
    font-size: .64rem;
    font-weight: 800;
    margin-top: 8px;
    min-height: 16px;
}

.pk-evo-arrow {
    color: #B1B9C4;
    font-size: 1.6rem;
    font-weight: 400;
}

/* ---------------------------------------------------------
   RESPONSIVE
--------------------------------------------------------- */

@media(max-width: 800px) {
    .pk-main {
        grid-template-columns: 1fr;
    }

    .pk-showcase {
        max-width: 100%;
    }

    .pk-artwork-wrap {
        min-height: 230px;
    }

    .pk-artwork {
        height: 230px;
    }
}

@media(max-width: 550px) {
    .pk-intro {
        padding: 24px 20px;
    }

    .pk-intro-art {
        right: -25px;
        width: 160px;
        opacity: .1;
    }

    .pk-info-panel {
        padding: 15px;
    }

    .pk-detail-grid {
        gap: 13px;
    }

    .pk-evolution {
        gap: 7px;
    }

    .pk-evo-card {
        width: 125px;
    }

    .pk-stat-row {
        grid-template-columns: 65px 28px minmax(0,1fr);
    }
}

@media(prefers-reduced-motion: reduce) {
    .pk-artwork,
    .pk-evo-card,
    .pk-stat-fill {
        transition: none;
    }
}

</style>
"""


# ============================================================
# API
# ============================================================

@st.cache_data(ttl=86400)
def api_get(path):
    response = requests.get(f"{API}/{path}", timeout=20)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=86400)
def get_pokemon_list():
    return api_get("pokemon-species/?limit=2000")["results"]


@st.cache_data(ttl=86400)
def get_pokemon_species(name):
    return api_get(f"pokemon-species/{name.lower()}")


@st.cache_data(ttl=86400)
def get_pokemon_details(name):
    return api_get(f"pokemon/{name.lower()}")


@st.cache_data(ttl=86400)
def get_evolution_chain(url):
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=86400)
def get_type_relations(type_name):
    relations = api_get(f"type/{type_name}")["damage_relations"]
    return {
        key: [item["name"] for item in value]
        for key, value in relations.items()
    }


# ============================================================
# HELPERS
# ============================================================

def pretty(name):
    return name.replace("-", " ").title()


def esc(value):
    return html.escape(str(value))


def species_id(url):
    match = re.search(r"/(\d+)/?$", url or "")
    return int(match.group(1)) if match else None


def generation_label(species):
    generation = species.get("generation", {}).get("name", "")
    return generation.replace("generation-", "Generation ").upper()


def artwork_url(pokemon, shiny=False):
    sprites = pokemon.get("sprites", {})
    official = sprites.get("other", {}).get("official-artwork", {})

    if shiny:
        return (
            official.get("front_shiny")
            or sprites.get("front_shiny")
            or official.get("front_default")
        )

    return (
        official.get("front_default")
        or sprites.get("front_default")
    )


def english_entry(species):
    entries = [
        re.sub(
            r"\s+",
            " ",
            entry["flavor_text"].replace("\x0c", " ").replace("\n", " ")
        ).strip()
        for entry in species.get("flavor_text_entries", [])
        if entry["language"]["name"] == "en"
    ]

    return entries[-1] if entries else "No Pokédex entry available."


def english_genus(species):
    for entry in species.get("genera", []):
        if entry["language"]["name"] == "en":
            return entry["genus"]

    return "Pokémon"


def default_variety(species, fallback):
    for variety in species.get("varieties", []):
        if variety.get("is_default"):
            return variety["pokemon"]["name"]

    return fallback


def get_english_names(species):
    for entry in species.get("names", []):
        if entry["language"]["name"] == "en":
            return entry["name"]

    return pretty(species["name"])


def badge(type_name):
    color = TYPE_COLORS.get(type_name, "#64748B")

    return (
        f'<span class="pk-type" '
        f'style="background:{color}">'
        f'{esc(type_name)}</span>'
    )


def get_matchups(types):
    multipliers = {name: 1.0 for name in TYPE_COLORS}

    for type_name in types:
        relations = get_type_relations(type_name)

        for attacker in relations["double_damage_from"]:
            multipliers[attacker] = multipliers.get(attacker, 1) * 2

        for attacker in relations["half_damage_from"]:
            multipliers[attacker] = multipliers.get(attacker, 1) * .5

        for attacker in relations["no_damage_from"]:
            multipliers[attacker] = 0

    weak = sorted(
        [(t, m) for t, m in multipliers.items() if m > 1],
        key=lambda x: -x[1]
    )

    resist = sorted(
        [(t, m) for t, m in multipliers.items() if 0 < m < 1],
        key=lambda x: x[1]
    )

    immune = [(t, m) for t, m in multipliers.items() if m == 0]

    return weak, resist, immune


def describe_evolution(details):
    if not details:
        return "Special evolution"

    descriptions = []

    for detail in details:
        parts = []

        if detail.get("min_level"):
            parts.append(f"Level {detail['min_level']}")

        if detail.get("item"):
            parts.append(pretty(detail["item"]["name"]))

        if detail.get("held_item"):
            parts.append(f"Holding {pretty(detail['held_item']['name'])}")

        if detail.get("min_happiness"):
            parts.append("High friendship")

        if detail.get("min_beauty"):
            parts.append("High beauty")

        if detail.get("known_move"):
            parts.append(f"Knows {pretty(detail['known_move']['name'])}")

        if detail.get("known_move_type"):
            parts.append(f"Knows a {pretty(detail['known_move_type']['name'])} move")

        if detail.get("time_of_day"):
            parts.append(detail["time_of_day"].title())

        if detail.get("location"):
            parts.append(pretty(detail["location"]["name"]))

        if detail.get("gender") == 1:
            parts.append("Female")

        if detail.get("gender") == 2:
            parts.append("Male")

        if detail.get("relative_physical_stats") is not None:
            value = detail["relative_physical_stats"]
            parts.append(
                "Attack > Defense" if value > 0
                else "Attack < Defense" if value < 0
                else "Attack = Defense"
            )

        trigger = (detail.get("trigger") or {}).get("name")

        if not parts and trigger:
            parts.append(pretty(trigger))

        descriptions.append(" · ".join(parts) if parts else "Special condition")

    return " / ".join(descriptions)


def evolution_stages(chain):
    stages = []
    current_level = [(chain, "")]

    while current_level:
        stage = []
        next_level = []

        for node, condition in current_level:
            stage.append({
                "name": node["species"]["name"],
                "id": species_id(node["species"]["url"]),
                "how": condition,
            })

            for child in node.get("evolves_to", []):
                next_level.append((
                    child,
                    describe_evolution(child.get("evolution_details", []))
                ))

        stages.append(stage)
        current_level = next_level

    return stages


# ============================================================
# HTML COMPONENTS
# ============================================================

def intro_html(total):
    return f"""
    <div class="pk-root">
        <section class="pk-intro">
            <div class="pk-intro-copy">
                <div class="pk-eyebrow">The Pokémon collection</div>

                <h2>
                    Discover the world of
                    <span>Pokémon.</span>
                </h2>

                <p>
                    Explore species, uncover their characteristics,
                    study their strengths, and follow their evolutionary
                    journeys.
                </p>

                <div class="pk-intro-count">
                    <span><b>{total:,}</b> species indexed</span>
                    <span><b>18</b> elemental types</span>
                    <span>Powered by PokéAPI</span>
                </div>
            </div>

            <img
                class="pk-intro-art"
                src="{SPRITES}/other/official-artwork/25.png"
                alt=""
            >
        </section>
    </div>
    """


def portrait_html(pokemon, species, types, shiny):
    image = artwork_url(pokemon, shiny)

    if not image:
        image = ""

    primary = TYPE_COLORS.get(types[0], "#D1452C")
    generation = generation_label(species)

    if image:
        artwork = f"""
        <img
            class="pk-artwork"
            src="{esc(image)}"
            alt="{esc(pretty(species['name']))}"
        >
        """
    else:
        artwork = """
        <div style="color:#8A929F">
            Artwork unavailable
        </div>
        """

    return f"""
    <div class="pk-root">
        <section class="pk-showcase"
            style="--tc:{primary};
                   --tc-light:{primary}20;">

            <div class="pk-showcase-top">
                <div class="pk-number">
                    NO. <strong>{species['id']:04d}</strong>
                    {' ✨' if shiny else ''}
                </div>

                <div class="pk-generation">
                    {esc(generation)}
                </div>
            </div>

            <div class="pk-artwork-wrap">
                {artwork}
            </div>

            <div class="pk-name">
                {esc(pretty(species['name']))}
            </div>

            <div class="pk-genus">
                {esc(english_genus(species))}
            </div>

            <div class="pk-types">
                {''.join(badge(t) for t in types)}
            </div>

            <div class="pk-vitals">
                <div class="pk-vital">
                    <span>Height</span>
                    <b>{pokemon['height'] / 10:g} m</b>
                </div>

                <div class="pk-vital">
                    <span>Weight</span>
                    <b>{pokemon['weight'] / 10:g} kg</b>
                </div>

                <div class="pk-vital">
                    <span>Base EXP</span>
                    <b>{pokemon.get('base_experience') or '—'}</b>
                </div>
            </div>
        </section>
    </div>
    """


def entry_html(species):
    return f"""
    <div class="pk-info-panel">
        <div class="pk-panel-heading">
            Pokédex entry
        </div>

        <p class="pk-entry">
            {esc(english_entry(species))}
        </p>
    </div>
    """


def details_html(pokemon, species):
    abilities = ", ".join(
        pretty(item["ability"]["name"])
        + (" (Hidden)" if item["is_hidden"] else "")
        for item in pokemon.get("abilities", [])
    ) or "Unknown"

    rate = species.get("gender_rate", -1)

    if rate == -1:
        gender = "Genderless"
    else:
        female = rate / 8 * 100
        male = 100 - female
        gender = f"♂ {male:g}% · ♀ {female:g}%"

    egg_groups = ", ".join(
        pretty(group["name"])
        for group in species.get("egg_groups", [])
    ) or "Unknown"

    habitat = species.get("habitat")
    color = species.get("color")

    details = [
        ("Abilities", abilities),
        ("Gender ratio", gender),
        ("Egg groups", egg_groups),
        ("Capture rate", species.get("capture_rate", "Unknown")),
        ("Growth rate", pretty(species["growth_rate"]["name"])
         if species.get("growth_rate") else "Unknown"),
        ("Habitat", pretty(habitat["name"]) if habitat else "Unknown"),
        ("Pokédex color", pretty(color["name"]) if color else "Unknown"),
        ("Base happiness", species.get("base_happiness", "Unknown")),
    ]

    cells = "".join(
        f"""
        <div class="pk-detail-item">
            <div class="pk-detail-label">{esc(label)}</div>
            <div class="pk-detail-value">{esc(value)}</div>
        </div>
        """
        for label, value in details
    )

    return f"""
    <div class="pk-info-panel">
        <div class="pk-panel-heading">
            Pokémon characteristics
        </div>

        <div class="pk-detail-grid">
            {cells}
        </div>
    </div>
    """


def stats_html(stats):
    rows = []
    total = 0

    for stat in stats:
        value = stat["base_stat"]
        total += value

        label = STAT_LABELS.get(
            stat["stat"]["name"],
            pretty(stat["stat"]["name"])
        )

        color = (
            "#D1452C" if value < 50
            else "#E6A23C" if value < 80
            else "#97AF73" if value < 110
            else "#4C68C3"
        )

        rows.append(f"""
        <div class="pk-stat-row">
            <div class="pk-stat-name">{esc(label)}</div>

            <div class="pk-stat-value">{value}</div>

            <div class="pk-stat-track">
                <div class="pk-stat-fill"
                     style="width:{min(value / 255 * 100, 100):.1f}%;
                            background:{color}">
                </div>
            </div>
        </div>
        """)

    return f"""
    <div class="pk-info-panel">
        <div class="pk-panel-heading">
            Base statistics
        </div>

        <div class="pk-stat-list">
            {''.join(rows)}
        </div>

        <div class="pk-stat-total">
            <span>Total base stats</span>
            <b>{total} / 720</b>
        </div>
    </div>
    """


def matchups_html(types):
    weak, resist, immune = get_matchups(types)

    def matchup_row(label, entries):
        if not entries:
            return ""

        chips = "".join(
            f"""
            <span class="pk-match-chip"
                  style="background:{TYPE_COLORS.get(name, '#64748B')}">
                {esc(name)}
                <small>×{multiplier:g}</small>
            </span>
            """
            for name, multiplier in entries
        )

        return f"""
        <div class="pk-match-row">
            <div class="pk-match-label">{label}</div>
            <div class="pk-match-chips">{chips}</div>
        </div>
        """

    return f"""
    <div class="pk-info-panel">
        <div class="pk-panel-heading">
            Type effectiveness
        </div>

        {matchup_row("Weak to", weak)}
        {matchup_row("Resists", resist)}
        {matchup_row("Immune to", immune)}

        <div style="font-size:.66rem;color:#929BA8;margin-top:12px">
            Multipliers show incoming damage effectiveness.
        </div>
    </div>
    """


def evolution_html(stages, current):
    if not stages:
        return """
        <div class="pk-evolution-panel">
            <div class="pk-panel-heading">Evolution journey</div>
            <p class="pk-entry">Evolution information unavailable.</p>
        </div>
        """

    if len(stages) == 1 and len(stages[0]) == 1:
        return """
        <div class="pk-evolution-panel">
            <div class="pk-panel-heading">Evolution journey</div>
            <p class="pk-entry">
                This Pokémon does not evolve.
            </p>
        </div>
        """

    elements = []

    for stage_index, stage in enumerate(stages):
        for member in stage:
            pokemon_id = member["id"]

            if pokemon_id is None:
                continue

            is_current = member["name"] == current

            elements.append(f"""
            <div class="pk-evo-card {'now' if is_current else ''}">
                <img
                    src="{SPRITES}/other/official-artwork/{pokemon_id}.png"
                    alt="{esc(pretty(member['name']))}"
                    loading="lazy"
                >

                <div class="pk-evo-name">
                    {esc(pretty(member['name']))}
                </div>

                <div class="pk-evo-id">
                    #{pokemon_id:04d}
                </div>

                <div class="pk-evo-how">
                    {esc(member['how']) if member['how'] else
                     ('Current selection' if is_current else 'Base form')}
                </div>
            </div>
            """)

        if stage_index < len(stages) - 1:
            elements.append(
                '<div class="pk-evo-arrow">→</div>'
            )

    return f"""
    <div class="pk-root">
        <section class="pk-evolution-panel">
            <div class="pk-section-heading">
                <h3>Evolution journey</h3>
                <span>Evolution family</span>
            </div>

            <div class="pk-evolution">
                {''.join(elements)}
            </div>
        </section>
    </div>
    """


# ============================================================
# CALLBACKS
# ============================================================

def set_query(value):
    st.session_state.pk_query = str(value)


def random_pokemon(count):
    st.session_state.pk_query = str(random.randint(1, count))


# ============================================================
# PAGE HEADER
# KEEP THE ENGINEER'S HUB HEADER INTACT
# ============================================================

setup_page(
    "pokemon",
    "Pokémon Encyclopedia",
    "A field guide to species, abilities, and evolutionary paths.",
    "⚡"
)


# ============================================================
# PAGE RENDERER
# ============================================================

def render_page():

    try:
        pokemon_list = get_pokemon_list()

        # ----------------------------------------------------
        # DESIGN
        # ----------------------------------------------------

        st.markdown(PK_CSS, unsafe_allow_html=True)

        st.markdown(
            intro_html(len(pokemon_list)),
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # SEARCH STATION
        # ----------------------------------------------------

        st.markdown(
            """
            <div class="pk-search-station">
                <div class="pk-search-heading">
                    Pokédex Search Station
                </div>

                <div class="pk-search-caption">
                    Discover Pokémon by their name or National
                    Pokédex number.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.session_state.setdefault("pk_query", "pikachu")

        search_col, random_col = st.columns(
            [4, 1],
            vertical_alignment="bottom"
        )

        with search_col:
            search = st.text_input(
                "Search Pokémon",
                key="pk_query",
                placeholder="Enter a Pokémon name or number...",
                label_visibility="collapsed"
            ).strip().lower()

        with random_col:
            st.button(
                "🎲 Random",
                on_click=random_pokemon,
                args=(len(pokemon_list),),
                width="stretch",
                key="pk_random"
            )

        # ----------------------------------------------------
        # QUICK PICKS
        # ----------------------------------------------------

        st.markdown(
            '<div class="pk-favorites-title">Popular Pokémon</div>',
            unsafe_allow_html=True
        )

        quick_columns = st.columns(6)

        for column, name in zip(quick_columns, QUICK_PICKS):
            column.button(
                name,
                key=f"pk_pick_{name}",
                on_click=set_query,
                args=(name.lower(),),
                width="stretch"
            )

        if not search:
            st.info("Search for a Pokémon to begin exploring.")
            return

        # ----------------------------------------------------
        # SEARCH RESOLUTION
        # ----------------------------------------------------

        selected = None

        if search.isdigit():
            number = int(search)

            if 1 <= number <= len(pokemon_list):
                selected = pokemon_list[number - 1]["name"]

        else:
            matches = [
                item["name"]
                for item in pokemon_list
                if search in item["name"]
            ]

            if search in matches:
                selected = search

            elif len(matches) == 1:
                selected = matches[0]

            elif matches:
                selected = st.selectbox(
                    "Choose a matching Pokémon",
                    matches[:30],
                    format_func=pretty,
                    key="pk_match_select"
                )

        if not selected:
            st.warning(
                "Pokémon not found. Check the spelling or Pokédex number."
            )
            return

        # ----------------------------------------------------
        # FETCH DATA
        # ----------------------------------------------------

        species = get_pokemon_species(selected)

        pokemon_name = default_variety(species, selected)
        pokemon = get_pokemon_details(pokemon_name)

        types = [
            item["type"]["name"]
            for item in pokemon["types"]
        ]

        primary = TYPE_COLORS.get(types[0], "#D1452C")

        st.markdown(
            f"""
            <style>
            :root {{
                --tc: {primary};
            }}
            </style>
            """,
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # POKÉMON SHOWCASE
        # ----------------------------------------------------

        st.markdown(
            """
            <div class="pk-section-heading">
                <h3>Pokémon profile</h3>
                <span>National Pokédex</span>
            </div>
            """,
            unsafe_allow_html=True
        )

        left, right = st.columns(
            [0.9, 1.5],
            gap="large"
        )

        with left:

            shiny = st.toggle(
                "✨ Shiny Pokémon",
                key="pk_shiny"
            )

            st.markdown(
                portrait_html(
                    pokemon,
                    species,
                    types,
                    shiny
                ),
                unsafe_allow_html=True
            )

            # PREVIOUS / NEXT

            number = species["id"]

            previous_col, next_col = st.columns(2)

            previous_col.button(
                "← Previous",
                key="pk_previous",
                on_click=set_query,
                args=(number - 1,),
                disabled=number <= 1,
                width="stretch"
            )

            next_col.button(
                "Next →",
                key="pk_next",
                on_click=set_query,
                args=(number + 1,),
                disabled=number >= len(pokemon_list),
                width="stretch"
            )

            # CRY PLAYER

            cry = (pokemon.get("cries") or {}).get("latest")

            if cry:
                st.markdown(
                    """
                    <div style="
                        text-align:center;
                        color:#858D9B;
                        font-size:.7rem;
                        font-weight:800;
                        margin:15px 0 5px;
                        letter-spacing:.08em;
                        text-transform:uppercase;">
                        Pokémon cry
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.audio(cry)

        # ----------------------------------------------------
        # EVOLUTION DATA
        # ----------------------------------------------------

        evolution_url = species.get(
            "evolution_chain", {}
        ).get("url")

        stages = []

        if evolution_url:
            chain_data = get_evolution_chain(evolution_url)
            stages = evolution_stages(chain_data["chain"])

        # ----------------------------------------------------
        # RIGHT INFORMATION
        # ----------------------------------------------------

        with right:

            st.markdown(
                entry_html(species),
                unsafe_allow_html=True
            )

            st.markdown(
                details_html(pokemon, species),
                unsafe_allow_html=True
            )

            st.markdown(
                stats_html(pokemon["stats"]),
                unsafe_allow_html=True
            )

            st.markdown(
                matchups_html(types),
                unsafe_allow_html=True
            )

        # ----------------------------------------------------
        # EVOLUTION FAMILY
        # ----------------------------------------------------

        st.markdown(
            evolution_html(stages, species["name"]),
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # EVOLUTION NAVIGATION
        # ----------------------------------------------------

        family = [
            member
            for stage in stages
            for member in stage
            if member["name"] != species["name"]
        ]

        if family:

            st.markdown(
                """
                <div class="pk-section-heading">
                    <h3>Explore this evolution family</h3>
                    <span>Quick navigation</span>
                </div>
                """,
                unsafe_allow_html=True
            )

            family_columns = st.columns(
                min(len(family), 6)
            )

            for index, member in enumerate(family[:12]):

                family_columns[index % len(family_columns)].button(
                    pretty(member["name"]),
                    key=f"pk_family_{member['name']}",
                    on_click=set_query,
                    args=(member["name"],),
                    width="stretch"
                )

    except requests.RequestException:
        st.error(
            "Unable to retrieve Pokémon information. "
            "Please check your internet connection and try again."
        )

    except (KeyError, ValueError, IndexError, TypeError):
        st.error(
            "Unable to display this Pokémon's information. "
            "Please try another entry."
        )


# ============================================================
# OPTIONAL JAVASCRIPT ENHANCEMENTS
# ============================================================

def inject_pokemon_javascript():
    script = """
    <script>
    (() => {
        if (window.__pokemonDexEffects) return;
        window.__pokemonDexEffects = true;

        const enhance = () => {
            const artwork = document.querySelectorAll(".pk-artwork");

            artwork.forEach((image) => {
                if (image.dataset.enhanced) return;
                image.dataset.enhanced = "true";

                image.addEventListener("mouseenter", () => {
                    image.style.transform = "translateY(-7px) scale(1.045)";
                });

                image.addEventListener("mouseleave", () => {
                    image.style.transform = "";
                });
            });
        };

        enhance();

        const observer = new MutationObserver(enhance);
        observer.observe(document.body, {
            childList: true,
            subtree: true
        });
    })();
    </script>
    """

    try:
        st.html(script, unsafe_allow_javascript=True)
    except (AttributeError, TypeError):
        # Older Streamlit versions simply skip optional JS.
        pass


# ============================================================
# EXECUTION
# ============================================================

render_page()
inject_pokemon_javascript()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:25px 0 5px;
        color:#929BA8;
        font-size:.68rem;">
        Pokémon data provided by PokéAPI.
        Pokémon and related names are trademarks of their
        respective owners.
    </div>
    """,
    unsafe_allow_html=True
)
