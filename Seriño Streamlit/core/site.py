
"""Single source of truth for the site's pages.
Used by app.py (navigation) and the assistant.
"""

PAGES = [
    # ========================================================
    # HOME
    # ========================================================

    {
        'key': 'home',
        'path': 'views/home.py',
        'title': 'Home',
        'icon': '🏠',
        'section': 'Overview',
        'default': True,
        'keywords': [
            'home', 'dashboard', 'start page', 'main page',
            'homepage', 'overview'
        ],
        'summary': 'A dashboard with shortcuts to every tool and interest page.',
        'steps': [
            'Tap any card to open that page.',
            'Use the navigation bar to jump between pages at any time.'
        ],
        'prompts': ['What can you do?', 'Take me to the Pokédex'],
    },

    # ========================================================
    # TOOLS
    # ========================================================

    {
        'key': 'unit',
        'path': 'views/unit_converter.py',
        'title': 'Unit Converter',
        'icon': '📏',
        'section': 'Tools',
        'keywords': [
            'unit', 'units', 'unit converter', 'converter', 'measurement',
            'measurements', 'length', 'mass', 'pressure', 'temperature',
            'energy', 'power', 'speed', 'area', 'volume'
        ],
        'summary': 'Convert length, mass, area, volume, speed, time, pressure, energy, power and temperature.',
        'steps': [
            'Pick a measurement category.',
            'Enter a value and choose the From and To units.',
            'The result updates instantly. Use Swap units to reverse the conversion.',
            'The table below shows the same value in every unit of that category.'
        ],
        'prompts': ['Convert 5 km to miles', 'How do I swap units?'],
    },

    {
        'key': 'currency',
        'path': 'views/currency_converter.py',
        'title': 'Currency Converter',
        'icon': '💱',
        'section': 'Tools',
        'keywords': [
            'currency', 'currencies', 'currency converter', 'money',
            'exchange', 'exchange rate', 'forex', 'peso', 'dollar',
            'euro', 'yen'
        ],
        'summary': 'Convert between 15 major currencies using published reference exchange rates.',
        'steps': [
            'Enter an amount.',
            'Choose the From and To currencies. Swap reverses them.',
            'Rates come from Frankfurter and are cached for an hour. They are reference rates, not live trading prices.'
        ],
        'prompts': ['Convert 100 PHP to USD', 'Where do the rates come from?'],
    },

    {
        'key': 'bmi',
        'path': 'views/bmi_calculator.py',
        'title': 'BMI Calculator',
        'icon': '🧮',
        'section': 'Tools',
        'keywords': [
            'bmi', 'bmi calculator', 'body mass index', 'body mass',
            'healthy weight', 'weight and height'
        ],
        'summary': 'Calculate your Body Mass Index with a visual scale and healthy-weight range.',
        'steps': [
            'Choose metric (kg, cm) or imperial (lb, inches).',
            'Enter your weight and height.',
            'See your BMI, its category, your position on the scale, and a healthy weight range.',
            'BMI is a screening measure, not a medical diagnosis.'
        ],
        'prompts': ['BMI for 70 kg and 175 cm', 'What do the BMI categories mean?'],
    },

    # ========================================================
    # REFERENCE & KNOWLEDGE
    # ========================================================

    {
        'key': 'periodic_table',
        'path': 'views/periodic_table.py',
        'title': 'Periodic Table of Elements',
        'icon': '⚛️',
        'section': 'Reference & Knowledge',
        'keywords': [
            'periodic table', 'periodic table of elements', 'elements',
            'chemical elements', 'atomic number', 'atomic mass',
            'element symbol', 'electron configuration', 'metals',
            'nonmetals', 'metalloids', 'chemistry', 'noble gases',
            'alkali metals', 'transition metals'
        ],
        'summary': 'An interactive periodic table containing all 118 chemical elements and their properties.',
        'steps': [
            'Browse all 118 elements in the periodic table.',
            'Search by element name, symbol, or atomic number.',
            'Select an element to explore its properties and classification.'
        ],
        'prompts': [
            'Tell me about Iron.',
            'What are the noble gases?',
            'What is the atomic number of Gold?'
        ],
    },

    {
        'key': 'flags',
        'path': 'views/flags_of_the_world.py',
        'title': 'Flags of the World',
        'icon': '🌍',
        'section': 'Reference & Knowledge',
        'keywords': [
            'flags', 'flags of the world', 'world flags', 'countries',
            'country flags', 'national flags', 'continents', 'geography',
            'world geography', 'interactive map', 'map country', 'ISO code'
        ],
        'summary': 'An interactive world map where you can search and highlight countries, click map shapes for flags and region details, and browse a 195-country directory.',
        'steps': [
            'Search for a country or ISO code to highlight matching places on the map.',
            'Filter the map by region.',
            'Click or keyboard-select a map shape to view its flag, region, and ISO code.',
            'Expand the country directory to browse all 195 listed countries.'
        ],
        'prompts': [
            'Find Japan on the map.',
            'What region is Brazil in?',
            'Show the flag of the Philippines.'
        ],
    },

    # ========================================================
    # INTERESTS
    # ========================================================

    {
        'key': 'chess',
        'path': 'views/chess.py',
        'title': 'Chess Corner',
        'icon': '♟️',
        'section': 'Interests',
        'keywords': [
            'chess', 'chess corner', 'openings', 'tactics',
            'grandmaster', 'glossary', 'strategy'
        ],
        'summary': 'Chess basics, 34 openings, 24 tactics, 15 legends and a searchable glossary.',
        'steps': [
            'Use the tabs: Basics, Openings, Tactics, Legends and Glossary.',
            'Search the glossary by term or definition.',
            'Player photos appear when the images folder is present.'
        ],
        'prompts': ['What is a fork?', 'Tell me about the Sicilian Defense'],
    },

    {
        'key': 'pokemon',
        'path': 'views/pokemon.py',
        'title': 'Pokémon Encyclopedia',
        'icon': '⚡',
        'section': 'Interests',
        'keywords': [
            'pokemon', 'pokedex', 'pokemon encyclopedia', 'encyclopedia'
        ],
        'summary': 'A Pokédex with artwork, stats, type matchups and evolution chains for every species.',
        'steps': [
            'Search by name or Pokédex number, or tap Random.',
            'Use Previous and Next to browse in order.',
            'Toggle Shiny for the shiny artwork and play the Pokémon’s cry.',
            'Check base stats, type matchups and the evolution chain. Tap a family member to jump to it.'
        ],
        'prompts': ['Tell me about Pikachu', 'What does shiny mean?'],
    },

    {
        'key': 'sudoku',
        'path': 'views/sudoku.py',
        'title': 'Sudoku Corner',
        'icon': '🔢',
        'section': 'Interests',
        'keywords': [
            'sudoku', 'sudoku corner', 'number puzzle', 'logic puzzle',
            '9x9 puzzle', 'brain teaser', 'pencil marks', 'sudoku game'
        ],
        'summary': 'An interactive Sudoku puzzle game with multiple difficulties, hints, notes, timers and progress tracking.',
        'steps': [
            'Choose a difficulty level.',
            'Fill the 9×9 grid using numbers 1 through 9.',
            'Use notes to keep track of possible numbers.',
            'Check mistakes, request hints and track your solving time.',
            'Complete puzzles and monitor your statistics.'
        ],
        'prompts': [
            'Start a Sudoku game.',
            'Explain the rules of Sudoku.',
            'Give me a Sudoku hint.'
        ],
    },

    # ========================================================
    # PROFILE
    # ========================================================

    {
        'key': 'profile',
        'path': 'views/profile.py',
        'title': 'Profile',
        'icon': '👤',
        'section': 'About Me',
        'keywords': [
            'profile', 'about me', 'about the developer', 'developer',
            'creator', 'author', 'owner', 'education', 'resume', 'cv',
            'contact', 'who made', 'who built'
        ],
        'summary': 'About the developer: introduction, education, academic information and contact details.',
        'steps': [
            'Use the tabs: About, Education, Academic, Contact and This App.',
            'Tap the copy icon beside an email or phone number to copy it.'
        ],
        'prompts': ['Who made this site?', 'How can I contact the developer?'],
    },

    {
        'key': 'settings',
        'path': 'views/settings.py',
        'title': 'Settings',
        'icon': '⚙️',
        'section': 'Settings',
        'keywords': [
            'settings', 'preferences', 'appearance', 'animations',
            'motion', 'accessibility'
        ],
        'summary': 'Choose whether page headers follow your device motion preference, always animate, or stay still.',
        'steps': [
            'Open Settings from the top navigation.',
            'Choose System to follow your device accessibility preference, Always on to play header animations, or Off to disable them.'
        ],
        'prompts': ['How do I turn off header animations?'],
    },
]


# ============================================================
# PAGE LOOKUP FUNCTIONS
# ============================================================

def page_by_key(key):
    return next((p for p in PAGES if p['key'] == key), None)


def page_by_title(title):
    return next((p for p in PAGES if p['title'] == title), None)
