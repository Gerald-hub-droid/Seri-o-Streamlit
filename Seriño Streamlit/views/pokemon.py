"""Pokémon Encyclopedia styled like a real Pokédex (data from PokéAPI).

Layout
- red Pokédex device bar with search
- LEFT : portrait screen (artwork, number, name, types, height, weight, category) + prev/next, shiny, cry
- RIGHT: Pokédex entry, details, base stats, type matchups
- BELOW: evolution chain with artwork and evolution conditions
"""

import html
import random
import re

import requests
import streamlit as st

from core.ui import setup_page

API = 'https://pokeapi.co/api/v2'
SPRITES = 'https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon'

TYPE_COLORS = {
    'normal': '#A8A77A', 'fire': '#EE8130', 'water': '#6390F0', 'electric': '#D9A90E', 'grass': '#7AC74C',
    'ice': '#4FB9B5', 'fighting': '#C22E28', 'poison': '#A33EA1', 'ground': '#B8923A', 'flying': '#8F7CE0',
    'psychic': '#F95587', 'bug': '#A6B91A', 'rock': '#B6A136', 'ghost': '#735797', 'dragon': '#6F35FC',
    'dark': '#705746', 'steel': '#8E8EAA', 'fairy': '#D685AD',
}
STAT_LABELS = {
    'hp': 'HP', 'attack': 'Attack', 'defense': 'Defense', 'special-attack': 'Sp. Atk',
    'special-defense': 'Sp. Def', 'speed': 'Speed',
}
QUICK_PICKS = ['Pikachu', 'Charizard', 'Mewtwo', 'Eevee', 'Gengar', 'Lucario']

GAP_PX = 24  # change this one value to adjust every gap in the left column

PANEL_GAP_PX = 24  # space between stacked panels, including the evolution chain

def gap(px=GAP_PX):
    return f'<div style="height:{px}px"></div>'


PK_CSS = """
.pk-overview {
  display:grid; grid-template-columns:minmax(0,1.15fr) minmax(180px,.85fr);
  align-items:center; gap:clamp(20px,5vw,64px); position:relative; overflow:hidden;
  padding:clamp(22px,4vw,38px); margin-bottom:18px;
  border:1px solid rgba(248,113,113,.24); border-radius:20px;
  background:radial-gradient(ellipse at 82% 50%,rgba(239,68,68,.12),transparent 43%),
    linear-gradient(135deg,#111c33,#101a30 62%,#211b34);
  box-shadow:0 16px 36px rgba(2,6,23,.24);
}
.pk-overview-copy { position:relative; z-index:1; }
.pk-overview-kicker { color:#fca5a5; font-size:.68rem; font-weight:800;
  letter-spacing:.15em; text-transform:uppercase; }
.pk-overview h2 { margin:9px 0; color:#f8fafc; font-size:clamp(1.5rem,3.5vw,2.25rem);
  font-weight:850; line-height:1.1; letter-spacing:-.035em; }
.pk-overview h2 span { color:#fb7185; }
.pk-overview-copy p { max-width:510px; margin:0; color:#b9c6dc; font-size:.9rem; line-height:1.65; }
.pk-overview-stats { display:flex; flex-wrap:wrap; gap:8px; margin-top:18px; }
.pk-overview-stat { padding:7px 10px; border:1px solid #33415f; border-radius:9px;
  color:#dbeafe; background:rgba(8,15,30,.55); font-size:.75rem; white-space:nowrap; }
.pk-overview-stat strong { color:#fda4af; }
.pk-orbit { justify-self:center; position:relative; display:grid; place-items:center;
  width:min(100%,190px); aspect-ratio:1; border:1px solid rgba(248,113,113,.2);
  border-radius:50%; background:radial-gradient(circle,rgba(239,68,68,.12),transparent 68%);
  box-shadow:0 0 45px rgba(239,68,68,.1),inset 0 0 24px rgba(167,139,250,.06); }
.pk-orbit::before,.pk-orbit::after { content:""; position:absolute; border:1px solid rgba(226,232,240,.14); border-radius:50%; }
.pk-orbit::before { inset:10%; }
.pk-orbit::after { inset:-8%; border-style:dashed; }
.pk-ball { position:relative; z-index:1; width:104px; aspect-ratio:1; overflow:hidden;
  border:7px solid #e2e8f0; border-radius:50%; background:linear-gradient(#ef4444 0 47%,#1e293b 47% 54%,#f8fafc 54%);
  box-shadow:0 10px 26px rgba(0,0,0,.32),0 0 25px rgba(248,113,113,.24); transform:rotate(-12deg); }
.pk-ball::before { content:""; position:absolute; left:0; right:0; top:43%; height:14%;
  border-top:5px solid #1e293b; border-bottom:5px solid #1e293b; background:#f8fafc; }
.pk-ball span { position:absolute; z-index:2; top:50%; left:50%; width:26px; height:26px;
  border:5px solid #1e293b; border-radius:50%; background:#f8fafc; transform:translate(-50%,-50%); }
.pk-orbit-dot { position:absolute; z-index:2; width:8px; height:8px; border-radius:50%;
  background:#67e8f9; box-shadow:0 0 12px #67e8f9; }
.pk-orbit-dot.one { top:16%; right:21%; }
.pk-orbit-dot.two { bottom:20%; left:16%; width:6px; height:6px; background:#fda4af; box-shadow:0 0 12px #fb7185; }
.pk-search-wrap { margin-bottom: 12px; }
.pk-search-wrap div[data-baseweb="input"] > div { border-radius:11px; }
.st-key-pk-search-station {
  margin-bottom:20px; padding:16px 18px 12px; border:1px solid #263657;
  border-radius:15px; background:linear-gradient(145deg,#111c33,#0c1426);
}
.pk-search-title { margin-bottom:2px; color:#e2e8f0; font-size:.9rem; font-weight:800; }
.pk-search-subtitle { margin:0 0 12px; color:#94a3b8; font-size:.76rem; }
.pk-favorites-label { margin:4px 2px 7px; color:#94a3b8; font-size:.68rem; font-weight:750;
  letter-spacing:.13em; text-transform:uppercase; }
.pk-quick-picks { margin-bottom:20px; }
.pk-quick-picks button { min-height:36px; border-radius:10px; }
.st-key-pk-data-tabs [data-testid="stTabs"] [role="tablist"] {
  gap:6px; border-bottom:1px solid #263657;
}
.st-key-pk-data-tabs [data-testid="stTabs"] button[role="tab"] {
  min-height:42px; padding:0 12px; border:1px solid transparent;
  border-radius:10px 10px 0 0; color:#a8b8d6; font-size:.82rem; font-weight:700;
}
.st-key-pk-data-tabs [data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
  border-color:#33415f; border-bottom-color:var(--tc,#a78bfa); color:#f8fafc;
  background:linear-gradient(180deg,#1a2742,#111c33);
}
.st-key-pk-data-tabs [data-testid="stTabs"] button[role="tab"]:hover {
  color:#fff; background:rgba(148,163,184,.08);
}
.pk-panel {
  background:linear-gradient(145deg,#111c33,#0f172a); border:1px solid #263657;
  border-top:2px solid var(--tc); border-radius:14px; padding:20px 18px 18px; margin:12px 0;
}
.pk-portrait { text-align:center; padding:22px 20px 24px; margin-bottom:0; border-radius:22px; border:2px solid var(--tc);
  background:radial-gradient(circle at 50% 34%, var(--tc-glow), rgba(15,23,42,.9) 68%), #0f172a;
  box-shadow:0 16px 36px rgba(2,6,23,.2),inset 0 1px 0 rgba(255,255,255,.06); }
.pk-no { text-align:left; font-weight:800; font-size:1.05rem; letter-spacing:.08em; color:#cbd5e1; }
.pk-art { display:block; margin:6px auto 2px; width:100%; max-width:320px; aspect-ratio:1/1; object-fit:contain;
  filter:drop-shadow(0 10px 18px rgba(0,0,0,.55)); }
.pk-name { font-size:1.9rem; font-weight:800; color:#fff; margin-top:4px; }
.pk-genus { color:#cbd5e1; font-size:.92rem; margin-bottom:10px; }
.pk-vitals { display:grid; grid-template-columns:repeat(3,1fr); gap:10px; margin-top:16px; }
.pk-vitals div { padding:10px 6px; border-radius:12px; background:rgba(2,6,23,.55); border:1px solid rgba(148,163,184,.25); }
.pk-vitals span { display:block; font-size:.68rem; letter-spacing:.08em; text-transform:uppercase; color:#94a3b8; }
.pk-vitals b { color:#fff; font-size:1.02rem; }
.pk-h { font-size:.74rem; letter-spacing:.14em; text-transform:uppercase; color:#94a3b8; font-weight:700;
  padding-top:4px; margin-bottom:12px; }
.pk-text { color:#e2e8f0; line-height:1.7; margin:0; }
.pk-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:14px 20px; }
.pk-grid .k { font-size:.7rem; color:#94a3b8; text-transform:uppercase; letter-spacing:.06em; }
.pk-grid .v { margin-top:3px; font-weight:600; color:#e2e8f0; }
.pk-match { display:flex; align-items:center; gap:10px; flex-wrap:wrap; margin:8px 0; }
.pk-match .lbl { width:88px; color:#94a3b8; font-size:.85rem; }
.pk-evo { display:flex; align-items:center; gap:14px; flex-wrap:wrap; padding-top:4px; }
.pk-stage { display:flex; flex-direction:column; gap:12px; }
.pk-evo-card { width:136px; text-align:center; padding:12px 10px; border-radius:14px; background:#111c33; border:1px solid #1f2d4d; }
.pk-evo-card { transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease; }
.pk-evo-card:hover { transform:translateY(-3px); border-color:var(--tc); box-shadow:0 8px 20px rgba(2,6,23,.2); }
.pk-evo-card.now { border-color:var(--tc); box-shadow:0 0 0 1px var(--tc); }
.pk-evo-card img { width:96px; height:96px; object-fit:contain; margin-bottom:4px; }
.pk-evo-card .n { font-weight:700; color:#fff; font-size:.92rem; }
.pk-evo-card .id { color:#94a3b8; font-size:.75rem; margin-top:2px; }
.pk-evo-card .how { color:var(--tc); font-size:.75rem; font-weight:600; min-height:1.1em; margin-top:4px; }
.pk-arrow { font-size:1.9rem; color:#64748b; }
.pk-cry-label { text-align:center; color:#94a3b8; font-size:.82rem; margin:0; }
@media (max-width: 650px) {
  .pk-overview { grid-template-columns:1fr; }
  .pk-orbit { width:min(62vw,155px); }
  .pk-ball { width:82px; }
  .pk-ball span { width:22px; height:22px; }
  .st-key-pk-search-station { padding:13px 12px 9px; }
  .st-key-pk-data-tabs [data-testid="stTabs"] [role="tablist"] { gap:2px; }
  .st-key-pk-data-tabs [data-testid="stTabs"] button[role="tab"] { padding:0 7px; font-size:.74rem; }
}
@media (prefers-reduced-motion: reduce) {
  .pk-evo-card { transition:none; }
}
"""


# ---------------------------------------------------------------------------
# Data (PokéAPI, cached)
# ---------------------------------------------------------------------------

@st.cache_data(ttl=86400)
def api_get(path):
    response = requests.get(f'{API}/{path}', timeout=20)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=86400)
def get_pokemon_list():
    return api_get('pokemon-species/?limit=2000')['results']


def get_pokemon_species(name):
    return api_get(f'pokemon-species/{name.lower()}')


def get_pokemon_details(name):
    return api_get(f'pokemon/{name.lower()}')


@st.cache_data(ttl=86400)
def get_evolution_chain(url):
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()


@st.cache_data(ttl=86400)
def get_type_relations(type_name):
    relations = api_get(f'type/{type_name}')['damage_relations']
    return {key: [item['name'] for item in value] for key, value in relations.items()}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pretty(name):
    return name.replace('-', ' ').title()


def esc(value):
    return html.escape(str(value))


def species_id(url):
    match = re.search(r'/(\d+)/?$', url or '')
    return int(match.group(1)) if match else None


def badge(type_name, suffix=''):
    color = TYPE_COLORS.get(type_name, '#64748b')
    return f'<span class="type-badge" style="background:{color}">{esc(type_name.title())}{esc(suffix)}</span>'


def artwork_url(pokemon, shiny=False):
    official = pokemon.get('sprites', {}).get('other', {}).get('official-artwork', {})
    if shiny and official.get('front_shiny'):
        return official['front_shiny']
    return official.get('front_default') or pokemon.get('sprites', {}).get('front_default')


def english_entry(species):
    entries = [
        re.sub(r'\s+', ' ', e['flavor_text'].replace('\x0c', ' ').replace('\n', ' ')).strip()
        for e in species.get('flavor_text_entries', []) if e['language']['name'] == 'en'
    ]
    return entries[-1] if entries else 'No Pokédex entry available.'


def english_genus(species):
    for entry in species.get('genera', []):
        if entry['language']['name'] == 'en':
            return entry['genus']
    return 'Pokémon'


def default_variety(species, fallback):
    for variety in species.get('varieties', []):
        if variety.get('is_default'):
            return variety['pokemon']['name']
    return fallback


def matchups(types):
    multipliers = {t: 1.0 for t in TYPE_COLORS}
    for type_name in types:
        relations = get_type_relations(type_name)
        for attacker in relations['double_damage_from']:
            multipliers[attacker] = multipliers.get(attacker, 1.0) * 2
        for attacker in relations['half_damage_from']:
            multipliers[attacker] = multipliers.get(attacker, 1.0) * 0.5
        for attacker in relations['no_damage_from']:
            multipliers[attacker] = 0.0
    weak = sorted(((t, m) for t, m in multipliers.items() if m > 1), key=lambda x: -x[1])
    resist = sorted(((t, m) for t, m in multipliers.items() if 0 < m < 1), key=lambda x: x[1])
    immune = [(t, m) for t, m in multipliers.items() if m == 0]
    return weak, resist, immune


def describe_evolution(details):
    if not details:
        return ''
    d = details[0]
    parts = []
    if d.get('min_level'):
        parts.append(f"Lv. {d['min_level']}")
    if d.get('item'):
        parts.append(pretty(d['item']['name']))
    if d.get('held_item'):
        parts.append(f"holding {pretty(d['held_item']['name'])}")
    if d.get('min_happiness'):
        parts.append('High friendship')
    if d.get('known_move'):
        parts.append(f"knows {pretty(d['known_move']['name'])}")
    if d.get('time_of_day'):
        parts.append(d['time_of_day'].title())
    if d.get('location'):
        parts.append(pretty(d['location']['name']))
    trigger = (d.get('trigger') or {}).get('name')
    if not parts and trigger and trigger != 'level-up':
        parts.append(pretty(trigger))
    return ' · '.join(parts)


def evolution_stages(chain):
    stages, level = [], [(chain, '')]
    while level:
        stage, following = [], []
        for node, how in level:
            stage.append({'name': node['species']['name'], 'id': species_id(node['species']['url']), 'how': how})
            for child in node.get('evolves_to', []):
                following.append((child, describe_evolution(child.get('evolution_details', []))))
        stages.append(stage)
        level = following
    return stages


# ---------------------------------------------------------------------------
# HTML builders
# ---------------------------------------------------------------------------

def pokedex_overview(total):
    return (
        '<section class="pk-overview">'
        '<div class="pk-overview-copy">'
        '<div class="pk-overview-kicker">Field guide · Pokédex</div>'
        '<h2>Meet your next <span>favorite.</span></h2>'
        '<p>Search the collection, study a Pokémon’s strengths, and follow its evolution story.</p>'
        '<div class="pk-overview-stats">'
        f'<span class="pk-overview-stat"><strong>{total:,}</strong> species indexed</span>'
        '<span class="pk-overview-stat"><strong>18</strong> elemental types</span>'
        '<span class="pk-overview-stat">Search by name or number</span>'
        '</div></div>'
        '<div class="pk-orbit" role="img" aria-label="Poké Ball-inspired Pokédex illustration">'
        '<span class="pk-orbit-dot one"></span><span class="pk-orbit-dot two"></span>'
        '<div class="pk-ball"><span></span></div></div></section>'
    )


def portrait_html(pokemon, species, types, shiny):
    image = artwork_url(pokemon, shiny)
    picture = (f'<img class="pk-art" src="{esc(image)}" alt="Artwork of {esc(pretty(species["name"]))}">'
               if image else '<div class="pk-art" style="display:flex;align-items:center;justify-content:center;color:#94a3b8">No artwork</div>')
    generation = species['generation']['name'].split('-')[-1].upper()
    return (
        '<div class="pk-portrait">'
        f'<div class="pk-no">No. {species["id"]:04d}{" ✨" if shiny else ""}</div>{picture}'
        f'<div class="pk-name">{esc(pretty(species["name"]))}</div>'
        f'<div class="pk-genus">{esc(english_genus(species))}</div>'
        f'<div>{"".join(badge(t) for t in types)}</div>'
        '<div class="pk-vitals">'
        f'<div><span>Height</span><b>{pokemon["height"] / 10:.1f} m</b></div>'
        f'<div><span>Weight</span><b>{pokemon["weight"] / 10:.1f} kg</b></div>'
        f'<div><span>Gen</span><b>{esc(generation)}</b></div></div></div>'
    )


def entry_html(species):
    return f'<div class="pk-panel"><div class="pk-h">Pokédex entry</div><p class="pk-text">{esc(english_entry(species))}</p></div>'


def details_html(pokemon, species):
    abilities = ', '.join(
        f"{pretty(a['ability']['name'])}{' (hidden)' if a['is_hidden'] else ''}" for a in pokemon.get('abilities', [])
    ) or 'Unknown'
    rate = species.get('gender_rate', -1)
    gender = 'Genderless' if rate == -1 else f'♂ {100 - rate / 8 * 100:g}%  ♀ {rate / 8 * 100:g}%'
    eggs = ', '.join(pretty(g['name']) for g in species.get('egg_groups', [])) or 'Unknown'
    habitat = species.get('habitat')
    color = species.get('color')
    rows = [
        ('Abilities', abilities), ('Gender', gender), ('Egg groups', eggs),
        ('Capture rate', species.get('capture_rate', '?')), ('Base experience', pokemon.get('base_experience') or '?'),
        ('Growth rate', pretty(species['growth_rate']['name']) if species.get('growth_rate') else 'Unknown'),
        ('Habitat', pretty(habitat['name']) if habitat else 'Unknown'), ('Color', color['name'].title() if color else 'Unknown'),
    ]
    cells = ''.join(f'<div><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>' for k, v in rows)
    return f'<div class="pk-panel"><div class="pk-h">Details</div><div class="pk-grid">{cells}</div></div>'


def stats_html(stats):
    rows = []
    for stat in stats:
        value = stat['base_stat']
        color = '#ef4444' if value < 50 else '#f59e0b' if value < 80 else '#22c55e' if value < 110 else '#06b6d4'
        label = STAT_LABELS.get(stat['stat']['name'], pretty(stat['stat']['name']))
        rows.append(
            f'<div class="stat-row"><div class="stat-name">{esc(label)}</div><div class="stat-val">{value}</div>'
            f'<div class="stat-track"><div class="stat-fill" style="width:{min(value / 255, 1) * 100:.0f}%;background:{color}"></div></div></div>'
        )
    total = sum(s['base_stat'] for s in stats)
    rows.append(f'<div class="stat-row"><div class="stat-name"><b>Total</b></div><div class="stat-val">{total}</div>'
                '<div class="stat-track"></div></div>')
    return f'<div class="pk-panel"><div class="pk-h">Base stats</div>{"".join(rows)}</div>'


def matchups_html(types):
    weak, resist, immune = matchups(types)

    def row(label, items):
        if not items:
            return ''
        chips = ''.join(badge(t, f' ×{m:g}' if m else '') for t, m in items)
        return f'<div class="pk-match"><div class="lbl">{label}</div>{chips}</div>'

    body = row('Weak to', weak) + row('Resists', resist) + row('Immune to', immune)
    return f'<div class="pk-panel"><div class="pk-h">Type matchups</div>{body or "No notable matchups."}</div>'


def evolution_html(stages, current):
    if len(stages) == 1 and len(stages[0]) == 1:
        return '<div class="pk-panel"><div class="pk-h">Evolution chain</div><p class="pk-text">This Pokémon does not evolve.</p></div>'
    parts = []
    for index, stage in enumerate(stages):
        cards = ''.join(
            f'<div class="pk-evo-card{" now" if m["name"] == current else ""}">'
            f'<img src="{SPRITES}/other/official-artwork/{m["id"]}.png" alt="{esc(pretty(m["name"]))}" loading="lazy">'
            f'<div class="n">{esc(pretty(m["name"]))}</div><div class="id">#{m["id"]:04d}</div>'
            f'<div class="how">{esc(m["how"])}</div></div>'
            for m in stage
        )
        parts.append(f'<div class="pk-stage">{cards}</div>')
        if index < len(stages) - 1:
            parts.append('<div class="pk-arrow">›</div>')
    return f'<div class="pk-panel"><div class="pk-h">Evolution chain</div><div class="pk-evo">{"".join(parts)}</div></div>'


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------

def set_query(value):
    st.session_state.pk_query = str(value)


def random_pokemon(count):
    st.session_state.pk_query = str(random.randint(1, count))


# ---------------------------------------------------------------------------
# Page
# ---------------------------------------------------------------------------

setup_page('pokemon', 'Pokémon Encyclopedia', 'A field guide to species, abilities, and evolutionary paths.', '⚡')


def render_page():
    try:
        pokemon_list = get_pokemon_list()
        st.markdown(f'<style>{PK_CSS}</style>' + pokedex_overview(len(pokemon_list)), unsafe_allow_html=True)

        st.session_state.setdefault('pk_query', 'pikachu')
        with st.container(key="pk-search-station"):
            st.markdown(
                '<div class="pk-search-title">Search the Pokédex</div>'
                '<div class="pk-search-subtitle">Find a species by name or national Pokédex number.</div>',
                unsafe_allow_html=True,
            )
            search_col, random_col = st.columns([4, 1], vertical_alignment='bottom')
            with search_col:
                search = st.text_input('Pokémon name or number', key='pk_query',
                                       placeholder='Try Pikachu or 25').strip().lower()
            with random_col:
                st.button('🎲 Random', on_click=random_pokemon, args=(len(pokemon_list),), width='stretch')

            st.markdown('<div class="pk-favorites-label">Field picks</div>', unsafe_allow_html=True)
            cols = st.columns(len(QUICK_PICKS))
            for col, name in zip(cols, QUICK_PICKS):
                col.button(name, key=f'pk_pick_{name}', on_click=set_query, args=(name.lower(),), width='stretch')

        if not search:
            st.info('Type a name or number above, tap a quick pick, or roll the dice.')
            return

        selected = None
        if search.isdigit():
            number = int(search)
            if 1 <= number <= len(pokemon_list):
                selected = pokemon_list[number - 1]['name']
        else:
            matches = [item['name'] for item in pokemon_list if search in item['name']]
            if search in matches:
                selected = search
            elif len(matches) == 1:
                selected = matches[0]
            elif matches:
                selected = st.selectbox('Several matches. Choose one:', matches[:30], format_func=pretty)
        if not selected:
            st.warning('Pokémon not found. Check the spelling or number.')
            return

        species = get_pokemon_species(selected)
        pokemon = get_pokemon_details(default_variety(species, selected))
        types = [item['type']['name'] for item in pokemon['types']]
        primary = TYPE_COLORS.get(types[0], '#64748b')
        st.markdown(f'<style>:root{{--tc:{primary};--tc-glow:{primary}99;}}</style>', unsafe_allow_html=True)

        left, right = st.columns([.9, 1.5], gap='large')

        with left:
            shiny = st.toggle('✨ Shiny', key='pk_shiny')
            st.markdown(portrait_html(pokemon, species, types, shiny), unsafe_allow_html=True)

            number = species['id']
            prev_col, next_col = st.columns(2)
            prev_col.button('◀ Previous', key='pk_prev', on_click=set_query, args=(number - 1,),
                            disabled=number <= 1, width='stretch')
            next_col.button('Next ▶', key='pk_next', on_click=set_query, args=(number + 1,),
                            disabled=number >= len(pokemon_list), width='stretch')

            cry = (pokemon.get('cries') or {}).get('latest')
            if cry:
                st.markdown('<p class="pk-cry-label">🔊 Pokémon cry</p>', unsafe_allow_html=True)
                _, audio_col, _ = st.columns([1, 3, 1])
                with audio_col:
                    st.audio(cry)

        evolution_url = species.get('evolution_chain', {}).get('url')
        stages = evolution_stages(get_evolution_chain(evolution_url)['chain']) if evolution_url else []
        with right:
            with st.container(key="pk-data-tabs"):
                dex_tab, battle_tab, evolution_tab = st.tabs(
                    ['📖 Field notes', '⚔️ Battle data', '🔄 Evolution']
                )
                with dex_tab:
                    st.markdown(entry_html(species) + details_html(pokemon, species), unsafe_allow_html=True)
                with battle_tab:
                    st.markdown(stats_html(pokemon['stats']) + matchups_html(types), unsafe_allow_html=True)
                with evolution_tab:
                    if stages:
                        st.markdown(evolution_html(stages, species['name']), unsafe_allow_html=True)
                    family = [m for stage in stages for m in stage if m['name'] != species['name']]
                    if family:
                        st.caption('Jump to another member of this evolution family')
                        cols = st.columns(min(len(family), 6))
                        for index, member in enumerate(family[:12]):
                            cols[index % len(cols)].button(
                                pretty(member['name']), key=f'pk_fam_{member["name"]}', on_click=set_query,
                                args=(member['name'],), width='stretch',
                            )
                    elif not stages:
                        st.info('Evolution information is not available for this entry.')
    except requests.RequestException:
        st.error('Unable to retrieve Pokémon information. Check your internet connection.')
    except (KeyError, ValueError, IndexError, TypeError):
        st.error("Unable to display this Pokémon's information.")


render_page()

st.markdown(gap(PANEL_GAP_PX * 2), unsafe_allow_html=True)
st.caption('Pokémon data provided by PokéAPI. Pokémon and related names are trademarks of their respective owners.')
