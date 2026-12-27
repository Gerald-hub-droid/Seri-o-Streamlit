
"""Site assistant: a floating helper available on every page.

It can:
  - take you to any page,
  - answer quick conversions, BMI checks and arithmetic,
  - look up chemical elements and periodic table information,
  - look up chess terms, openings, tactics and Pokémon,
  - explain how each page works.

It is a rule-based assistant that knows this website.
It is not a general-purpose AI.

Personal details of the site owner are never given out in chat;
it points to the Profile page instead.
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
from core.element_data import (
    ELEMENTS,
    find_element,
    search_elements,
)
from core.site import PAGES, page_by_key, page_by_title
from core.ui import PAGE_STORIES


POKEAPI = 'https://pokeapi.co/api/v2'
MAX_INPUT_CHARS = 300
MAX_MESSAGES = 60


@dataclass
class Reply:
    text: str
    kind: str = 'chat'
    chips: list = field(default_factory=list)
    actions: list = field(default_factory=list)


# ---------------------------------------------------------------------------
# SMALL HELPERS
# ---------------------------------------------------------------------------

def _n(text):
    """Normalize for matching: lowercase, no accents, straight apostrophes."""
    text = unicodedata.normalize('NFD', text.replace('’', "'"))
    return ''.join(
        c for c in text
        if unicodedata.category(c) != 'Mn'
    ).lower().strip()


def _words(text):
    return re.findall(r"[a-z0-9']+", _n(text))


def _open_action(page_key, label=None, state=None):
    page = page_by_key(page_key)

    if not page:
        return {}

    return {
        'label': label or f"Open {page['title']}",
        'page': page['path'],
        'state': state or {},
    }


def _page_chips(page_key):
    page = page_by_key(page_key) or PAGES[0]
    chips = []

    for chip in list(page['prompts']) + [
        'What can you do?',
        'List all pages',
    ]:
        if chip not in chips:
            chips.append(chip)

    return chips


def _fmt(value):
    return f'{value:,.6g}'


# ---------------------------------------------------------------------------
# PAGE FINDING AND SITE QUESTIONS
# ---------------------------------------------------------------------------

_NAV = re.compile(
    r"\b(open|go to|goto|take me to|bring me to|show me|launch|"
    r"visit|navigate to|switch to|head to|jump to|take me)\b"
)

_HELP = re.compile(
    r"\b(how (?:do|can|to|does)|how do i|help|explain|what does|"
    r"what is the|guide|tutorial|instructions|how it works|"
    r"use the|using)\b"
)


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
    lines = [
        f"**{page['icon']} {page['title']}**",
        page['summary'],
    ]

    if with_steps:
        lines.append('')
        lines += [
            f'{i}. {step}'
            for i, step in enumerate(page['steps'], 1)
        ]

    return Reply(
        '\n'.join(lines),
        kind='nav',
        actions=[_open_action(page['key'])],
        chips=_page_chips(page['key']),
    )


def pages_list_reply():
    lines = [
        '**Here is everything on this site:**',
        '',
    ]

    for page in PAGES:
        lines.append(
            f"- {page['icon']} **{page['title']}**: {page['summary']}"
        )

    return Reply(
        '\n'.join(lines),
        kind='nav',
        actions=[
            _open_action(p['key'])
            for p in PAGES
            if p['key'] != 'home'
        ],
        chips=[
            'What can you do?',
            'Convert 5 km to miles',
        ],
    )


def fuzzy_page(text):
    query = {
        w for w in _words(text)
        if len(w) > 3
    }

    best, best_score = None, 0

    for page in PAGES:
        haystack = {
            w for w in _words(
                ' '.join(
                    [page['summary']]
                    + page['steps']
                    + page['keywords']
                )
            )
            if len(w) > 3
        }

        score = len(query & haystack)

        if score > best_score:
            best, best_score = page, score

    return best if best_score >= 2 else None


# ---------------------------------------------------------------------------
# PERIODIC TABLE AND CHEMICAL ELEMENT LOOKUPS
# ---------------------------------------------------------------------------

ELEMENT_FAMILIES = {
    'noble gases': 'Noble gas',
    'noble gas': 'Noble gas',
    'halogens': 'Halogen',
    'halogen': 'Halogen',
    'alkali metals': 'Alkali metal',
    'alkali metal': 'Alkali metal',
    'alkaline earth metals': 'Alkaline earth metal',
    'alkaline earth metal': 'Alkaline earth metal',
    'transition metals': 'Transition metal',
    'transition metal': 'Transition metal',
    'metalloids': 'Metalloid',
    'metalloid': 'Metalloid',
    'nonmetals': 'Nonmetal',
    'non-metals': 'Nonmetal',
    'nonmetal': 'Nonmetal',
    'lanthanides': 'Lanthanide',
    'lanthanide': 'Lanthanide',
    'actinides': 'Actinide',
    'actinide': 'Actinide',
    'post-transition metals': 'Post-transition metal',
    'post transition metals': 'Post-transition metal',
    'post-transition metal': 'Post-transition metal',
}


def _element_family_reply(text):
    """Answer questions asking for elements in a particular family."""

    low = _n(text)

    for phrase, category in ELEMENT_FAMILIES.items():
        if phrase not in low:
            continue

        elements = [
            element for element in ELEMENTS
            if element['category'] == category
        ]

        if not elements:
            continue

        names = ', '.join(
            f"{element['name']} ({element['symbol']})"
            for element in elements
        )

        return Reply(
            f"**{category}s**\n\n"
            f"There are {len(elements)} elements classified as "
            f"{category.lower()} in this database:\n\n"
            f"{names}\n\n"
            "You can select any of these elements in the Periodic Table.",
            kind='lookup',
            actions=[
                _open_action(
                    'periodic_table',
                    'Open Periodic Table',
                )
            ],
            chips=[
                'What are the noble gases?',
                'Tell me about Iron.',
                'What is the atomic number of Gold?',
            ],
        )

    return None


def _extract_element_query(text):
    """Extract an element name, symbol, or atomic number from a question."""

    low = _n(text)

    patterns = [
        r'\b(?:tell me about|information about|info about|'
        r'details about|describe|explain)\s+(?:the element\s+)?(.+?)\??$',

        r'\b(?:what is|what\'s|whats|give me)\s+'
        r'(?:the element\s+)?(.+?)\??$',

        r'\b(?:atomic number|atomic mass|atomic weight|'
        r'chemical symbol|symbol|element name)\s+'
        r'(?:of|for)\s+(.+?)\??$',

        r'\b(?:properties|details|information)\s+'
        r'(?:of|for)\s+(.+?)\??$',
    ]

    for pattern in patterns:
        match = re.search(pattern, low)

        if match:
            candidate = match.group(1).strip()
            candidate = re.sub(
                r'^(?:the element|element)\s+',
                '',
                candidate,
            )
            candidate = candidate.strip(' ?.,!')

            if candidate:
                return candidate

    return None


def _element_property_reply(element, property_name):
    """Answer a specific question about a selected element."""

    name = element['name']
    symbol = element['symbol']

    properties = {
        'atomic number': (
            f"The atomic number of **{name}** ({symbol}) is "
            f"**{element['number']}**."
        ),
        'atomic mass': (
            f"The atomic mass of **{name}** ({symbol}) is "
            f"**{element['mass']} u**."
        ),
        'atomic weight': (
            f"The listed atomic mass of **{name}** ({symbol}) is "
            f"**{element['mass']} u**."
        ),
        'symbol': (
            f"The chemical symbol of **{name}** is "
            f"**{symbol}**."
        ),
        'group': (
            f"**{name}** ({symbol}) belongs to "
            f"**Group {element['group']}**."
            if element['group']
            else f"**{name}** ({symbol}) is an f-block element. "
                 "Its group is not assigned in this database."
        ),
        'period': (
            f"**{name}** ({symbol}) belongs to "
            f"**Period {element['period']}**."
        ),
        'classification': (
            f"**{name}** ({symbol}) is classified as a "
            f"**{element['category']}**."
        ),
        'state': (
            f"The listed physical state of **{name}** "
            f"({symbol}) is **{element['state']}**."
        ),
    }

    answer = properties.get(property_name)

    if not answer:
        return None

    return Reply(
        answer,
        kind='lookup',
        actions=[
            _open_action(
                'periodic_table',
                'Open in Periodic Table',
            )
        ],
        chips=[
            f'Tell me about {name}.',
            f'What is the atomic mass of {name}?',
            'What are the noble gases?',
        ],
    )


def element_reply(text):
    """Answer questions about chemical elements."""

    low = _n(text)

    if not re.search(
        r'\b(element|elements|atomic|atom|symbol|'
        r'periodic table|chemical|metalloid|metal|'
        r'nonmetal|halogen|noble gas|lanthanide|actinide)\b',
        low,
    ):
        return None

    # Family questions first.
    family_reply = _element_family_reply(text)

    if family_reply:
        return family_reply

    property_patterns = [
        (
            'atomic number',
            r'\b(?:atomic number|number of protons|proton number)\b',
        ),
        (
            'atomic mass',
            r'\b(?:atomic mass|mass of the atom)\b',
        ),
        (
            'atomic weight',
            r'\b(?:atomic weight)\b',
        ),
        (
            'symbol',
            r'\b(?:chemical symbol|element symbol|symbol)\b',
        ),
        (
            'group',
            r'\bgroup\b',
        ),
        (
            'period',
            r'\bperiod\b',
        ),
        (
            'classification',
            r'\b(?:classification|classified|family|type of element)\b',
        ),
        (
            'state',
            r'\b(?:physical state|state of matter|solid|liquid|gas)\b',
        ),
    ]

    property_name = None

    for name, pattern in property_patterns:
        if re.search(pattern, low):
            property_name = name
            break

    candidate = _extract_element_query(text)

    if candidate:
        # Remove common question endings and punctuation.
        candidate = re.sub(
            r'\b(?:please|element|elements|chemical)\b',
            '',
            candidate,
        ).strip()

        element = find_element(candidate)

        if not element:
            # Try matching a name or symbol within a longer question.
            words = candidate.split()

            for length in range(len(words), 0, -1):
                for start in range(len(words) - length + 1):
                    possible = ' '.join(
                        words[start:start + length]
                    )
                    element = find_element(possible)

                    if element:
                        break

                if element:
                    break

        if element:
            if property_name:
                return _element_property_reply(
                    element,
                    property_name,
                )

            return Reply(
                f"**{element['name']} ({element['symbol']})**\n\n"
                f"- **Atomic number:** {element['number']}\n"
                f"- **Atomic mass:** {element['mass']} u\n"
                f"- **Group:** "
                f"{element['group'] if element['group'] else 'f-block'}\n"
                f"- **Period:** {element['period']}\n"
                f"- **Classification:** {element['category']}\n"
                f"- **Physical state:** {element['state']}\n\n"
                "Open the Periodic Table for more information.",
                kind='lookup',
                actions=[
                    _open_action(
                        'periodic_table',
                        'Open in Periodic Table',
                    )
                ],
                chips=[
                    f'What is the atomic number of {element["name"]}?',
                    f'What is the symbol of {element["name"]}?',
                    'What are the noble gases?',
                ],
            )

    # Handle questions with the element mentioned before the property.
    for element in ELEMENTS:
        name = element['name'].lower()
        symbol = element['symbol'].lower()

        if re.search(rf'\b{re.escape(name)}\b', low):
            if property_name:
                return _element_property_reply(
                    element,
                    property_name,
                )

        elif re.search(rf'\b{re.escape(symbol)}\b', low):
            if property_name:
                return _element_property_reply(
                    element,
                    property_name,
                )

    # Direct element name or symbol.
    cleaned = low.strip(' ?.,!')

    element = find_element(cleaned)

    if element:
        return Reply(
            f"**{element['name']} ({element['symbol']})**\n\n"
            f"- **Atomic number:** {element['number']}\n"
            f"- **Atomic mass:** {element['mass']} u\n"
            f"- **Classification:** {element['category']}\n"
            f"- **Period:** {element['period']}\n"
            f"- **Physical state:** {element['state']}",
            kind='lookup',
            actions=[
                _open_action(
                    'periodic_table',
                    'Open in Periodic Table',
                )
            ],
            chips=[
                'Tell me about Iron.',
                'What are the noble gases?',
            ],
        )

    return None


# ---------------------------------------------------------------------------
# QUICK TOOLS
# ---------------------------------------------------------------------------

_NUMBER = r'-?\d[\d,]*(?:\.\d+)?(?:e[+-]?\d+)?'

_CONVERT_RE = re.compile(
    rf"^(?:please\s+)?(?:convert\s+|how much is\s+|what is\s+|"
    rf"what's\s+|whats\s+)?({_NUMBER})\s*([^\d]+?)\s+"
    rf"(?:to|in|into|as)\s+(.+?)\s*\??$",
    re.IGNORECASE,
)


def _unit_state(value, category, source, target):
    return {
        'uc_category': category,
        'uc_value': float(value),
        f'uc_from_{category}': source,
        f'uc_to_{category}': target,
    }


def _unit_chips(category, source, target):
    names = (
        tools.TEMPERATURES
        if category == 'Temperature'
        else list(tools.UNITS[category])
    )

    others = [
        tools.short_name(u)
        for u in names
        if u not in (source, target)
    ]

    return [
        f'and in {name}?'
        for name in others[:2]
    ] + ['What can you do?']


def convert_units_reply(text, ctx):
    match = _CONVERT_RE.match(text.strip())

    if not match:
        return None

    value = float(match.group(1).replace(',', ''))

    source = tools.resolve_unit(match.group(2))
    target = tools.resolve_unit(match.group(3))

    if not source or not target:
        return None

    if source[0] != target[0]:
        return Reply(
            f"I can't convert **{match.group(2).strip()}** "
            f"({source[0].lower()}) to "
            f"**{match.group(3).strip()}** "
            f"({target[0].lower()}). They measure different things.",
            kind='tool',
        )

    return _units_answer(
        value,
        source[0],
        source[1],
        target[1],
        ctx,
    )


def _units_answer(value, category, source, target, ctx):
    result = tools.convert(
        category,
        value,
        source,
        target,
    )

    ctx['last_unit'] = {
        'value': value,
        'category': category,
        'source': source,
    }

    text = (
        f'**{value:g} {tools.short_name(source)} = '
        f'{_fmt(result)} {tools.short_name(target)}**\n\n'
        f'{category} conversion.'
    )

    return Reply(
        text,
        kind='tool',
        chips=_unit_chips(category, source, target),
        actions=[
            _open_action(
                'unit',
                'Open in Unit Converter',
                _unit_state(
                    value,
                    category,
                    source,
                    target,
                ),
            )
        ],
    )


def unit_followup_reply(low, ctx):
    last = ctx.get('last_unit')

    if not last or len(low.split()) > 4:
        return None

    match = re.match(
        r"^(?:and |what about |how about |now |then )?"
        r"(?:in |to |into )?([a-z/²³° ]{1,25})\??$",
        low,
    )

    if not match:
        return None

    target = tools.resolve_unit(match.group(1))

    if not target or target[0] != last['category']:
        return None

    return _units_answer(
        last['value'],
        last['category'],
        last['source'],
        target[1],
        ctx,
    )


_CURRENCY_RE = re.compile(
    rf"^(?:please\s+)?(?:convert\s+|how much is\s+|what is\s+|"
    rf"what's\s+)?({_NUMBER})\s*([a-z ]+?)\s+"
    rf"(?:to|in|into|as)\s+([a-z ]+?)\s*\??$",
    re.IGNORECASE,
)


def convert_currency_reply(text):
    match = _CURRENCY_RE.match(text.strip())

    if not match:
        return None

    base = tools.resolve_currency(match.group(2))
    target = tools.resolve_currency(match.group(3))

    if not base or not target:
        return None

    amount = float(match.group(1).replace(',', ''))

    labels = {
        code: label
        for label, code in tools.CURRENCIES.items()
    }

    state = {
        'cc_amount': max(amount, 0.01),
        'cc_from': labels[base],
        'cc_to': labels[target],
    }

    action = [
        _open_action(
            'currency',
            'Open in Currency Converter',
            state,
        )
    ]

    if base == target:
        return Reply(
            f'**{amount:,.2f} {base}** is the same currency, '
            'so the amount is unchanged.',
            kind='tool',
            actions=action,
        )

    try:
        rate, date = tools.get_exchange_rate(base, target)

    except Exception:
        return Reply(
            "I couldn't reach the exchange-rate service right now. "
            "You can still try the Currency Converter page.",
            kind='tool',
            actions=action,
        )

    return Reply(
        f'**{amount:,.2f} {base} = '
        f'{amount * rate:,.2f} {target}**\n\n'
        f'1 {base} = {rate:,.6f} {target} '
        f'(reference rate, {date}).',
        kind='tool',
        actions=action,
        chips=[
            f'Convert 100 {target} to {base}',
            'What can you do?',
        ],
    )


def bmi_reply(text):
    low = _n(text)

    if not re.search(r'\bbmi\b|body mass', low):
        return None

    weight = re.search(
        r'(\d+(?:\.\d+)?)\s*'
        r'(kg|kgs|kilos?|kilograms?|lbs?|pounds?)\b',
        low,
    )

    height = re.search(
        r'(\d+(?:\.\d+)?)\s*'
        r'(cm|centimet\w+|m|met\w+|in|inch|inches)\b',
        low,
    )

    if not (weight and height):
        return None

    w, w_unit = float(weight.group(1)), weight.group(2)
    h, h_unit = float(height.group(1)), height.group(2)

    pounds = w_unit.startswith(('lb', 'pound'))

    if h_unit.startswith('m') and not h_unit.startswith(('cm', 'mm')):
        h *= 100

    elif h_unit.startswith(('in', 'inch')):
        h *= 2.54

    if pounds:
        w *= 0.45359237

    if not (20 <= h <= 260 and 2 <= w <= 500):
        return Reply(
            'Those numbers look unusual. Try something like '
            '"BMI for 70 kg and 175 cm".',
            kind='tool',
        )

    bmi = tools.bmi_value(w, h, True)
    label, _ = tools.bmi_category(bmi)
    low_w, high_w = tools.healthy_range(h, True)

    state = {
        'bmi_system': 'Metric (kg and cm)',
        'bmi_w_metric': round(w, 1),
        'bmi_h_metric': round(h, 1),
    }

    return Reply(
        f'**BMI {bmi:.1f}: {label}**\n\n'
        f'For a height of {h:.0f} cm, a BMI in the normal range '
        f'is about {low_w:.1f} to {high_w:.1f} kg. '
        'BMI is a screening measure, not a diagnosis.',
        kind='tool',
        actions=[
            _open_action(
                'bmi',
                'Open in BMI Calculator',
                state,
            )
        ],
        chips=[
            'What do the BMI categories mean?',
        ],
    )


_CALC_NAMES = {
    'sqrt', 'abs', 'round', 'sin', 'cos', 'tan',
    'log', 'ln', 'exp', 'pi', 'e', 'of',
}


def calc_reply(text):
    low = _n(text)

    explicit = bool(
        re.match(
            r"^(?:please\s+)?(?:calculate|compute|calc|evaluate)\b",
            low,
        )
    )

    expr = re.sub(
        r"^(?:please\s+)?(?:calculate|compute|calc|evaluate|"
        r"what is|what's|whats)\s+",
        '',
        low,
    ).rstrip('?=. ')

    percent = re.fullmatch(
        r'(\d+(?:\.\d+)?)\s*%\s*of\s*'
        r'(\d+(?:\.\d+)?)',
        expr,
    )

    if percent:
        part = float(percent.group(1))
        whole = float(percent.group(2))

        return Reply(
            f'**{part:g}% of {whole:g} = '
            f'{_fmt(part * whole / 100)}**',
            kind='tool',
        )

    if (
        not re.search(r'\d', expr)
        or not re.search(r'[+\-*/^×÷]|\w\(', expr)
    ):
        return None

    if any(
        w not in _CALC_NAMES
        for w in re.findall(r'[a-z]+', expr)
    ):
        return None

    try:
        value = tools.safe_eval(expr)

    except ValueError as error:
        return Reply(
            str(error),
            kind='tool',
        ) if explicit else None

    note = (
        '\n\n*Trig functions use radians.*'
        if re.search(r'sin|cos|tan', expr)
        else ''
    )

    return Reply(
        f'**{expr} = {_fmt(value)}**{note}',
        kind='tool',
    )


# ---------------------------------------------------------------------------
# CHESS LOOKUPS
# ---------------------------------------------------------------------------

def _strip_rank(name):
    return re.sub(r'^\d+\.\s*', '', name)


def _build_chess_index():
    items = []

    for _, terms in cd.GLOSSARY.items():
        for term, meaning in terms:
            items.append(
                ('term', term, meaning, '')
            )

    for _, _, openings in cd.OPENING_GROUPS:
        for name, moves, text in openings:
            items.append(
                ('opening', name, text, moves)
            )

    for _, tactics in cd.TACTICS.items():
        for name, text, example in tactics:
            items.append(
                ('tactic', _strip_rank(name), text, example)
            )

    for name, country, achievement, description, _ in cd.PLAYERS:
        items.append(
            (
                'player',
                _strip_rank(name),
                f'{description} ({country}; {achievement})',
                '',
            )
        )

    for _, name, text in cd.PIECES:
        items.append(
            ('piece', name, text, '')
        )

    for name, text in cd.RULES.items():
        items.append(
            ('rule', name, text, '')
        )

    return [
        (
            kind,
            name,
            text,
            extra,
            _n(name).replace("'", ''),
        )
        for kind, name, text, extra in items
    ]


CHESS_INDEX = _build_chess_index()


def chess_reply(text, page_key):
    query = _n(text).replace("'", '')

    if len(query.split()) > 9:
        return None

    chess_context = (
        'chess' in query
        or page_key == 'chess'
    )

    best, best_len = None, 0

    for item in CHESS_INDEX:
        name_norm = item[4]

        if (
            (len(name_norm) >= 6 or chess_context)
            and re.search(
                rf'\b{re.escape(name_norm)}\b',
                query,
            )
        ):
            if len(name_norm) > best_len:
                best, best_len = item, len(name_norm)

    if best is None and chess_context:
        cleaned = re.sub(
            r"^(?:what is|what's|define|explain|tell me about|"
            r"meaning of)\s+(?:a |an |the )?",
            '',
            query,
        ).strip(' ?')

        names = [
            i[4] for i in CHESS_INDEX
        ]

        close = difflib.get_close_matches(
            cleaned,
            names,
            n=1,
            cutoff=0.82,
        )

        if close:
            best = next(
                i for i in CHESS_INDEX
                if i[4] == close[0]
            )

    if best is None:
        return None

    kind, name, meaning, extra, _ = best

    labels = {
        'term': 'chess term',
        'opening': 'opening',
        'tactic': 'tactic',
        'player': 'chess legend',
        'piece': 'piece',
        'rule': 'rule',
    }

    body = f'**{name}** ({labels[kind]})\n\n{meaning}'

    if kind == 'opening':
        body = (
            f'**{name}** (opening)\n\n'
            f'`{extra}`\n\n{meaning}'
        )

    elif kind == 'tactic':
        body += f'\n\n*Example: {extra}*'

    return Reply(
        body,
        kind='lookup',
        actions=[_open_action('chess')],
        chips=_page_chips('chess')[:2] + ['List all pages'],
    )


# ---------------------------------------------------------------------------
# POKÉMON LOOKUPS
# ---------------------------------------------------------------------------

@st.cache_data(ttl=86400)
def _species_names():
    response = requests.get(
        f'{POKEAPI}/pokemon-species/?limit=2000',
        timeout=15,
    )

    response.raise_for_status()

    return [
        item['name']
        for item in response.json()['results']
    ]


@st.cache_data(ttl=86400)
def _pokemon_summary(name):
    species = requests.get(
        f'{POKEAPI}/pokemon-species/{name}',
        timeout=15,
    )

    species.raise_for_status()
    species = species.json()

    default = next(
        (
            v['pokemon']['name']
            for v in species.get('varieties', [])
            if v.get('is_default')
        ),
        name,
    )

    details = requests.get(
        f'{POKEAPI}/pokemon/{default}',
        timeout=15,
    )

    details.raise_for_status()
    details = details.json()

    entries = [
        re.sub(
            r'\s+',
            ' ',
            e['flavor_text'].replace('\x0c', ' '),
        )
        for e in species.get('flavor_text_entries', [])
        if e['language']['name'] == 'en'
    ]

    genus = next(
        (
            g['genus']
            for g in species.get('genera', [])
            if g['language']['name'] == 'en'
        ),
        'Pokémon',
    )

    return {
        'id': species['id'],
        'types': [
            t['type']['name'].title()
            for t in details['types']
        ],
        'height': details['height'] / 10,
        'weight': details['weight'] / 10,
        'genus': genus,
        'entry': entries[-1] if entries else '',
    }


def pokemon_reply(text, page_key):
    words = _words(text)

    if len(words) > 8:
        return None

    wants = (
        'pokemon' in words
        or 'pokedex' in words
        or page_key == 'pokemon'
        or len(words) <= 4
    )

    if not wants:
        return None

    candidates = [
        w for w in words
        if len(w) >= 3
        and w not in {
            'pokemon', 'pokedex', 'the',
            'about', 'tell', 'what', 'who', 'show',
        }
    ]

    if not candidates:
        return None

    try:
        names = set(_species_names())

    except Exception:
        return None

    name = next(
        (w for w in candidates if w in names),
        None,
    )

    if not name:
        return None

    try:
        info = _pokemon_summary(name)

    except Exception:
        return Reply(
            f"I couldn't load **{name.title()}** right now. "
            "Try the Pokémon page.",
            kind='lookup',
            actions=[
                _open_action(
                    'pokemon',
                    state={'pk_query': name},
                )
            ],
        )

    sentence = (
        re.split(r'(?<=[.!?])\s', info['entry'])[0]
        if info['entry']
        else ''
    )

    text_out = (
        f"**{name.replace('-', ' ').title()}** "
        f"(#{info['id']:04d})\n\n"
        f"{' / '.join(info['types'])} · "
        f"{info['height']:.1f} m · "
        f"{info['weight']:.1f} kg\n\n"
        f"*{info['genus']}.* {sentence}"
    )

    return Reply(
        text_out,
        kind='lookup',
        actions=[
            _open_action(
                'pokemon',
                'Open in the Pokédex',
                {'pk_query': name},
            )
        ],
        chips=[
            'Tell me about Eevee',
            'What does shiny mean?',
        ],
    )


# ---------------------------------------------------------------------------
# ASSISTANT CAPABILITIES
# ---------------------------------------------------------------------------

def _capabilities(page_key):
    return Reply(
        '**Here is what I can do:**\n\n'
        '- **Navigate:** Open any page on The Engineer\'s Hub.\n'
        '- **Convert and calculate:** Units, currencies, BMI and arithmetic.\n'
        '- **Explore science:** Look up chemical elements, atomic numbers, '
        'symbols, atomic masses, groups, periods and classifications.\n'
        '- **Look things up:** Chess terms, openings, tactics and Pokémon.\n'
        '- **Explain pages:** Learn how to use the features of this website.\n\n'
        'I am a rule-based helper built into this website, '
        'not a general-purpose AI.',
        chips=list(
            dict.fromkeys(
                _page_chips(page_key)[:3]
                + [
                    'Tell me about Iron.',
                    'List all pages',
                ]
            )
        ),
    )


# ---------------------------------------------------------------------------
# MAIN ENTRY POINT
# ---------------------------------------------------------------------------

def respond(prompt, ctx, page_key='home'):

    text = prompt.strip()
    low = ' '.join(_words(text))
    page = page_by_key(page_key) or PAGES[0]

    # GREETINGS AND SMALL TALK

    if (
        len(low.split()) <= 4
        and re.search(
            r'\b(hi|hello|hey|yo|kumusta|good '
            r'(morning|afternoon|evening))\b',
            low,
        )
    ):
        return Reply(
            f"Hi! I'm the site assistant. 👋 "
            f"You're on **{page['title']}**.\n\n"
            "I can navigate the website, convert units and currencies, "
            "calculate BMI, explore chemical elements, look up chess "
            "terms and Pokémon, and explain how things work.",
            chips=_page_chips(page_key),
        )

    if (
        len(low.split()) <= 6
        and re.search(r'\b(thanks|thank you|salamat|ty)\b', low)
    ):
        return Reply(
            random.choice([
                "You're welcome! 😊",
                'Happy to help! 🙌',
                'Anytime!',
            ]),
            chips=_page_chips(page_key),
        )

    if (
        len(low.split()) <= 5
        and re.search(r'\b(bye|goodbye|see you)\b', low)
    ):
        return Reply(
            'Goodbye! I will be here in the corner if you need me. 👋'
        )

    if re.search(
        r'\b(who|what) are you\b|\byour name\b|'
        r'\bare you (an? )?(ai|bot|human|real)\b',
        low,
    ):
        return Reply(
            "I'm the **site assistant** for The Engineer's Hub, "
            "a helper built into this website. 🤖 I can navigate, "
            "convert, calculate, explore chemical elements, look "
            "things up and explain pages. I am not a general-purpose "
            "AI, so I stick to what is on this site.",
            chips=[
                'What can you do?',
                'List all pages',
            ],
        )

    # HELP AND SITE-LEVEL QUESTIONS

    if (
        re.search(
            r'\b(what can you do|what can i do|your features|'
            r'capabilities|commands|menu)\b',
            low,
        )
        or low in ('help', 'help me')
    ):
        if (
            re.search(r'\bwhat can i do\b', low)
            and re.search(r'\b(here|this page)\b', low)
        ):
            return page_info_reply(page, True)

        return _capabilities(page_key)

    if (
        re.search(
            r'\b(this page|this tool|this section|here)\b',
            low,
        )
        and (
            _HELP.search(low)
            or 'what can i do' in low
        )
    ):
        return page_info_reply(page, True)

    if (
        re.search(
            r'\b(list|show|all|what)\b.*'
            r'\b(pages|sections|tools|menu|sitemap|site map)\b',
            low,
        )
        or re.search(
            r"\bwhat'?s? (is )?(on|in) (this|the) "
            r"(site|website|app)\b",
            low,
        )
    ):
        return pages_list_reply()

    if (
        re.search(
            r"\bwhat is (this|the engineer'?s hub)\b.*"
            r"\b(site|website|app|hub)?\b",
            low,
        )
        and re.search(r'\b(site|website|app|hub)\b', low)
    ):
        return Reply(
            "**The Engineer's Hub** is a personal engineering "
            "toolbox and portfolio: unit, currency and BMI tools, "
            "a Periodic Table of Elements, a chess corner, a "
            "Pokédex, and a profile page. Tap a card on Home or "
            "use the navigation bar to explore.",
            actions=[_open_action('home')],
            chips=[
                'List all pages',
                'What can you do?',
            ],
        )

    if re.search(
        r'\b(contact|email|e-mail|phone|reach|message)\b.*'
        r'\b(developer|owner|creator|author|him|her|them|you)\b|'
        r'\bhow (can|do) i (contact|reach)\b|'
        r'\bwho (made|created|built|developed|owns|is behind)\b|'
        r'\b(developer|creator|owner|author)\b',
        low,
    ):
        return Reply(
            "Everything about the person behind this site, "
            "including education and contact details, lives on "
            "the **Profile** page. I keep personal details out "
            "of the chat.",
            actions=[
                _open_action('profile', 'Open Profile')
            ],
            chips=_page_chips(page_key)[:2],
        )

    if re.search(
        r'\b(privacy|private|store|stored|saved|track|tracking|'
        r'cookies?|login|log in|sign in|account|password)\b',
        low,
    ):
        return Reply(
            'There is no account or login. What you type into '
            'the assistant is kept only for this browser session. '
            'Currency rates come from Frankfurter, Pokémon data '
            'from PokéAPI, and some chess images from Wikimedia Commons.',
            chips=['What can you do?'],
        )

    if re.search(
        r'\b(offline|internet|connection|wifi|wi-fi)\b',
        low,
    ):
        return Reply(
            'The Unit Converter, BMI Calculator, Periodic Table, '
            'and most of the Chess Corner work on their own. '
            'The Currency Converter and the Pokédex fetch live '
            'data, so they need an internet connection.',
            chips=['List all pages'],
        )

    if re.search(
        r'\b(free|cost|price|pay|paid)\b',
        low,
    ):
        return Reply(
            'Everything on this site is free to use. 😊',
            chips=['What can you do?'],
        )

    if re.search(
        r'\bwhere do the (rates|exchange rates) come from\b|'
        r'\bexchange rate source\b',
        low,
    ):
        return Reply(
            'Rates come from the Frankfurter API (published '
            'reference rates) and are cached for an hour. '
            'They are reference rates, not live trading prices.',
            actions=[_open_action('currency')],
        )

    if re.search(
        r'\bwhat do the bmi categories mean\b|'
        r'\bbmi categories\b',
        low,
    ):
        return Reply(
            '**BMI categories (adults):** under 18.5 underweight, '
            '18.5 to 24.9 normal weight, 25 to 29.9 overweight, '
            '30 and above obesity. BMI is a screening measure, '
            'not a diagnosis.',
            actions=[_open_action('bmi')],
        )

    if (
        re.search(r'\bshiny\b', low)
        and not re.search(r'\bpikachu|\bcharizard', low)
    ):
        return Reply(
            'A **shiny** Pokémon is a rare alternate-color version. '
            'On the Pokédex page, switch on the ✨ Shiny toggle '
            'to see the shiny artwork.',
            actions=[_open_action('pokemon')],
        )

    # UNIT FOLLOW-UPS AND QUICK TOOLS

    follow = unit_followup_reply(low, ctx)

    if follow:
        return follow

    for tool_function in (
        lambda: convert_units_reply(text, ctx),
        lambda: convert_currency_reply(text),
        lambda: bmi_reply(text),
        lambda: calc_reply(text),
    ):
        reply = tool_function()

        if reply:
            return reply

    # NAVIGATION AND PAGE HELP

    target = find_page(low)

    if target and (
        _NAV.search(low)
        or _HELP.search(low)
    ):
        if (
            target['key'] == page_key
            and _NAV.search(low)
        ):
            return Reply(
                f"You're already on **{target['title']}**. "
                + target['summary'],
                kind='nav',
                chips=_page_chips(page_key),
            )

        return page_info_reply(
            target,
            bool(_HELP.search(low)),
        )

    # SCIENCE AND CHEMICAL ELEMENT LOOKUPS

    reply = element_reply(text)

    if reply:
        return reply

    # CHESS AND POKÉMON LOOKUPS

    reply = (
        chess_reply(text, page_key)
        or pokemon_reply(text, page_key)
    )

    if reply:
        return reply

    # BARE PAGE NAME

    if target and len(low.split()) <= 4:
        return page_info_reply(target, False)

    if (
        page_key == 'chess'
        and re.match(
            r"^(what is|what's|define|explain|tell me about|meaning of)\b",
            low,
        )
    ):
        return Reply(
            "I couldn't find that in the Chess Corner. Try the "
            "search box on the **Glossary** tab, or ask about an "
            "opening, tactic or player.",
            kind='lookup',
            chips=_page_chips('chess'),
        )

    # FUZZY FALLBACK

    guess = fuzzy_page(low)

    if guess:
        reply = page_info_reply(guess, False)

        reply.text = (
            "I'm not sure I understood, but this might help:\n\n"
            + reply.text
        )

        return reply

    return Reply(
        "I'm not sure about that one. 🤔 I can open pages, "
        "convert units and currencies, check BMI, explore "
        "chemical elements, look up chess terms and Pokémon, "
        "and explain how this site works.",
        kind='unknown',
        chips=(
            _page_chips(page_key)[:2]
            + [
                'What can you do?',
                'List all pages',
            ]
        ),
    )


# ---------------------------------------------------------------------------
# UI: FLOATING BUTTON + CHAT DIALOG
# ---------------------------------------------------------------------------

FAB_CSS = """
/* HUB assistant: floating companion and conversation surface */
[data-testid="stDialog"] [data-testid="stDialogHeader"] {
    background: linear-gradient(110deg, #101c33, #142b42) !important;
    border-bottom: 1px solid rgba(103,232,249,.18) !important;
}
[data-testid="stDialog"] [data-testid="stDialogHeader"] p {
    color: #f8fafc !important; font-weight: 800 !important; letter-spacing: -.02em;
}
[data-testid="stDialog"] [data-testid="stDialogContent"] {
    background: radial-gradient(circle at 95% 0%, rgba(34,211,238,.08), transparent 30%), #0b1220 !important;
}
[data-testid="stDialog"] [data-testid="stChatMessage"] {
    border: 1px solid rgba(148,163,184,.13); border-radius: 15px; padding: 12px 14px;
    background: rgba(15,23,42,.62); margin-bottom: 10px;
}
[data-testid="stDialog"] [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
    border-color: rgba(34,211,238,.2); background: linear-gradient(120deg,rgba(8,47,73,.34),rgba(15,23,42,.7));
}
[data-testid="stDialog"] [data-testid="stChatInput"] textarea,
[data-testid="stDialog"] input { border-radius: 12px !important; }
[data-testid="stDialog"] button[kind="primary"] {
    background: linear-gradient(120deg,#0891b2,#2563eb) !important; border: 0 !important;
}
.hub-assistant-intro { display:flex; align-items:center; gap:12px; padding:13px 15px; margin-bottom:13px;
    border:1px solid rgba(34,211,238,.2); border-radius:15px;
    background:linear-gradient(110deg,rgba(8,145,178,.15),rgba(37,99,235,.08)); }
.hub-assistant-orb { width:39px; height:39px; flex:0 0 39px; display:grid; place-items:center;
    border-radius:13px; color:#cffafe; font-size:20px;
    background:radial-gradient(circle at 35% 25%,#67e8f9,#0891b2 58%,#1d4ed8);
    box-shadow:0 0 22px rgba(34,211,238,.22); }
.hub-assistant-name { color:#f8fafc; font-size:.9rem; font-weight:850; letter-spacing:.02em; }
.hub-assistant-caption { color:#94a3b8; font-size:.73rem; margin-top:2px; }

/* Sits above the bottom-right corner, which Streamlit Cloud covers with its own "Manage app" button */

.st-key-assistant_fab {
    position: fixed;
    right: 20px;
    bottom: 92px;
    z-index: 1000;
    width: auto !important;
}

.st-key-assistant_fab button {
    width: auto;
    min-width: 0;
    height: 52px;
    min-height: 52px;
    padding: 0 22px;
    border-radius: 999px;
    background: linear-gradient(
        135deg,
        var(--accent, #3b82f6),
        var(--accent2, #06b6d4)
    ) !important;
    border: 2px solid rgba(255,255,255,.35) !important;
    box-shadow: 0 10px 28px rgba(0,0,0,.55);
    transition: transform .15s ease;
}

.st-key-assistant_fab button:hover {
    transform: scale(1.06);
}

.st-key-assistant_fab button p {
    font-size: 1rem;
    font-weight: 700;
    color: #fff !important;
    white-space: nowrap;
}
"""


_TOKEN_RE = re.compile(
    r'`[^`]*`|\*\*[^*]+\*\*|\S+|\s+'
)


def typewriter(text, total_seconds=1.2):
    tokens = _TOKEN_RE.findall(text)

    words = [
        t for t in tokens
        if not t.isspace()
    ]

    delay = min(
        0.025,
        total_seconds / max(1, len(words)),
    )

    for token in tokens:
        yield token

        if not token.isspace():
            time.sleep(delay)


def _greeting(page_key):
    page = page_by_key(page_key) or PAGES[0]
    story = PAGE_STORIES.get(page_key, ('YOUR WORKSPACE', 'Let’s explore.'))[1]
    openers = {
        'home': 'Ready to explore the Hub?',
        'unit': 'Let’s get your measurements right.',
        'currency': 'Let’s make sense of the exchange.',
        'bmi': 'I can help explain the numbers and the BMI scale.',
        'periodic_table': 'Let’s investigate the elements.',
        'flags': 'Let’s take a trip around the world.',
        'chess': 'Ready to think a few moves ahead?',
        'pokemon': 'Let’s discover something new in the Pokédex.',
        'sudoku': 'Let’s work through the puzzle logically.',
        'profile': 'Welcome to the creator’s space.',
    }
    return Reply(
        f"Hi! I’m **HUB**, your Engineer’s Hub companion. ⚙️\n\n"
        f"You’re exploring **{page['title']}**. {openers.get(page_key, 'How can I help?')}\n\n"
        f"_{story}_\n\n"
        "I can navigate the site, help with supported conversions and calculations, "
        "and look up information from the Hub’s built-in references. What would you like to do?",
        chips=_page_chips(page_key),
    )


def _init_state(page_key):
    if 'assistant_messages' not in st.session_state:
        greeting = _greeting(page_key)

        st.session_state.assistant_messages = [
            {
                'role': 'assistant',
                'content': greeting.text,
                'actions': [],
            }
        ]

        st.session_state.assistant_chips = greeting.chips
        st.session_state.assistant_ctx = {}

    if st.session_state.get('assistant_page') != page_key:
        previous_page = st.session_state.get('assistant_page')
        st.session_state.assistant_page = page_key
        st.session_state.assistant_chips = _page_chips(page_key)
        if previous_page and st.session_state.get('assistant_messages'):
            page = page_by_key(page_key) or PAGES[0]
            st.session_state.assistant_messages.append({
                'role': 'assistant',
                'content': f"You’ve moved to **{page['title']}**. I’ve updated my suggestions to match this page. What shall we explore?",
                'actions': [],
            })


def _set_pending(prompt):
    st.session_state.assistant_pending = prompt


def _go(action):
    for key, value in action.get('state', {}).items():
        try:
            st.session_state[key] = value

        except Exception:
            pass

    st.switch_page(action['page'])


def render_chat(page_key):
    _init_state(page_key)

    messages = st.session_state.assistant_messages
    ctx = st.session_state.assistant_ctx
    page = page_by_key(page_key) or PAGES[0]

    st.markdown(
        '<div class=hub-assistant-intro><div class=hub-assistant-orb>⚙</div>'
        '<div><div class=hub-assistant-name>HUB · YOUR ENGINEERING COMPANION</div>'
        '<div class=hub-assistant-caption>Page-aware help for The Engineer’s Hub</div></div></div>',
        unsafe_allow_html=True,
    )

    head_left, head_right = st.columns(
        [3, 1],
        vertical_alignment='center',
    )

    head_left.caption(
        f"You're on **{page['icon']} {page['title']}**"
    )

    if head_right.button(
        'Clear chat',
        key='assistant_clear',
        width='stretch',
    ):
        greeting = _greeting(page_key)

        st.session_state.assistant_messages = [
            {
                'role': 'assistant',
                'content': greeting.text,
                'actions': [],
            }
        ]

        st.session_state.assistant_chips = greeting.chips
        st.session_state.assistant_ctx = {}

        messages = st.session_state.assistant_messages
        ctx = st.session_state.assistant_ctx

    history_box = st.container(
        height=380,
        border=False,
    )

    chips_box = st.container()

    with st.form(
        'assistant_form',
        clear_on_submit=True,
        border=False,
    ):
        input_col, send_col = st.columns(
            [5, 1],
            vertical_alignment='bottom',
        )

        typed = input_col.text_input(
            'Ask the assistant',
            label_visibility='collapsed',
            placeholder='Ask me to open a page, convert something...',
            max_chars=MAX_INPUT_CHARS,
        )

        sent = send_col.form_submit_button(
            'Send',
            type='primary',
            width='stretch',
        )

    prompt = st.session_state.pop(
        'assistant_pending',
        None,
    )

    if sent and typed.strip():
        prompt = typed.strip()

    animate = False

    if prompt:
        reply = respond(
            prompt[:MAX_INPUT_CHARS],
            ctx,
            page_key,
        )

        messages.append({
            'role': 'user',
            'content': prompt[:MAX_INPUT_CHARS],
            'actions': [],
        })

        messages.append({
            'role': 'assistant',
            'content': reply.text,
            'actions': reply.actions,
        })

        st.session_state.assistant_chips = reply.chips

        del messages[:-MAX_MESSAGES]

        animate = True

    with history_box:

        for index, message in enumerate(messages):
            is_last = index == len(messages) - 1

            with st.chat_message(
                message['role'],
                avatar=(
                    '⚙️'
                    if message['role'] == 'assistant'
                    else None
                ),
            ):
                if (
                    animate
                    and is_last
                    and message['role'] == 'assistant'
                ):
                    st.write_stream(
                        typewriter(message['content'])
                    )

                else:
                    st.markdown(message['content'])

            if (
                is_last
                and message['role'] == 'assistant'
            ):
                for action_index, action in enumerate(
                    message.get('actions', [])[:8]
                ):
                    if st.button(
                        f"➜  {action['label']}",
                        key=(
                            f'assistant_act_'
                            f'{len(messages)}_{action_index}'
                        ),
                    ):
                        _go(action)

    with chips_box:
        chips = (
            st.session_state.assistant_chips or []
        )[:4]

        if chips:
            columns = st.columns(2)

            for index, chip in enumerate(chips):
                columns[index % 2].button(
                    chip,
                    key=(
                        f'assistant_chip_'
                        f'{len(messages)}_{index}'
                    ),
                    on_click=_set_pending,
                    args=(chip,),
                    width='stretch',
                )


@st.dialog('⚙️ HUB Assistant · Your Engineering Companion', width='large')
def assistant_dialog(page_key='home'):
    render_chat(page_key)


def open_assistant(page_key='home'):
    """Open the chat window (call from a button handler)."""
    assistant_dialog(page_key)


def render_assistant_button(current_page):
    """Draw the floating chat button. Call once from app.py on every run."""

    st.html(f'<style>{FAB_CSS}</style>')

    page = (
        page_by_title(getattr(current_page, 'title', ''))
        or PAGES[0]
    )

    with st.container(key='assistant_fab'):
        if st.button(
            '⚙️  Ask HUB',
            key='assistant_open',
            help='Chat with your Engineer’s Hub companion',
        ):
            assistant_dialog(page['key'])
