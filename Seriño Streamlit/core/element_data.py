
"""Periodic table reference data for The Engineer's Hub.

Contains all 118 recognized chemical elements, their atomic masses,
classifications, groups, periods, and block positions.
"""

# ---------------------------------------------------------
# ELEMENT DATA
# Format: atomic number, symbol, name, atomic mass
# ---------------------------------------------------------

ELEMENTS_RAW = [
    (1, "H", "Hydrogen", 1.008),
    (2, "He", "Helium", 4.0026),
    (3, "Li", "Lithium", 6.94),
    (4, "Be", "Beryllium", 9.0122),
    (5, "B", "Boron", 10.81),
    (6, "C", "Carbon", 12.011),
    (7, "N", "Nitrogen", 14.007),
    (8, "O", "Oxygen", 15.999),
    (9, "F", "Fluorine", 18.998),
    (10, "Ne", "Neon", 20.180),
    (11, "Na", "Sodium", 22.990),
    (12, "Mg", "Magnesium", 24.305),
    (13, "Al", "Aluminium", 26.982),
    (14, "Si", "Silicon", 28.085),
    (15, "P", "Phosphorus", 30.974),
    (16, "S", "Sulfur", 32.06),
    (17, "Cl", "Chlorine", 35.45),
    (18, "Ar", "Argon", 39.948),
    (19, "K", "Potassium", 39.098),
    (20, "Ca", "Calcium", 40.078),
    (21, "Sc", "Scandium", 44.956),
    (22, "Ti", "Titanium", 47.867),
    (23, "V", "Vanadium", 50.942),
    (24, "Cr", "Chromium", 51.996),
    (25, "Mn", "Manganese", 54.938),
    (26, "Fe", "Iron", 55.845),
    (27, "Co", "Cobalt", 58.933),
    (28, "Ni", "Nickel", 58.693),
    (29, "Cu", "Copper", 63.546),
    (30, "Zn", "Zinc", 65.38),
    (31, "Ga", "Gallium", 69.723),
    (32, "Ge", "Germanium", 72.630),
    (33, "As", "Arsenic", 74.922),
    (34, "Se", "Selenium", 78.971),
    (35, "Br", "Bromine", 79.904),
    (36, "Kr", "Krypton", 83.798),
    (37, "Rb", "Rubidium", 85.468),
    (38, "Sr", "Strontium", 87.62),
    (39, "Y", "Yttrium", 88.906),
    (40, "Zr", "Zirconium", 91.224),
    (41, "Nb", "Niobium", 92.906),
    (42, "Mo", "Molybdenum", 95.95),
    (43, "Tc", "Technetium", 98),
    (44, "Ru", "Ruthenium", 101.07),
    (45, "Rh", "Rhodium", 102.91),
    (46, "Pd", "Palladium", 106.42),
    (47, "Ag", "Silver", 107.87),
    (48, "Cd", "Cadmium", 112.41),
    (49, "In", "Indium", 114.82),
    (50, "Sn", "Tin", 118.71),
    (51, "Sb", "Antimony", 121.76),
    (52, "Te", "Tellurium", 127.60),
    (53, "I", "Iodine", 126.90),
    (54, "Xe", "Xenon", 131.29),
    (55, "Cs", "Caesium", 132.91),
    (56, "Ba", "Barium", 137.33),
    (57, "La", "Lanthanum", 138.91),
    (58, "Ce", "Cerium", 140.12),
    (59, "Pr", "Praseodymium", 140.91),
    (60, "Nd", "Neodymium", 144.24),
    (61, "Pm", "Promethium", 145),
    (62, "Sm", "Samarium", 150.36),
    (63, "Eu", "Europium", 151.96),
    (64, "Gd", "Gadolinium", 157.25),
    (65, "Tb", "Terbium", 158.93),
    (66, "Dy", "Dysprosium", 162.50),
    (67, "Ho", "Holmium", 164.93),
    (68, "Er", "Erbium", 167.26),
    (69, "Tm", "Thulium", 168.93),
    (70, "Yb", "Ytterbium", 173.05),
    (71, "Lu", "Lutetium", 174.97),
    (72, "Hf", "Hafnium", 178.49),
    (73, "Ta", "Tantalum", 180.95),
    (74, "W", "Tungsten", 183.84),
    (75, "Re", "Rhenium", 186.21),
    (76, "Os", "Osmium", 190.23),
    (77, "Ir", "Iridium", 192.22),
    (78, "Pt", "Platinum", 195.08),
    (79, "Au", "Gold", 196.97),
    (80, "Hg", "Mercury", 200.59),
    (81, "Tl", "Thallium", 204.38),
    (82, "Pb", "Lead", 207.2),
    (83, "Bi", "Bismuth", 208.98),
    (84, "Po", "Polonium", 209),
    (85, "At", "Astatine", 210),
    (86, "Rn", "Radon", 222),
    (87, "Fr", "Francium", 223),
    (88, "Ra", "Radium", 226),
    (89, "Ac", "Actinium", 227),
    (90, "Th", "Thorium", 232.04),
    (91, "Pa", "Protactinium", 231.04),
    (92, "U", "Uranium", 238.03),
    (93, "Np", "Neptunium", 237),
    (94, "Pu", "Plutonium", 244),
    (95, "Am", "Americium", 243),
    (96, "Cm", "Curium", 247),
    (97, "Bk", "Berkelium", 247),
    (98, "Cf", "Californium", 251),
    (99, "Es", "Einsteinium", 252),
    (100, "Fm", "Fermium", 257),
    (101, "Md", "Mendelevium", 258),
    (102, "No", "Nobelium", 259),
    (103, "Lr", "Lawrencium", 266),
    (104, "Rf", "Rutherfordium", 267),
    (105, "Db", "Dubnium", 268),
    (106, "Sg", "Seaborgium", 269),
    (107, "Bh", "Bohrium", 270),
    (108, "Hs", "Hassium", 277),
    (109, "Mt", "Meitnerium", 278),
    (110, "Ds", "Darmstadtium", 281),
    (111, "Rg", "Roentgenium", 282),
    (112, "Cn", "Copernicium", 285),
    (113, "Nh", "Nihonium", 286),
    (114, "Fl", "Flerovium", 289),
    (115, "Mc", "Moscovium", 290),
    (116, "Lv", "Livermorium", 293),
    (117, "Ts", "Tennessine", 294),
    (118, "Og", "Oganesson", 294),
]


# ---------------------------------------------------------
# CLASSIFICATION
# ---------------------------------------------------------

CATEGORY_COLORS = {
    "Alkali metal": "#e76f51",
    "Alkaline earth metal": "#e9a23b",
    "Transition metal": "#d6b84c",
    "Post-transition metal": "#6da9d8",
    "Metalloid": "#5bb89a",
    "Reactive nonmetal": "#58a6a6",
    "Halogen": "#8c83d8",
    "Noble gas": "#bd83d8",
    "Lanthanide": "#d982a6",
    "Actinide": "#bd7795",
    "Unknown": "#64748b",
}

ALKALI_METALS = {3, 11, 19, 37, 55, 87}
ALKALINE_EARTH_METALS = {4, 12, 20, 38, 56, 88}

METALLOIDS = {5, 14, 32, 33, 51, 52, 84}

REACTIVE_NONMETALS = {1, 6, 7, 8, 15, 16, 34}

HALOGENS = {9, 17, 35, 53, 85, 117}
NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}

POST_TRANSITION_METALS = {
    13, 31, 49, 50, 81, 82, 83, 113, 114, 115, 116
}

LANTHANIDES = set(range(57, 72))
ACTINIDES = set(range(89, 104))

UNKNOWN_ELEMENTS = {109, 110, 111, 112, 113, 114, 115, 116, 117, 118}


def get_category(number):
    """Return the classification of an element."""

    if number in ALKALI_METALS:
        return "Alkali metal"

    if number in ALKALINE_EARTH_METALS:
        return "Alkaline earth metal"

    if number in LANTHANIDES:
        return "Lanthanide"

    if number in ACTINIDES:
        return "Actinide"

    if number in NOBLE_GASES:
        return "Noble gas"

    if number in HALOGENS:
        return "Halogen"

    if number in METALLOIDS:
        return "Metalloid"

    if number in REACTIVE_NONMETALS:
        return "Reactive nonmetal"

    if number in POST_TRANSITION_METALS:
        return "Post-transition metal"

    if number in UNKNOWN_ELEMENTS:
        return "Unknown"

    if 21 <= number <= 30 or 39 <= number <= 48 or 72 <= number <= 80 or 104 <= number <= 112:
        return "Transition metal"

    return "Unknown"


# ---------------------------------------------------------
# GROUP AND PERIOD POSITIONS
# ---------------------------------------------------------

GROUP_BY_NUMBER = {}

# Period 1
GROUP_BY_NUMBER.update({1: 1, 2: 18})

# Period 2
for number, group in zip(range(3, 11), [1, 2, 13, 14, 15, 16, 17, 18]):
    GROUP_BY_NUMBER[number] = group

# Period 3
for number, group in zip(range(11, 19), [1, 2, 13, 14, 15, 16, 17, 18]):
    GROUP_BY_NUMBER[number] = group

# Periods 4 and 5
for number in range(19, 37):
    GROUP_BY_NUMBER[number] = number - 18

for number in range(37, 55):
    GROUP_BY_NUMBER[number] = number - 36

# Period 6
GROUP_BY_NUMBER[55] = 1
GROUP_BY_NUMBER[56] = 2
GROUP_BY_NUMBER[57] = 3

for number in range(72, 87):
    GROUP_BY_NUMBER[number] = number - 68

# Period 7
GROUP_BY_NUMBER[87] = 1
GROUP_BY_NUMBER[88] = 2
GROUP_BY_NUMBER[89] = 3

for number in range(104, 119):
    GROUP_BY_NUMBER[number] = number - 100


PERIOD_BY_NUMBER = {}

for number in range(1, 3):
    PERIOD_BY_NUMBER[number] = 1

for number in range(3, 11):
    PERIOD_BY_NUMBER[number] = 2

for number in range(11, 19):
    PERIOD_BY_NUMBER[number] = 3

for number in range(19, 37):
    PERIOD_BY_NUMBER[number] = 4

for number in range(37, 55):
    PERIOD_BY_NUMBER[number] = 5

for number in range(55, 87):
    PERIOD_BY_NUMBER[number] = 6

for number in range(87, 119):
    PERIOD_BY_NUMBER[number] = 7


# ---------------------------------------------------------
# BLOCK ASSIGNMENT
# ---------------------------------------------------------

def get_block(number, group):
    if number in LANTHANIDES or number in ACTINIDES:
        return "f"

    if group in (1, 2):
        return "s"

    if 3 <= group <= 12:
        return "d"

    return "p"


# ---------------------------------------------------------
# TABLE DISPLAY POSITIONS
# ---------------------------------------------------------

def get_table_position(number, group, period):
    """Return the row and column used to draw the periodic table."""

    if number in LANTHANIDES:
        return 8, number - 54

    if number in ACTINIDES:
        return 9, number - 86

    return period, group


# ---------------------------------------------------------
# BUILD ELEMENT RECORDS
# ---------------------------------------------------------

ELEMENTS = []

for number, symbol, name, mass in ELEMENTS_RAW:
    group = GROUP_BY_NUMBER.get(number, 3)
    period = PERIOD_BY_NUMBER[number]
    category = get_category(number)
    block = get_block(number, group)
    table_row, table_col = get_table_position(number, group, period)

    ELEMENTS.append({
        "number": number,
        "atomic_number": number,
        "symbol": symbol,
        "name": name,
        "mass": mass,
        "atomic_mass": mass,
        "category": category,
        "group": group,
        "period": period,
        "block": block,
        "table_row": table_row,
        "table_col": table_col,
        "color": CATEGORY_COLORS[category],
    })


# ---------------------------------------------------------
# LOOKUP FUNCTIONS
# ---------------------------------------------------------

def find_element(query):
    """Find an element by atomic number, symbol, or name."""

    if query is None:
        return None

    query = str(query).strip().lower()

    if not query:
        return None

    for element in ELEMENTS:
        if (
            query == str(element["number"])
            or query == element["symbol"].lower()
            or query == element["name"].lower()
        ):
            return element

    return None


def search_elements(query):
    """Search elements using partial names or symbols."""

    query = str(query or "").strip().lower()

    if not query:
        return ELEMENTS.copy()

    return [
        element for element in ELEMENTS
        if (
            query in element["name"].lower()
            or query in element["symbol"].lower()
            or query == str(element["number"])
        )
    ]


def get_elements_by_category(category):
    return [
        element for element in ELEMENTS
        if element["category"] == category
    ]


def get_elements_by_period(period):
    return [
        element for element in ELEMENTS
        if element["period"] == period
    ]


def get_elements_by_group(group):
    return [
        element for element in ELEMENTS
        if element["group"] == group
    ]
