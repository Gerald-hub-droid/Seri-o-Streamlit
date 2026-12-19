"""Site assistant: a floating helper available on every page.

It can
  - take you to any page (and open tools pre-filled with your numbers),
  - answer quick conversions, BMI checks and arithmetic,
  - look up chess terms, openings, tactics and Pokémon,
  - explain how each page works.

It is a rule-based assistant that knows this website. It is not a general-purpose AI.
Personal details of the site owner are never given out in chat; it points to the Profile page instead.
"""

import difflib
import random
import re
import time
import unicodedata
from dataclasses import dataclass, field

import requests
import streamlit as st

from core import chess_data as cd
from core import tools
from core.site import PAGES, page_by_key, page_by_title

POKEAPI = 'https://pokeapi.co/api/v2'
MAX_INPUT_CHARS = 300
MAX_MESSAGES = 60


@dataclass
class Reply:
    text: str
    kind: str = 'chat'
    chips: list = field(default_factory=list)     # follow-up prompts shown as buttons
    actions: list = field(default_factory=list)   # [{'label', 'page', 'state'}] navigation buttons


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

def _n(text):
    """Normalize for matching: lowercase, no accents, straight apostrophes."""
    text = unicodedata.normalize('NFD', text.replace('’', "'"))
    return ''.join(c for c in text if unicodedata.category(c) != 'Mn').lower().strip()


def _words(text):
    return re.findall(r"[a-z0-9']+", _n(text))


def _open_action(page_key, label=None, state=None):
    page = page_by_key(page_key)
    return {'label': label or f"Open {page['title']}", 'page': page['path'], 'state': state or {}}


def _page_chips(page_key):
    page = page_by_key(page_key) or PAGES[0]
    chips = []
    for chip in list(page['prompts']) + ['What can you do?', 'List all pages']:
        if chip not in chips:
            chips.append(chip)
    return chips


def _fmt(value):
    return f'{value:,.6g}'


# ---------------------------------------------------------------------------
# Page finding and site questions
# ---------------------------------------------------------------------------

_NAV = re.compile(r"\b(open|go to|goto|take me to|bring me to|show me|launch|visit|navigate to|switch to|head to|jump to|take me)\b")
_HELP = re.compile(r"\b(how (?:do|can|to|does)|how do i|help|explain|what does|what is the|guide|tutorial|instructions|"
                   r"how it works|use the|using)\b")


def find_page(text):
    t = ' ' + ' '.join(_words(text)) + ' '
    best, best_score = None, 0
    for page in PAGES:
        score = 0
        for keyword in page['keywords']:
            kw = ' '.join(_words(keyword))
            if f' {kw} ' in t:
                score += 2 + len(kw.split())
        if f" {' '.join(_words(page['title']))} " in t:
            score += 4
        if score > best_score:
            best, best_score = page, score
    return best


def page_info_reply(page, with_steps):
    lines = [f"**{page['icon']} {page['title']}**", page['summary']]
    if with_steps:
        lines.append('')
        lines += [f'{i}. {step}' for i, step in enumerate(page['steps'], 1)]
    return Reply('\n'.join(lines), kind='nav', actions=[_open_action(page['key'])], chips=_page_chips(page['key']))


def pages_list_reply():
    lines = ['**Here is everything on this site:**', '']
    for page in PAGES:
        lines.append(f"- {page['icon']} **{page['title']}**: {page['summary']}")
    return Reply('\n'.join(lines), kind='nav', actions=[_open_action(p['key']) for p in PAGES if p['key'] != 'home'],
                 chips=['What can you do?', 'Convert 5 km to miles'])


def fuzzy_page(text):
    query = {w for w in _words(text) if len(w) > 3}
    best, best_score = None, 0
    for page in PAGES:
        haystack = {w for w in _words(' '.join([page['summary']] + page['steps'] + page['keywords'])) if len(w) > 3}
        score = len(query & haystack)
        if score > best_score:
            best, best_score = page, score
    return best if best_score >= 2 else None


# ---------------------------------------------------------------------------
# Quick tools
# ---------------------------------------------------------------------------

_NUMBER = r'-?\d[\d,]*(?:\.\d+)?(?:e[+-]?\d+)?'
_CONVERT_RE = re.compile(
    rf"^(?:please\s+)?(?:convert\s+|how much is\s+|what is\s+|what's\s+|whats\s+)?({_NUMBER})\s*([^\d]+?)\s+(?:to|in|into|as)\s+(.+?)\s*\??$",
    re.IGNORECASE,
)


def _unit_state(value, category, source, target):
    return {'uc_category': category, 'uc_value': float(value), f'uc_from_{category}': source, f'uc_to_{category}': target}


def _unit_chips(category, source, target):
    names = tools.TEMPERATURES if category == 'Temperature' else list(tools.UNITS[category])
    others = [tools.short_name(u) for u in names if u not in (source, target)]
    return [f'and in {name}?' for name in others[:2]] + ['What can you do?']


def convert_units_reply(text, ctx):
    match = _CONVERT_RE.match(text.strip())
    if not match:
        return None
    value = float(match.group(1).replace(',', ''))
    source, target = tools.resolve_unit(match.group(2)), tools.resolve_unit(match.group(3))
    if not source or not target:
        return None
    if source[0] != target[0]:
        return Reply(f"I can't convert **{match.group(2).strip()}** ({source[0].lower()}) to "
                     f"**{match.group(3).strip()}** ({target[0].lower()}). They measure different things.", kind='tool')
    return _units_answer(value, source[0], source[1], target[1], ctx)


def _units_answer(value, category, source, target, ctx):
    result = tools.convert(category, value, source, target)
    ctx['last_unit'] = {'value': value, 'category': category, 'source': source}
    text = (f'**{value:g} {tools.short_name(source)} = {_fmt(result)} {tools.short_name(target)}**\n\n'
            f'{category} conversion.')
    return Reply(text, kind='tool', chips=_unit_chips(category, source, target),
                 actions=[_open_action('unit', 'Open in Unit Converter', _unit_state(value, category, source, target))])


def unit_followup_reply(low, ctx):
    last = ctx.get('last_unit')
    if not last or len(low.split()) > 4:
        return None
    match = re.match(r"^(?:and |what about |how about |now |then )?(?:in |to |into )?([a-z/²³° ]{1,25})\??$", low)
    if not match:
        return None
    target = tools.resolve_unit(match.group(1))
    if not target or target[0] != last['category']:
        return None
    return _units_answer(last['value'], last['category'], last['source'], target[1], ctx)


_CURRENCY_RE = re.compile(
    rf"^(?:please\s+)?(?:convert\s+|how much is\s+|what is\s+|what's\s+)?({_NUMBER})\s*([a-z ]+?)\s+(?:to|in|into|as)\s+([a-z ]+?)\s*\??$",
    re.IGNORECASE,
)


def convert_currency_reply(text):
    match = _CURRENCY_RE.match(text.strip())
    if not match:
        return None
    base, target = tools.resolve_currency(match.group(2)), tools.resolve_currency(match.group(3))
    if not base or not target:
        return None
    amount = float(match.group(1).replace(',', ''))
    labels = {code: label for label, code in tools.CURRENCIES.items()}
    state = {'cc_amount': max(amount, 0.01), 'cc_from': labels[base], 'cc_to': labels[target]}
    action = [_open_action('currency', 'Open in Currency Converter', state)]
    if base == target:
        return Reply(f'**{amount:,.2f} {base}** is the same currency, so the amount is unchanged.', kind='tool', actions=action)
    try:
        rate, date = tools.get_exchange_rate(base, target)
    except Exception:
        return Reply("I couldn't reach the exchange-rate service right now. You can still try the Currency Converter page.",
                     kind='tool', actions=action)
    return Reply(f'**{amount:,.2f} {base} = {amount * rate:,.2f} {target}**\n\n1 {base} = {rate:,.6f} {target} '
                 f'(reference rate, {date}).', kind='tool', actions=action,
                 chips=[f'Convert 100 {target} to {base}', 'What can you do?'])


def bmi_reply(text):
    low = _n(text)
    if not re.search(r'\bbmi\b|body mass', low):
        return None
    weight = re.search(r'(\d+(?:\.\d+)?)\s*(kg|kgs|kilos?|kilograms?|lbs?|pounds?)\b', low)
    height = re.search(r'(\d+(?:\.\d+)?)\s*(cm|centimet\w+|m|met\w+|in|inch|inches)\b', low)
    if not (weight and height):
        return None
    w, w_unit = float(weight.group(1)), weight.group(2)
    h, h_unit = float(height.group(1)), height.group(2)
    pounds = w_unit.startswith(('lb', 'pound'))
    if h_unit.startswith('m') and not h_unit.startswith('cm') and not h_unit.startswith('mm'):
        h *= 100  # metres to cm
    elif h_unit.startswith(('in', 'inch')):
        h *= 2.54  # inches to cm
    if pounds:
        w *= 0.45359237
    if not (20 <= h <= 260 and 2 <= w <= 500):
        return Reply('Those numbers look unusual. Try something like "BMI for 70 kg and 175 cm".', kind='tool')
    bmi = tools.bmi_value(w, h, True)
    label, _ = tools.bmi_category(bmi)
    low_w, high_w = tools.healthy_range(h, True)
    state = {'bmi_system': 'Metric (kg and cm)', 'bmi_w_metric': round(w, 1), 'bmi_h_metric': round(h, 1)}
    return Reply(f'**BMI {bmi:.1f}: {label}**\n\nFor a height of {h:.0f} cm, a BMI in the normal range is about '
                 f'{low_w:.1f} to {high_w:.1f} kg. BMI is a screening measure, not a diagnosis.', kind='tool',
                 actions=[_open_action('bmi', 'Open in BMI Calculator', state)], chips=['What do the BMI categories mean?'])


_CALC_NAMES = {'sqrt', 'abs', 'round', 'sin', 'cos', 'tan', 'log', 'ln', 'exp', 'pi', 'e', 'of'}


def calc_reply(text):
    low = _n(text)
    explicit = bool(re.match(r"^(?:please\s+)?(?:calculate|compute|calc|evaluate)\b", low))
    expr = re.sub(r"^(?:please\s+)?(?:calculate|compute|calc|evaluate|what is|what's|whats)\s+", '', low).rstrip('?=. ')
    percent = re.fullmatch(r'(\d+(?:\.\d+)?)\s*%\s*of\s*(\d+(?:\.\d+)?)', expr)
    if percent:
        part, whole = float(percent.group(1)), float(percent.group(2))
        return Reply(f'**{part:g}% of {whole:g} = {_fmt(part * whole / 100)}**', kind='tool')
    if not re.search(r'\d', expr) or not re.search(r'[+\-*/^×÷]|\w\(', expr):
        return None
    if any(w not in _CALC_NAMES for w in re.findall(r'[a-z]+', expr)):
        return None
    try:
        value = tools.safe_eval(expr)
    except ValueError as error:
        return Reply(str(error), kind='tool') if explicit else None
    note = '\n\n*Trig functions use radians.*' if re.search(r'sin|cos|tan', expr) else ''
    return Reply(f'**{expr} = {_fmt(value)}**{note}', kind='tool')


# ---------------------------------------------------------------------------
# Chess lookups
# ---------------------------------------------------------------------------

def _strip_rank(name):
    return re.sub(r'^\d+\.\s*', '', name)


def _build_chess_index():
    items = []
    for _, terms in cd.GLOSSARY.items():
        for term, meaning in terms:
            items.append(('term', term, meaning, ''))
    for _, _, openings in cd.OPENING_GROUPS:
        for name, moves, text in openings:
            items.append(('opening', name, text, moves))
    for _, tactics in cd.TACTICS.items():
        for name, text, example in tactics:
            items.append(('tactic', _strip_rank(name), text, example))
    for name, country, achievement, description, _ in cd.PLAYERS:
        items.append(('player', _strip_rank(name), f'{description} ({country}; {achievement})', ''))
    for _, name, text in cd.PIECES:
        items.append(('piece', name, text, ''))
    for name, text in cd.RULES.items():
        items.append(('rule', name, text, ''))
    return [(kind, name, text, extra, _n(name).replace("'", '')) for kind, name, text, extra in items]


CHESS_INDEX = _build_chess_index()


def chess_reply(text, page_key):
    query = _n(text).replace("'", '')
    if len(query.split()) > 9:
        return None
    chess_context = 'chess' in query or page_key == 'chess'
    best, best_len = None, 0
    for item in CHESS_INDEX:
        name_norm = item[4]
        if (len(name_norm) >= 6 or chess_context) and re.search(rf'\b{re.escape(name_norm)}\b', query):
            if len(name_norm) > best_len:
                best, best_len = item, len(name_norm)
    if best is None and chess_context:
        cleaned = re.sub(r"^(?:what is|what's|define|explain|tell me about|meaning of)\s+(?:a |an |the )?", '', query).strip(' ?')
        names = [i[4] for i in CHESS_INDEX]
        close = difflib.get_close_matches(cleaned, names, n=1, cutoff=0.82)
        if close:
            best = next(i for i in CHESS_INDEX if i[4] == close[0])
    if best is None:
        return None
    kind, name, meaning, extra, _ = best
    labels = {'term': 'chess term', 'opening': 'opening', 'tactic': 'tactic', 'player': 'chess legend',
              'piece': 'piece', 'rule': 'rule'}
    body = f'**{name}** ({labels[kind]})\n\n{meaning}'
    if kind == 'opening':
        body = f'**{name}** (opening)\n\n`{extra}`\n\n{meaning}'
    elif kind == 'tactic':
        body += f'\n\n*Example: {extra}*'
    return Reply(body, kind='lookup', actions=[_open_action('chess')], chips=_page_chips('chess')[:2] + ['List all pages'])


# ---------------------------------------------------------------------------
# Pokémon lookups
# ---------------------------------------------------------------------------

@st.cache_data(ttl=86400)
def _species_names():
    response = requests.get(f'{POKEAPI}/pokemon-species/?limit=2000', timeout=15)
    response.raise_for_status()
    return [item['name'] for item in response.json()['results']]


@st.cache_data(ttl=86400)
def _pokemon_summary(name):
    species = requests.get(f'{POKEAPI}/pokemon-species/{name}', timeout=15)
    species.raise_for_status()
    species = species.json()
    default = next((v['pokemon']['name'] for v in species.get('varieties', []) if v.get('is_default')), name)
    details = requests.get(f'{POKEAPI}/pokemon/{default}', timeout=15)
    details.raise_for_status()
    details = details.json()
    entries = [re.sub(r'\s+', ' ', e['flavor_text'].replace('\x0c', ' ')) for e in species.get('flavor_text_entries', [])
               if e['language']['name'] == 'en']
    genus = next((g['genus'] for g in species.get('genera', []) if g['language']['name'] == 'en'), 'Pokémon')
    return {
        'id': species['id'], 'types': [t['type']['name'].title() for t in details['types']],
        'height': details['height'] / 10, 'weight': details['weight'] / 10, 'genus': genus,
        'entry': entries[-1] if entries else '',
    }


def pokemon_reply(text, page_key):
    words = _words(text)
    if len(words) > 8:
        return None
    wants = 'pokemon' in words or 'pokedex' in words or page_key == 'pokemon' or len(words) <= 4
    if not wants:
        return None
    candidates = [w for w in words if len(w) >= 3 and w not in {'pokemon', 'pokedex', 'the', 'about', 'tell', 'what', 'who', 'show'}]
    if not candidates:
        return None
    try:
        names = set(_species_names())
    except Exception:
        return None
    name = next((w for w in candidates if w in names), None)
    if not name:
        return None
    try:
        info = _pokemon_summary(name)
    except Exception:
        return Reply(f"I couldn't load **{name.title()}** right now. Try the Pokémon page.", kind='lookup',
                     actions=[_open_action('pokemon', state={'pk_query': name})])
    sentence = re.split(r'(?<=[.!?])\s', info['entry'])[0] if info['entry'] else ''
    text_out = (f"**{name.replace('-', ' ').title()}** (#{info['id']:04d})\n\n{' / '.join(info['types'])} · "
                f"{info['height']:.1f} m · {info['weight']:.1f} kg\n\n*{info['genus']}.* {sentence}")
    return Reply(text_out, kind='lookup', actions=[_open_action('pokemon', 'Open in the Pokédex', {'pk_query': name})],
                 chips=['Tell me about Eevee', 'What does shiny mean?'])


# ---------------------------------------------------------------------------
# Main entry point
# ---------------------------------------------------------------------------

def _capabilities(page_key):
    return Reply(
        '**Here is what I can do:**\n\n'
        '- **Take you anywhere:** "open the Pokédex", "take me to the chess page"\n'
        '- **Convert and calculate:** "convert 5 km to miles", "100 php to usd", "BMI for 70 kg and 175 cm", "15% of 200"\n'
        '- **Look things up:** chess terms, openings and tactics; any Pokémon\n'
        '- **Explain pages:** "how do I use the unit converter?"\n\n'
        'I am a helper built into this website, not a general-purpose AI, so I stick to what is here.',
        chips=list(dict.fromkeys(_page_chips(page_key)[:3] + ['List all pages'])),
    )


def respond(prompt, ctx, page_key='home'):
    text = prompt.strip()
    low = ' '.join(_words(text))
    page = page_by_key(page_key) or PAGES[0]

    # greetings and small talk
    if len(low.split()) <= 4 and re.search(r'\b(hi|hello|hey|yo|kumusta|good (morning|afternoon|evening))\b', low):
        return Reply(f"Hi! 👋 You're on **{page['title']}**. How can I help?", chips=_page_chips(page_key))
    if len(low.split()) <= 6 and re.search(r'\b(thanks|thank you|salamat|ty)\b', low):
        return Reply(random.choice(["You're welcome! 😊", 'Happy to help! 🙌', 'Anytime!']), chips=_page_chips(page_key))
    if len(low.split()) <= 5 and re.search(r'\b(bye|goodbye|see you)\b', low):
        return Reply('Goodbye! I will be here in the corner if you need me. 👋')
    if re.search(r'\b(who|what) are you\b|\byour name\b|\bare you (an? )?(ai|bot|human|real)\b', low):
        return Reply("I'm the **site assistant** for The Engineer's Hub, a helper built into this website. 🤖 I can "
                     'navigate, convert, look things up and explain pages. I am not a general-purpose AI, so I stick '
                     'to what is on this site.', chips=['What can you do?', 'List all pages'])

    # help and site-level questions
    if re.search(r'\b(what can you do|what can i do|your features|capabilities|commands|menu)\b', low) or low in ('help', 'help me'):
        if re.search(r'\bwhat can i do\b', low) and re.search(r'\b(here|this page)\b', low):
            return page_info_reply(page, True)
        return _capabilities(page_key)
    if re.search(r'\b(this page|this tool|this section|here)\b', low) and (_HELP.search(low) or 'what can i do' in low):
        return page_info_reply(page, True)
    if re.search(r'\b(list|show|all|what)\b.*\b(pages|sections|tools|menu|sitemap|site map)\b', low) or \
            re.search(r"\bwhat'?s? (is )?(on|in) (this|the) (site|website|app)\b", low):
        return pages_list_reply()
    if re.search(r"\bwhat is (this|the engineer'?s hub)\b.*\b(site|website|app|hub)?\b", low) and \
            re.search(r'\b(site|website|app|hub)\b', low):
        return Reply("**The Engineer's Hub** is a personal engineering toolbox and portfolio: unit, currency and BMI "
                     'tools, a chess corner, a Pokédex, and a profile page. Tap a card on Home or use the sidebar '
                     'to explore.', actions=[_open_action('home')], chips=['List all pages', 'What can you do?'])
    if re.search(r'\b(contact|email|e-mail|phone|reach|message)\b.*\b(developer|owner|creator|author|him|her|them|you)\b|'
                 r'\bhow (can|do) i (contact|reach)\b|\bwho (made|created|built|developed|owns|is behind)\b|'
                 r'\b(developer|creator|owner|author)\b', low):
        profile = page_by_key('profile')
        return Reply("Everything about the person behind this site, including education and contact details, lives on "
                     'the **Profile** page. I keep personal details out of the chat.',
                     actions=[_open_action('profile', 'Open Profile')], chips=_page_chips(page_key)[:2])
    if re.search(r'\b(privacy|private|store|stored|saved|track|tracking|cookies?|login|log in|sign in|account|password)\b', low):
        return Reply('There is no account or login. What you type into the assistant is kept only for this browser '
                     'session. Currency rates come from Frankfurter, Pokémon data from PokéAPI, and some chess images '
                     'from Wikimedia Commons.', chips=['What can you do?'])
    if re.search(r'\b(offline|internet|connection|wifi|wi-fi)\b', low):
        return Reply('The Unit Converter, BMI Calculator and most of the Chess Corner work on their own. The Currency '
                     'Converter and the Pokédex fetch live data, so they need an internet connection.',
                     chips=['List all pages'])
    if re.search(r'\b(free|cost|price|pay|paid)\b', low):
        return Reply('Everything on this site is free to use. 😊', chips=['What can you do?'])
    if re.search(r'\bwhere do the (rates|exchange rates) come from\b|\bexchange rate source\b', low):
        return Reply('Rates come from the Frankfurter API (published reference rates) and are cached for an hour. '
                     'They are reference rates, not live trading prices.', actions=[_open_action('currency')])
    if re.search(r'\bwhat do the bmi categories mean\b|\bbmi categories\b', low):
        return Reply('**BMI categories (adults):** under 18.5 underweight, 18.5 to 24.9 normal weight, 25 to 29.9 '
                     'overweight, 30 and above obesity. BMI is a screening measure, not a diagnosis.',
                     actions=[_open_action('bmi')])
    if re.search(r'\bshiny\b', low) and not re.search(r'\bpikachu|\bcharizard', low):
        return Reply('A **shiny** Pokémon is a rare alternate-color version. On the Pokédex page, switch on the '
                     '✨ Shiny toggle to see the shiny artwork.', actions=[_open_action('pokemon')])

    # unit follow-ups and quick tools (before page matching, so "5 m to ft" is never taken for a page name)
    follow = unit_followup_reply(low, ctx)
    if follow:
        return follow
    for tool in (lambda: convert_units_reply(text, ctx), lambda: convert_currency_reply(text), lambda: bmi_reply(text),
                 lambda: calc_reply(text)):
        reply = tool()
        if reply:
            return reply

    # navigation and page help
    target = find_page(low)
    if target and (_NAV.search(low) or _HELP.search(low)):
        if target['key'] == page_key and _NAV.search(low):
            return Reply(f"You're already on **{target['title']}**. " + target['summary'], kind='nav',
                         chips=_page_chips(page_key))
        return page_info_reply(target, bool(_HELP.search(low)))

    # lookups (chess terms, Pokémon), then a bare page name such as "chess" or "currency"
    reply = chess_reply(text, page_key) or pokemon_reply(text, page_key)
    if reply:
        return reply
    if target and len(low.split()) <= 4:
        return page_info_reply(target, False)
    if page_key == 'chess' and re.match(r"^(what is|what's|define|explain|tell me about|meaning of)\b", low):
        return Reply("I couldn't find that in the Chess Corner. Try the search box on the **Glossary** tab, or ask about an "
                     'opening, tactic or player.', kind='lookup', chips=_page_chips('chess'))

    # fuzzy fallback
    guess = fuzzy_page(low)
    if guess:
        reply = page_info_reply(guess, False)
        reply.text = f"I'm not sure I understood, but this might help:\n\n{reply.text}"
        return reply
    return Reply("I'm not sure about that one. 🤔 I can open pages, convert units and currencies, check BMI, look up chess "
                 'terms and Pokémon, and explain how this site works.', kind='unknown',
                 chips=_page_chips(page_key)[:2] + ['What can you do?', 'List all pages'])


# ---------------------------------------------------------------------------
# UI: floating button + chat dialog
# ---------------------------------------------------------------------------


FAB_CSS = """
/* Compact floating assistant button */
.st-key-assistant_fab {
    position: fixed;
    right: 20px;
    bottom: 20px;
    z-index: 1000;
    width: auto !important;
}

.st-key-assistant_fab button {
    width: 48px !important;
    height: 48px !important;
    min-height: 48px !important;
    padding: 0 !important;
    border-radius: 50% !important;
    font-size: 20px !important;

    background: linear-gradient(
        135deg,
        var(--accent, #3b82f6),
        var(--accent2, #06b6d4)
    ) !important;

    border: 2px solid rgba(255,255,255,0.15) !important;
    box-shadow: 0 5px 18px rgba(0,0,0,0.35) !important;
    transition: all 0.2s ease !important;
}

.st-key-assistant_fab button:hover {
    transform: scale(1.08);
    box-shadow: 0 7px 22px rgba(0,0,0,0.45) !important;
}

.st-key-assistant_fab button p {
    font-size: 20px !important;
    margin: 0 !important;
}
"""


_TOKEN_RE = re.compile(r'`[^`]*`|\*\*[^*]+\*\*|\S+|\s+')


def typewriter(text, total_seconds=1.2):
    tokens = _TOKEN_RE.findall(text)
    words = [t for t in tokens if not t.isspace()]
    delay = min(0.025, total_seconds / max(1, len(words)))
    for token in tokens:
        yield token
        if not token.isspace():
            time.sleep(delay)


def _greeting(page_key):
    page = page_by_key(page_key) or PAGES[0]
    return Reply(
        f"Hi! I'm the site assistant. 👋 You're on **{page['title']}**.\n\nI can take you to any page, convert "
        'units and currencies, check BMI, look up chess terms and Pokémon, and explain how things work.',
        chips=_page_chips(page_key),
    )


def _init_state(page_key):
    if 'assistant_messages' not in st.session_state:
        greeting = _greeting(page_key)
        st.session_state.assistant_messages = [{'role': 'assistant', 'content': greeting.text, 'actions': []}]
        st.session_state.assistant_chips = greeting.chips
        st.session_state.assistant_ctx = {}
    if st.session_state.get('assistant_page') != page_key:
        st.session_state.assistant_page = page_key
        st.session_state.assistant_chips = _page_chips(page_key)


def _set_pending(prompt):
    st.session_state.assistant_pending = prompt


def _go(action):
    for key, value in action.get('state', {}).items():
        try:
            st.session_state[key] = value
        except Exception:
            pass  # the target page's widget is live right now; the page will open without pre-filled values
    st.switch_page(action['page'])


def render_chat(page_key):
    _init_state(page_key)
    messages = st.session_state.assistant_messages
    ctx = st.session_state.assistant_ctx
    page = page_by_key(page_key) or PAGES[0]

    head_left, head_right = st.columns([3, 1], vertical_alignment='center')
    head_left.caption(f"You're on **{page['icon']} {page['title']}**")
    if head_right.button('Clear chat', key='assistant_clear', width='stretch'):
        greeting = _greeting(page_key)
        st.session_state.assistant_messages = [{'role': 'assistant', 'content': greeting.text, 'actions': []}]
        st.session_state.assistant_chips = greeting.chips
        st.session_state.assistant_ctx = {}
        messages, ctx = st.session_state.assistant_messages, st.session_state.assistant_ctx

    history_box = st.container(height=380, border=False)
    chips_box = st.container()
    with st.form('assistant_form', clear_on_submit=True, border=False):
        input_col, send_col = st.columns([5, 1], vertical_alignment='bottom')
        typed = input_col.text_input('Ask the assistant', label_visibility='collapsed',
                                     placeholder='Ask me to open a page, convert something...', max_chars=MAX_INPUT_CHARS)
        sent = send_col.form_submit_button('Send', type='primary', width='stretch')

    prompt = st.session_state.pop('assistant_pending', None)
    if sent and typed.strip():
        prompt = typed.strip()
    animate = False
    if prompt:
        reply = respond(prompt[:MAX_INPUT_CHARS], ctx, page_key)
        messages.append({'role': 'user', 'content': prompt[:MAX_INPUT_CHARS], 'actions': []})
        messages.append({'role': 'assistant', 'content': reply.text, 'actions': reply.actions})
        st.session_state.assistant_chips = reply.chips
        del messages[:-MAX_MESSAGES]
        animate = True

    with history_box:
        for index, message in enumerate(messages):
            is_last = index == len(messages) - 1
            with st.chat_message(message['role'], avatar='⚙️' if message['role'] == 'assistant' else None):
                if animate and is_last and message['role'] == 'assistant':
                    st.write_stream(typewriter(message['content']))
                else:
                    st.markdown(message['content'])
            if is_last and message['role'] == 'assistant':
                for action_index, action in enumerate(message.get('actions', [])[:8]):
                    if st.button(f"➜  {action['label']}", key=f'assistant_act_{len(messages)}_{action_index}'):
                        _go(action)

    with chips_box:
        chips = (st.session_state.assistant_chips or [])[:4]
        if chips:
            columns = st.columns(2)
            for index, chip in enumerate(chips):
                columns[index % 2].button(chip, key=f'assistant_chip_{len(messages)}_{index}', on_click=_set_pending,
                                          args=(chip,), width='stretch')


@st.dialog('💬 Site assistant', width='small')
def assistant_dialog(page_key='home'):
    render_chat(page_key)


def open_assistant(page_key='home'):
    """Open the chat window (call from a button handler)."""
    assistant_dialog(page_key)


def render_assistant_button(current_page):
    """Draw the floating chat button. Call once from app.py on every run."""
    st.markdown(f'<style>{FAB_CSS}</style>', unsafe_allow_html=True)
    page = page_by_title(getattr(current_page, 'title', '')) or PAGES[0]
    with st.container(key='assistant_fab'):
        if st.button('💬', key='assistant_open', help='Ask the site assistant'):
            assistant_dialog(page['key'])
