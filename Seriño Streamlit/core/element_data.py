"""Periodic-table reference data for The Engineer's Hub.

Element order, symbols, names and standard atomic weights are educational
reference values. Category and layout metadata are defined locally.
"""

ELEMENTS_RAW = [
    (1, "H", "Hydrogen", 1.008), (2, "He", "Helium", 4.0026),
    (3, "Li", "Lithium", 6.94), (4, "Be", "Beryllium", 9.0122),
    (5, "B", "Boron", 10.81), (6, "C", "Carbon", 12.011),
    (7, "N", "Nitrogen", 14.007), (8, "O", "Oxygen", 15.999),
    (9, "F", "Fluorine", 18.998), (10, "Ne", "Neon", 20.180),
    (11, "Na", "Sodium", 22.990), (12, "Mg", "Magnesium", 24.305),
    (13, "Al", "Aluminium", 26.982), (14, "Si", "Silicon", 28.085),
    (15, "P", "Phosphorus", 30.974), (16, "S", "Sulfur", 32.06),
    (17, "Cl", "Chlorine", 35.45), (18, "Ar", "Argon", 39.948),
    (19, "K", "Potassium", 39.098), (20, "Ca", "Calcium", 40.078),
    (21, "Sc", "Scandium", 44.956), (22, "Ti", "Titanium", 47.867),
    (23, "V", "Vanadium", 50.942), (24, "Cr", "Chromium", 51.996),
    (25, "Mn", "Manganese", 54.938), (26, "Fe", "Iron", 55.845),
    (27, "Co", "Cobalt", 58.933), (28, "Ni", "Nickel", 58.693),
    (29, "Cu", "Copper", 63.546), (30, "Zn", "Zinc", 65.38),
    (31, "Ga", "Gallium", 69.723), (32, "Ge", "Germanium", 72.630),
    (33, "As", "Arsenic", 74.922), (34, "Se", "Selenium", 78.971),
    (35, "Br", "Bromine", 79.904), (36, "Kr", "Krypton", 83.798),
    (37, "Rb", "Rubidium", 85.468), (38, "Sr", "Strontium", 87.62),
    (39, "Y", "Yttrium", 88.906), (40, "Zr", "Zirconium", 91.224),
    (41, "Nb", "Niobium", 92.906), (42, "Mo", "Molybdenum", 95.95),
    (43, "Tc", "Technetium", 98), (44, "Ru", "Ruthenium", 101.07),
    (45, "Rh", "Rhodium", 102.906), (46, "Pd", "Palladium", 106.42),
    (47, "Ag", "Silver", 107.868), (48, "Cd", "Cadmium", 112.414),
    (49, "In", "Indium", 114.818), (50, "Sn", "Tin", 118.710),
    (51, "Sb", "Antimony", 121.760), (52, "Te", "Tellurium", 127.60),
    (53, "I", "Iodine", 126.904), (54, "Xe", "Xenon", 131.293),
    (55, "Cs", "Caesium", 132.905), (56, "Ba", "Barium", 137.327),
    (57, "La", "Lanthanum", 138.905), (58, "Ce", "Cerium", 140.116),
    (59, "Pr", "Praseodymium", 140.908), (60, "Nd", "Neodymium", 144.242),
    (61, "Pm", "Promethium", 145), (62, "Sm", "Samarium", 150.36),
    (63, "Eu", "Europium", 151.964), (64, "Gd", "Gadolinium", 157.25),
    (65, "Tb", "Terbium", 158.925), (66, "Dy", "Dysprosium", 162.500),
    (67, "Ho", "Holmium", 164.930), (68, "Er", "Erbium", 167.259),
    (69, "Tm", "Thulium", 168.934), (70, "Yb", "Ytterbium", 173.045),
    (71, "Lu", "Lutetium", 174.967), (72, "Hf", "Hafnium", 178.49),
    (73, "Ta", "Tantalum", 180.948), (74, "W", "Tungsten", 183.84),
    (75, "Re", "Rhenium", 186.207), (76, "Os", "Osmium", 190.23),
    (77, "Ir", "Iridium", 192.217), (78, "Pt", "Platinum", 195.084),
    (79, "Au", "Gold", 196.967), (80, "Hg", "Mercury", 200.592),
    (81, "Tl", "Thallium", 204.38), (82, "Pb", "Lead", 207.2),
    (83, "Bi", "Bismuth", 208.980), (84, "Po", "Polonium", 209),
    (85, "At", "Astatine", 210), (86, "Rn", "Radon", 222),
    (87, "Fr", "Francium", 223), (88, "Ra", "Radium", 226),
    (89, "Ac", "Actinium", 227), (90, "Th", "Thorium", 232.038),
    (91, "Pa", "Protactinium", 231.036), (92, "U", "Uranium", 238.029),
    (93, "Np", "Neptunium", 237), (94, "Pu", "Plutonium", 244),
    (95, "Am", "Americium", 243), (96, "Cm", "Curium", 247),
    (97, "Bk", "Berkelium", 247), (98, "Cf", "Californium", 251),
    (99, "Es", "Einsteinium", 252), (100, "Fm", "Fermium", 257),
    (101, "Md", "Mendelevium", 258), (102, "No", "Nobelium", 259),
    (103, "Lr", "Lawrencium", 266), (104, "Rf", "Rutherfordium", 267),
    (105, "Db", "Dubnium", 268), (106, "Sg", "Seaborgium", 269),
    (107, "Bh", "Bohrium", 270), (108, "Hs", "Hassium", 277),
    (109, "Mt", "Meitnerium", 278), (110, "Ds", "Darmstadtium", 281),
    (111, "Rg", "Roentgenium", 282), (112, "Cn", "Copernicium", 285),
    (113, "Nh", "Nihonium", 286), (114, "Fl", "Flerovium", 289),
    (115, "Mc", "Moscovium", 290), (116, "Lv", "Livermorium", 293),
    (117, "Ts", "Tennessine", 294), (118, "Og", "Oganesson", 294),
]

CATEGORY_COLORS = {
    "Alkali metal": "#e8a15b",
    "Alkaline earth metal": "#e8c36a",
    "Transition metal": "#80a9c8",
    "Post-transition metal": "#8db8a2",
    "Metalloid": "#9bb879",
    "Reactive nonmetal": "#79b9bd",
    "Halogen": "#9a91c9",
    "Noble gas": "#b18cc4",
    "Lanthanide": "#d49ab4",
    "Actinide": "#c987a2",
    "Unknown": "#89939d",
}

ALKALI = {3, 11, 19, 37, 55, 87}
ALKALINE_EARTH = {4, 12, 20, 38, 56, 88}
METALLOIDS = {5, 14, 32, 33, 51, 52, 84}
REACTIVE_NONMETALS = {1, 6, 7, 8, 15, 16, 34}
HALOGENS = {9, 17, 35, 53, 85, 117}
NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}
POST_TRANSITION = {13, 31, 49, 50, 81, 82, 83, 113, 114, 115, 116}
LANTHANIDES = set(range(57, 72))
ACTINIDES = set(range(89, 104))
UNKNOWN = set(range(109, 119))

GROUP_BY_NUMBER = {}
for n in range(1, 119):
    if n in {1, 3, 11, 19, 37, 55, 87}:
        GROUP_BY_NUMBER[n] = 1
    elif n in {2, 4, 12, 20, 38, 56, 88}:
        GROUP_BY_NUMBER[n] = 2
    elif n in LANTHANIDES or n in ACTINIDES:
        GROUP_BY_NUMBER[n] = 3
    elif 21 <= n <= 30:
        GROUP_BY_NUMBER[n] = n - 18
    elif 39 <= n <= 48:
        GROUP_BY_NUMBER[n] = n - 36
    elif 72 <= n <= 80:
        GROUP_BY_NUMBER[n] = n - 68
    elif 104 <= n <= 112:
        GROUP_BY_NUMBER[n] = n - 100
    elif n in {5, 13, 31, 49, 81, 113}:
        GROUP_BY_NUMBER[n] = 13
    elif n in {6, 14, 32, 50, 82, 114}:
        GROUP_BY_NUMBER[n] = 14
    elif n in {7, 15, 33, 51, 83, 115}:
        GROUP_BY_NUMBER[n] = 15
    elif n in {8, 16, 34, 52, 84, 116}:
        GROUP_BY_NUMBER[n] = 16
    elif n in {9, 17, 35, 53, 85, 117}:
        GROUP_BY_NUMBER[n] = 17
    elif n in {10, 18, 36, 54, 86, 118}:
        GROUP_BY_NUMBER[n] = 18

PERIOD_BY_NUMBER = {}
for n in range(1, 119):
    if n <= 2:
        PERIOD_BY_NUMBER[n] = 1
    elif n <= 10:
        PERIOD_BY_NUMBER[n] = 2
    elif n <= 18:
        PERIOD_BY_NUMBER[n] = 3
    elif n <= 36:
        PERIOD_BY_NUMBER[n] = 4
    elif n <= 54:
        PERIOD_BY_NUMBER[n] = 5
    elif n <= 86:
        PERIOD_BY_NUMBER[n] = 6
    else:
        PERIOD_BY_NUMBER[n] = 7

def get_category(number):
    if number in ALKALI:
        return "Alkali metal"
    if number in ALKALINE_EARTH:
        return "Alkaline earth metal"
    if number in LANTHANIDES:
        return "Lanthanide"
    if number in ACTINIDES:
        return "Actinide"
    if number in METALLOIDS:
        return "Metalloid"
    if number in REACTIVE_NONMETALS:
        return "Reactive nonmetal"
    if number in HALOGENS:
        return "Halogen"
    if number in NOBLE_GASES:
        return "Noble gas"
    if number in POST_TRANSITION:
        return "Post-transition metal"
    if number in UNKNOWN:
        return "Unknown"
    return "Transition metal"

def get_block(number, group):
    if 58 <= number <= 71 or 90 <= number <= 103:
        return "f"
    if group in (1, 2):
        return "s"
    if group >= 13:
        return "p"
    return "d"

def get_table_position(number, group, period):
    # RSC-style table: La and Ac remain in group 3; the remaining
    # f-block elements are displayed in two detached 14-element rows.
    if 58 <= number <= 71:
        return 8, number - 54
    if 90 <= number <= 103:
        return 9, number - 86
    return period, group

ELEMENTS = []
for number, symbol, name, mass in ELEMENTS_RAW:
    category = get_category(number)
    group = GROUP_BY_NUMBER.get(number, 3)
    period = PERIOD_BY_NUMBER[number]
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
        "is_metal": category not in {
            "Metalloid", "Reactive nonmetal", "Halogen", "Noble gas"
        },
    })

ELEMENT_BY_NUMBER = {element["number"]: element for element in ELEMENTS}

def find_element(query):
    """Find one element by atomic number, symbol, or full name."""
    if query is None:
        return None
    value = str(query).strip()
    if not value:
        return None
    if value.isdigit():
        return ELEMENT_BY_NUMBER.get(int(value))
    lowered = value.casefold()
    for element in ELEMENTS:
        if element["symbol"].casefold() == lowered:
            return element
    for element in ELEMENTS:
        if element["name"].casefold() == lowered:
            return element
    return None

def search_elements(query=""):
    """Return elements matching a name, symbol, or atomic number fragment."""
    value = str(query or "").strip().casefold()
    if not value:
        return ELEMENTS.copy()
    return [
        element for element in ELEMENTS
        if value in element["name"].casefold()
        or value in element["symbol"].casefold()
        or value in str(element["number"])
    ]

def get_elements_by_category(category):
    return [e for e in ELEMENTS if e["category"] == category]

def get_elements_by_period(period):
    return [e for e in ELEMENTS if e["period"] == period]

def get_elements_by_group(group):
    return [e for e in ELEMENTS if e["group"] == group]
