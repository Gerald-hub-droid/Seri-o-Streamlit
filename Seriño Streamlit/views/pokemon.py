
import html
import random
import requests
import streamlit as st

from core.ui import setup_page


# ============================================================
# CONFIGURATION
# ============================================================

API = "https://pokeapi.co/api/v2"
SPRITE = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon"

TYPE_COLORS = {
    "normal": "#A8A77A",
    "fire": "#EE8130",
    "water": "#6390F0",
    "electric": "#F7D02C",
    "grass": "#7AC74C",
    "ice": "#96D9D6",
    "fighting": "#C22E28",
    "poison": "#A33EA1",
    "ground": "#E2BF65",
    "flying": "#A98FF3",
    "psychic": "#F95587",
    "bug": "#A6B91A",
    "rock": "#B6A136",
    "ghost": "#735797",
    "dragon": "#6F35FC",
    "dark": "#705746",
    "steel": "#B7B7CE",
    "fairy": "#D685AD",
}

STAT_LABELS = {
    "hp": "HP",
    "attack": "Attack",
    "defense": "Defense",
    "special-attack": "Sp. Attack",
    "special-defense": "Sp. Defense",
    "speed": "Speed",
}

GENERATIONS = {
    "All Generations": (1, 1025),
    "Generation I": (1, 151),
    "Generation II": (152, 251),
    "Generation III": (252, 386),
    "Generation IV": (387, 493),
    "Generation V": (494, 649),
    "Generation VI": (650, 721),
    "Generation VII": (722, 809),
    "Generation VIII": (810, 905),
    "Generation IX": (906, 1025),
}

POKEMON_TYPES = list(TYPE_COLORS.keys())


# ============================================================
# PAGE HEADER
# ============================================================

setup_page(
    "pokemon",
    "Pokémon Encyclopedia",
    "A field guide to species, abilities, and evolutionary paths.",
    "⚡",
)


# ============================================================
# API
# ============================================================

@st.cache_data(ttl=3600, show_spinner=False)
def api_get(endpoint):
    response = requests.get(
        f"{API}/{endpoint.strip('/')}/",
        timeout=20,
    )
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=3600, show_spinner=False)
def get_pokemon_list():
    data = api_get("pokemon?limit=1025")
    return data["results"]


@st.cache_data(ttl=3600, show_spinner=False)
def get_pokemon_details(identifier):
    return api_get(f"pokemon/{identifier}")


@st.cache_data(ttl=3600, show_spinner=False)
def get_species(identifier):
    return api_get(f"pokemon-species/{identifier}")


@st.cache_data(ttl=3600, show_spinner=False)
def get_evolution_chain(url):
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=3600, show_spinner=False)
def get_type_data(type_name):
    return api_get(f"type/{type_name}")


# ============================================================
# HELPERS
# ============================================================

def pretty(value):
    return str(value).replace("-", " ").title()


def safe_text(value):
    return html.escape(str(value))


def artwork_url(pokemon_id, shiny=False):
    if shiny:
        return (
            "https://raw.githubusercontent.com/PokeAPI/"
            f"sprites/master/sprites/pokemon/other/official-artwork/shiny/{pokemon_id}.png"
        )

    return (
        "https://raw.githubusercontent.com/PokeAPI/"
        f"sprites/master/sprites/pokemon/other/official-artwork/{pokemon_id}.png"
    )


def type_badge(type_name):
    color = TYPE_COLORS.get(type_name, "#64748b")

    return f"""
    <span style="
        display:inline-block;
        background:{color};
        color:#ffffff;
        padding:5px 13px;
        border-radius:30px;
        font-size:11px;
        font-weight:800;
        letter-spacing:1px;
        text-transform:uppercase;
        margin:3px 4px 3px 0;
    ">{safe_text(type_name)}</span>
    """


def get_dex_id(pokemon):
    return pokemon.get("id", 0)


def get_flavor_text(species):
    entries = species.get("flavor_text_entries", [])

    for entry in entries:
        if entry.get("language", {}).get("name") == "en":
            return (
                entry.get("flavor_text", "")
                .replace("\n", " ")
                .replace("\f", " ")
            )

    return "No Pokédex description is currently available."


def get_genus(species):
    for entry in species.get("genera", []):
        if entry.get("language", {}).get("name") == "en":
            return entry.get("genus", "")

    return "Unknown Pokémon"


def get_abilities(pokemon):
    abilities = []

    for item in pokemon.get("abilities", []):
        name = pretty(item["ability"]["name"])

        if item.get("is_hidden"):
            name += " · Hidden Ability"

        abilities.append(name)

    return abilities


def get_evolution_names(chain):
    result = []

    def walk(node):
        if not node:
            return

        result.append(node["species"]["name"])

        for child in node.get("evolves_to", []):
            walk(child)

    walk(chain)
    return result


def get_matchups(type_names):
    incoming = {}

    for type_name in type_names:
        relations = get_type_data(type_name)["damage_relations"]

        for relation, multiplier in [
            ("double_damage_from", 2),
            ("half_damage_from", 0.5),
            ("no_damage_from", 0),
        ]:
            for item in relations.get(relation, []):
                name = item["name"]
                incoming[name] = incoming.get(name, 1) * multiplier

    strong = []
    weak = []
    resistant = []
    immune = []

    for name, multiplier in incoming.items():
        if multiplier == 0:
            immune.append(name)
        elif multiplier >= 2:
            weak.append((name, multiplier))
        elif multiplier < 1:
            resistant.append((name, multiplier))

    return {
        "weak": sorted(weak),
        "resistant": sorted(resistant),
        "immune": sorted(immune),
    }


def render_stat(name, value):
    percentage = min((value / 255) * 100, 100)

    if value >= 120:
        color = "#52d69a"
    elif value >= 80:
        color = "#68a9ff"
    elif value >= 50:
        color = "#f3bd58"
    else:
        color = "#ef7777"

    st.markdown(
        f"""
        <div class="stat-row">
            <div class="stat-name">{safe_text(name)}</div>
            <div class="stat-value">{value}</div>
            <div class="stat-track">
                <div class="stat-fill"
                     style="width:{percentage}%;background:{color};">
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_evolution_node(name, selected_name):
    try:
        pokemon = get_pokemon_details(name)
        pokemon_id = pokemon["id"]
        image_url = artwork_url(pokemon_id)

        selected = name == selected_name
        border = "#78aaff" if selected else "rgba(255,255,255,0.10)"
        background = "rgba(88,145,255,0.14)" if selected else "rgba(255,255,255,0.035)"

        st.markdown(
            f"""
            <div class="evolution-node"
                 style="border-color:{border};background:{background};">
                <img src="{image_url}" alt="{safe_text(name)}">
                <div class="evolution-number">#{pokemon_id:03d}</div>
                <div class="evolution-name">{safe_text(pretty(name))}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button(
            f"View {pretty(name)}",
            key=f"evolution_{name}",
            use_container_width=True,
        ):
            st.session_state.pk_selected = name
            st.rerun()

    except Exception:
        st.caption(pretty(name))


# ============================================================
# PAGE STYLING
# ============================================================

def inject_styles():
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(ellipse at 12% 5%,
                    rgba(43, 89, 160, .18), transparent 35%),
                radial-gradient(ellipse at 90% 18%,
                    rgba(108, 66, 165, .13), transparent 32%),
                #0b1020;
        }

        .block-container {
            max-width: 1500px;
            padding-top: 1.5rem;
            padding-bottom: 4rem;
        }

        .pk-intro {
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(255,255,255,.10);
            border-radius: 25px;
            padding: 30px 34px;
            margin: 8px 0 25px 0;
            background:
                radial-gradient(circle at 85% 30%,
                    rgba(88,145,255,.25), transparent 30%),
                linear-gradient(120deg,#17294b,#111a32 55%,#211c40);
        }

        .pk-eyebrow {
            color: #8fb9ff;
            font-size: 11px;
            font-weight: 900;
            letter-spacing: 3px;
            text-transform: uppercase;
        }

        .pk-intro h1 {
            color: #f5f8ff;
            font-size: clamp(30px,4vw,48px);
            line-height: 1.05;
            margin: 10px 0;
            font-weight: 900;
        }

        .pk-intro p {
            color: #aab9d2;
            max-width: 620px;
            font-size: 14px;
            line-height: 1.7;
            margin: 0;
        }

        .pk-section {
            margin: 30px 0 16px 0;
        }

        .pk-section-label {
            color: #83adf6;
            font-size: 10px;
            font-weight: 900;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            margin-bottom: 5px;
        }

        .pk-section-title {
            color: #f3f6ff;
            font-size: 25px;
            font-weight: 850;
            margin: 0 0 5px 0;
        }

        .pk-section-subtitle {
            color: #8999b5;
            font-size: 12px;
            margin-bottom: 15px;
        }

        .feature-card {
            border: 1px solid rgba(255,255,255,.10);
            border-radius: 25px;
            padding: 24px;
            background: linear-gradient(145deg,
                rgba(30,48,82,.96),
                rgba(17,25,46,.96));
            min-height: 320px;
        }

        .feature-number {
            color: #91baff;
            font-size: 12px;
            font-weight: 900;
            letter-spacing: 2px;
        }

        .feature-name {
            color: #ffffff;
            font-size: clamp(27px,3vw,42px);
            font-weight: 950;
            line-height: 1.05;
            margin: 7px 0;
        }

        .feature-genus {
            color: #a8b7d0;
            font-size: 13px;
            margin-bottom: 13px;
        }

        .feature-description {
            color: #b9c6dc;
            font-size: 13px;
            line-height: 1.75;
            margin-top: 14px;
        }

        .feature-art {
            width: 100%;
            max-height: 300px;
            object-fit: contain;
            filter: drop-shadow(0 15px 22px rgba(0,0,0,.35));
        }

        .info-card {
            background: rgba(255,255,255,.035);
            border: 1px solid rgba(255,255,255,.085);
            border-radius: 17px;
            padding: 17px;
            min-height: 85px;
        }

        .info-label {
            color: #8799b8;
            font-size: 10px;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            font-weight: 800;
        }

        .info-value {
            color: #f2f5ff;
            font-size: 19px;
            font-weight: 850;
            margin-top: 7px;
        }

        .stat-row {
            display: grid;
            grid-template-columns: 115px 42px 1fr;
            align-items: center;
            gap: 12px;
            margin: 13px 0;
        }

        .stat-name {
            color: #aab8d0;
            font-size: 12px;
            font-weight: 700;
        }

        .stat-value {
            color: #f4f6ff;
            font-size: 13px;
            font-weight: 900;
            text-align: right;
        }

        .stat-track {
            height: 8px;
            background: rgba(255,255,255,.08);
            border-radius: 20px;
            overflow: hidden;
        }

        .stat-fill {
            height: 100%;
            border-radius: 20px;
        }

        .evolution-node {
            border: 1px solid;
            border-radius: 18px;
            padding: 12px;
            text-align: center;
        }

        .evolution-node img {
            width: 100%;
            height: 125px;
            object-fit: contain;
        }

        .evolution-number {
            color: #86a9e6;
            font-size: 10px;
            font-weight: 900;
        }

        .evolution-name {
            color: #f3f5ff;
            font-size: 13px;
            font-weight: 850;
            margin-top: 4px;
        }

        .matchup-chip {
            display: inline-block;
            padding: 7px 11px;
            margin: 4px;
            border-radius: 9px;
            background: rgba(255,255,255,.07);
            color: #e5ebf8;
            font-size: 11px;
            font-weight: 750;
        }

        .dex-card {
            background: linear-gradient(145deg,
                rgba(29,43,69,.96),
                rgba(16,24,42,.96));
            border: 1px solid rgba(255,255,255,.09);
            border-radius: 17px;
            padding: 12px 10px;
            text-align: center;
            min-height: 175px;
        }

        .dex-card img {
            width: 100%;
            height: 115px;
            object-fit: contain;
        }

        .dex-id {
            color: #83a9e7;
            font-size: 10px;
            font-weight: 900;
        }

        .dex-name {
            color: #f2f5ff;
            font-size: 13px;
            font-weight: 850;
            margin-top: 4px;
        }

        .stButton > button {
            border-radius: 10px;
            font-weight: 750;
            border: 1px solid rgba(130,170,240,.25);
            transition: .2s ease;
        }

        .stButton > button:hover {
            border-color: #82adff;
            color: #a9c8ff;
            transform: translateY(-1px);
        }

        div[data-testid="stImage"] img {
            object-fit: contain;
        }

        div[data-testid="stTabs"] button {
            font-weight: 750;
        }

        hr {
            border-color: rgba(255,255,255,.09);
        }

        @media(max-width:700px) {
            .pk-intro {
                padding: 23px;
            }

            .stat-row {
                grid-template-columns: 85px 32px 1fr;
                gap: 8px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# SESSION STATE
# ============================================================

def initialize_state():
    defaults = {
        "pk_selected": "pikachu",
        "pk_shiny": False,
        "pk_query": "",
        "pk_type_filter": "All Types",
        "pk_generation": "All Generations",
        "pk_visible_count": 24,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# ============================================================
# COLLECTION FILTERING
# ============================================================

def get_filtered_pokemon():
    pokemon_list = get_pokemon_list()

    query = st.session_state.pk_query.strip().lower()
    generation = st.session_state.pk_generation
    type_filter = st.session_state.pk_type_filter

    minimum, maximum = GENERATIONS[generation]

    filtered = []

    for item in pokemon_list:
        name = item["name"]
        pokemon_id = int(item["url"].rstrip("/").split("/")[-1])

        if pokemon_id < minimum or pokemon_id > maximum:
            continue

        if query:
            if query.isdigit():
                if pokemon_id != int(query):
                    continue
            elif query not in name.lower():
                continue

        filtered.append({
            "name": name,
            "id": pokemon_id,
        })

    if type_filter != "All Types":
        type_data = get_type_data(type_filter.lower())

        valid_names = {
            item["pokemon"]["name"]
            for item in type_data["pokemon"]
        }

        filtered = [
            item for item in filtered
            if item["name"] in valid_names
        ]

    return filtered


# ============================================================
# COLLECTION CARD
# ============================================================

def render_collection_card(item):
    name = item["name"]
    pokemon_id = item["id"]

    st.markdown(
        f"""
        <div class="dex-card">
            <img src="{artwork_url(pokemon_id)}"
                 alt="{safe_text(name)}">
            <div class="dex-id">#{pokemon_id:03d}</div>
            <div class="dex-name">{safe_text(pretty(name))}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button(
        "Explore Pokémon",
        key=f"select_{pokemon_id}",
        use_container_width=True,
    ):
        st.session_state.pk_selected = name
        st.session_state.pk_visible_count = 24
        st.rerun()


# ============================================================
# MAIN PAGE
# ============================================================

def render_page():
    initialize_state()
    inject_styles()

    # --------------------------------------------------------
    # INTRO
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="pk-intro">
            <div class="pk-eyebrow">THE ENGINEER'S HUB · FIELD GUIDE</div>
            <h1>Pokémon World Explorer</h1>
            <p>
                Discover Pokémon, explore their abilities, study their
                characteristics, and follow their evolutionary journeys.
                Your Pokédex adventure starts here.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # --------------------------------------------------------
    # LOAD SELECTED POKÉMON
    # --------------------------------------------------------

    selected_name = st.session_state.pk_selected

    try:
        with st.spinner("Gathering Pokémon field data..."):
            pokemon = get_pokemon_details(selected_name)
            species = get_species(pokemon["id"])

    except requests.RequestException:
        st.error(
            "Unable to connect to PokéAPI. Please check your connection "
            "and try again."
        )
        return

    except Exception as error:
        st.error(f"Unable to load Pokémon information: {error}")
        return

    pokemon_id = pokemon["id"]
    name = pretty(pokemon["name"])
    types = [item["type"]["name"] for item in pokemon["types"]]
    genus = get_genus(species)
    description = get_flavor_text(species)

    shiny = st.session_state.pk_shiny
    image = artwork_url(pokemon_id, shiny)

    # --------------------------------------------------------
    # FEATURED POKÉMON
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="pk-section">
            <div class="pk-section-label">YOUR CURRENT DISCOVERY</div>
            <div class="pk-section-title">Pokémon spotlight</div>
            <div class="pk-section-subtitle">
                Select any Pokémon from the collection below to update
                this entire explorer.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.05, 1.3], gap="large")

    with left:
        st.markdown(
            f"""
            <div class="feature-card">
                <div class="feature-number">NATIONAL DEX #{pokemon_id:03d}</div>
                <div class="feature-name">{safe_text(name)}</div>
                <div class="feature-genus">{safe_text(genus)}</div>
                <div>{''.join(type_badge(t) for t in types)}</div>
                <div class="feature-description">
                    {safe_text(description)}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")

        control_a, control_b = st.columns(2)

        with control_a:
            if st.button(
                "← Previous",
                use_container_width=True,
                disabled=pokemon_id <= 1,
            ):
                st.session_state.pk_selected = pokemon_id - 1
                st.rerun()

        with control_b:
            if st.button(
                "Next →",
                use_container_width=True,
                disabled=pokemon_id >= 1025,
            ):
                st.session_state.pk_selected = pokemon_id + 1
                st.rerun()

        shiny_value = st.toggle(
            "Shiny appearance",
            value=st.session_state.pk_shiny,
            key="pk_shiny_toggle",
        )

        if shiny_value != st.session_state.pk_shiny:
            st.session_state.pk_shiny = shiny_value
            st.rerun()

        random_col, cry_col = st.columns(2)

        with random_col:
            if st.button("🎲 Random Pokémon", use_container_width=True):
                st.session_state.pk_selected = random.randint(1, 1025)
                st.rerun()

        with cry_col:
            cry_url = (
                pokemon.get("cries", {}).get("latest")
                or pokemon.get("cries", {}).get("legacy")
            )

            if cry_url:
                st.audio(cry_url)

    with right:
        st.markdown(
            """
            <div style="
                background:radial-gradient(circle at 50% 45%,
                    rgba(88,145,255,.18),transparent 58%);
                border-radius:24px;
                min-height:340px;
                display:flex;
                align-items:center;
                justify-content:center;
                padding:12px;
            ">
            """,
            unsafe_allow_html=True,
        )

        st.image(image, use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # --------------------------------------------------------
    # QUICK INFORMATION
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="pk-section">
            <div class="pk-section-label">SPECIES INFORMATION</div>
            <div class="pk-section-title">At a glance</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    info_columns = st.columns(4)

    info = [
        ("Height", f"{pokemon['height'] / 10:.1f} m"),
        ("Weight", f"{pokemon['weight'] / 10:.1f} kg"),
        ("Base Experience", pokemon.get("base_experience") or "Unknown"),
        ("Abilities", len(pokemon.get("abilities", []))),
    ]

    for column, (label, value) in zip(info_columns, info):
        with column:
            st.markdown(
                f"""
                <div class="info-card">
                    <div class="info-label">{safe_text(label)}</div>
                    <div class="info-value">{safe_text(value)}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # DETAILS
    # --------------------------------------------------------

    st.markdown(
        """
        <div class="pk-section">
            <div class="pk-section-label">DEEPER DISCOVERY</div>
            <div class="pk-section-title">Pokémon field records</div>
            <div class="pk-section-subtitle">
                Explore its biological data, abilities, combat attributes,
                and evolutionary history.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Pokédex entry
    st.markdown("### 📖 Pokédex entry")
    st.write(description)

    st.markdown("### ✨ Abilities")

    abilities = get_abilities(pokemon)

    ability_columns = st.columns(max(1, min(len(abilities), 3)))

    for index, ability in enumerate(abilities):
        with ability_columns[index % len(ability_columns)]:
            st.markdown(
                f"""
                <div class="info-card">
                    <div class="info-label">ABILITY {index + 1}</div>
                    <div class="info-value" style="font-size:15px;">
                        {safe_text(ability)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # --------------------------------------------------------
    # BASE STATS
    # --------------------------------------------------------

    st.markdown("---")
    st.markdown("### 📊 Base statistics")

    stats = {
        item["stat"]["name"]: item["base_stat"]
        for item in pokemon["stats"]
    }

    total_stats = sum(stats.values())

    stat_col, total_col = st.columns([2, 1], gap="large")

    with stat_col:
        for stat_name, label in STAT_LABELS.items():
            render_stat(label, stats.get(stat_name, 0))

    with total_col:
        st.markdown(
            f"""
            <div class="info-card" style="text-align:center;padding:28px 12px;">
                <div class="info-label">BASE STAT TOTAL</div>
                <div style="
                    color:#ffffff;
                    font-size:42px;
                    font-weight:950;
                    margin:12px 0;
                ">{total_stats}</div>
                <div style="color:#91a5c8;font-size:11px;">
                    Combined stat value
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.write("")
        st.metric("Highest stat", max(stats, key=stats.get).replace("-", " ").title())
        st.metric("Lowest stat", min(stats, key=stats.get).replace("-", " ").title())

    # --------------------------------------------------------
    # TYPE MATCHUPS
    # --------------------------------------------------------

    st.markdown("---")
    st.markdown("### ⚔️ Type effectiveness")

    try:
        matchups = get_matchups(types)

        weak_col, resist_col, immune_col = st.columns(3)

        with weak_col:
            st.markdown("**Weak against**")

            if matchups["weak"]:
                for type_name, multiplier in matchups["weak"]:
                    st.markdown(
                        f'<span class="matchup-chip">'
                        f'{safe_text(pretty(type_name))} · '
                        f'{multiplier:g}×</span>',
                        unsafe_allow_html=True,
                    )
            else:
                st.caption("No weaknesses found.")

        with resist_col:
            st.markdown("**Resistant to**")

            if matchups["resistant"]:
                for type_name, multiplier in matchups["resistant"]:
                    st.markdown(
                        f'<span class="matchup-chip">'
                        f'{safe_text(pretty(type_name))} · '
                        f'{multiplier:g}×</span>',
                        unsafe_allow_html=True,
                    )
            else:
                st.caption("No resistances found.")

        with immune_col:
            st.markdown("**Immune to**")

            if matchups["immune"]:
                for type_name in matchups["immune"]:
                    st.markdown(
                        f'<span class="matchup-chip">'
                        f'{safe_text(pretty(type_name))}</span>',
                        unsafe_allow_html=True,
                    )
            else:
                st.caption("No immunities found.")

    except Exception:
        st.info("Type effectiveness information is currently unavailable.")

    # --------------------------------------------------------
    # EVOLUTION EXPLORER
    # --------------------------------------------------------

    st.markdown("---")
    st.markdown("### 🔄 Evolution explorer")

    try:
        evolution_url = species.get("evolution_chain", {}).get("url")

        if evolution_url:
            evolution_data = get_evolution_chain(evolution_url)
            evolution_names = get_evolution_names(evolution_data["chain"])

            if len(evolution_names) > 1:
                st.caption(
                    "Explore the evolutionary family. Select a Pokémon "
                    "to update the main field guide."
                )

                evolution_columns = st.columns(
                    min(len(evolution_names), 4)
                )

                for index, evolution_name in enumerate(evolution_names):
                    with evolution_columns[index % len(evolution_columns)]:
                        render_evolution_node(
                            evolution_name,
                            pokemon["name"],
                        )
            else:
                st.info(
                    f"{name} does not have an evolutionary family "
                    "listed in the PokéAPI."
                )
        else:
            st.info("No evolution chain is available for this Pokémon.")

    except Exception:
        st.info("Evolution information is currently unavailable.")

    # --------------------------------------------------------
    # POKÉDEX COLLECTION
    # --------------------------------------------------------

    st.markdown("---")

    st.markdown(
        """
        <div class="pk-section">
            <div class="pk-section-label">THE NATIONAL POKÉDEX</div>
            <div class="pk-section-title">Explore the collection</div>
            <div class="pk-section-subtitle">
                Search by Pokémon name or National Pokédex number.
                Filter the collection by generation or type.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    search_col, generation_col, type_col = st.columns(
        [1.5, 1, 1]
    )

    with search_col:
        st.text_input(
            "Search Pokémon",
            key="pk_query",
            placeholder="Try Pikachu or 25...",
        )

    with generation_col:
        st.selectbox(
            "Generation",
            list(GENERATIONS.keys()),
            key="pk_generation",
        )

    with type_col:
        st.selectbox(
            "Pokémon type",
            ["All Types"] + [pretty(t) for t in POKEMON_TYPES],
            key="pk_type_filter",
        )

    try:
        filtered = get_filtered_pokemon()

        total_results = len(filtered)

        st.caption(
            f"Showing {min(st.session_state.pk_visible_count, total_results)} "
            f"of {total_results:,} Pokémon"
        )

        if not filtered:
            st.warning("No Pokémon match your search or selected filters.")

        else:
            visible = filtered[:st.session_state.pk_visible_count]

            grid_columns = st.columns(4, gap="medium")

            for index, item in enumerate(visible):
                with grid_columns[index % 4]:
                    render_collection_card(item)

            if len(visible) < total_results:
                if st.button(
                    "Load more Pokémon",
                    use_container_width=True,
                ):
                    st.session_state.pk_visible_count += 24
                    st.rerun()

    except requests.RequestException:
        st.error(
            "The Pokédex collection could not be loaded. "
            "Please try refreshing the page."
        )

    # --------------------------------------------------------
    # FOOTER
    # --------------------------------------------------------

    st.markdown("---")

    st.markdown(
        """
        <div style="
            text-align:center;
            padding:18px 10px;
            color:#7f91af;
            font-size:11px;
            line-height:1.8;
        ">
            <div style="
                color:#a9c4f5;
                font-weight:900;
                letter-spacing:2px;
                margin-bottom:5px;
            ">POKÉMON WORLD EXPLORER</div>

            Powered by PokéAPI · Part of The Engineer's Hub

            <br>
            Pokémon and Pokémon character names are trademarks
            of Nintendo, Game Freak, and The Pokémon Company.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# ENTRY POINT
# ============================================================

render_page()
