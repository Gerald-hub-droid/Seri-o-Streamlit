
"""
THE ENGINEER'S HUB
Periodic Table Database
118 elements with accurate table positions.
"""

ELEMENTS_RAW = [
    (1,"H","Hydrogen","1.008"),
    (2,"He","Helium","4.0026"),
    (3,"Li","Lithium","6.94"),
    (4,"Be","Beryllium","9.0122"),
    (5,"B","Boron","10.81"),
    (6,"C","Carbon","12.011"),
    (7,"N","Nitrogen","14.007"),
    (8,"O","Oxygen","15.999"),
    (9,"F","Fluorine","18.998"),
    (10,"Ne","Neon","20.180"),
    (11,"Na","Sodium","22.990"),
    (12,"Mg","Magnesium","24.305"),
    (13,"Al","Aluminium","26.982"),
    (14,"Si","Silicon","28.085"),
    (15,"P","Phosphorus","30.974"),
    (16,"S","Sulfur","32.06"),
    (17,"Cl","Chlorine","35.45"),
    (18,"Ar","Argon","39.948"),
    (19,"K","Potassium","39.098"),
    (20,"Ca","Calcium","40.078"),
    (21,"Sc","Scandium","44.956"),
    (22,"Ti","Titanium","47.867"),
    (23,"V","Vanadium","50.942"),
    (24,"Cr","Chromium","51.996"),
    (25,"Mn","Manganese","54.938"),
    (26,"Fe","Iron","55.845"),
    (27,"Co","Cobalt","58.933"),
    (28,"Ni","Nickel","58.693"),
    (29,"Cu","Copper","63.546"),
    (30,"Zn","Zinc","65.38"),
    (31,"Ga","Gallium","69.723"),
    (32,"Ge","Germanium","72.630"),
    (33,"As","Arsenic","74.922"),
    (34,"Se","Selenium","78.971"),
    (35,"Br","Bromine","79.904"),
    (36,"Kr","Krypton","83.798"),
    (37,"Rb","Rubidium","85.468"),
    (38,"Sr","Strontium","87.62"),
    (39,"Y","Yttrium","88.906"),
    (40,"Zr","Zirconium","91.224"),
    (41,"Nb","Niobium","92.906"),
    (42,"Mo","Molybdenum","95.95"),
    (43,"Tc","Technetium","[98]"),
    (44,"Ru","Ruthenium","101.07"),
    (45,"Rh","Rhodium","102.91"),
    (46,"Pd","Palladium","106.42"),
    (47,"Ag","Silver","107.87"),
    (48,"Cd","Cadmium","112.41"),
    (49,"In","Indium","114.82"),
    (50,"Sn","Tin","118.71"),
    (51,"Sb","Antimony","121.76"),
    (52,"Te","Tellurium","127.60"),
    (53,"I","Iodine","126.90"),
    (54,"Xe","Xenon","131.29"),
    (55,"Cs","Caesium","132.91"),
    (56,"Ba","Barium","137.33"),
    (57,"La","Lanthanum","138.91"),
    (58,"Ce","Cerium","140.12"),
    (59,"Pr","Praseodymium","140.91"),
    (60,"Nd","Neodymium","144.24"),
    (61,"Pm","Promethium","[145]"),
    (62,"Sm","Samarium","150.36"),
    (63,"Eu","Europium","151.96"),
    (64,"Gd","Gadolinium","157.25"),
    (65,"Tb","Terbium","158.93"),
    (66,"Dy","Dysprosium","162.50"),
    (67,"Ho","Holmium","164.93"),
    (68,"Er","Erbium","167.26"),
    (69,"Tm","Thulium","168.93"),
    (70,"Yb","Ytterbium","173.05"),
    (71,"Lu","Lutetium","174.97"),
    (72,"Hf","Hafnium","178.49"),
    (73,"Ta","Tantalum","180.95"),
    (74,"W","Tungsten","183.84"),
    (75,"Re","Rhenium","186.21"),
    (76,"Os","Osmium","190.23"),
    (77,"Ir","Iridium","192.22"),
    (78,"Pt","Platinum","195.08"),
    (79,"Au","Gold","196.97"),
    (80,"Hg","Mercury","200.59"),
    (81,"Tl","Thallium","204.38"),
    (82,"Pb","Lead","207.2"),
    (83,"Bi","Bismuth","208.98"),
    (84,"Po","Polonium","[209]"),
    (85,"At","Astatine","[210]"),
    (86,"Rn","Radon","[222]"),
    (87,"Fr","Francium","[223]"),
    (88,"Ra","Radium","[226]"),
    (89,"Ac","Actinium","[227]"),
    (90,"Th","Thorium","232.04"),
    (91,"Pa","Protactinium","231.04"),
    (92,"U","Uranium","238.03"),
    (93,"Np","Neptunium","[237]"),
    (94,"Pu","Plutonium","[244]"),
    (95,"Am","Americium","[243]"),
    (96,"Cm","Curium","[247]"),
    (97,"Bk","Berkelium","[247]"),
    (98,"Cf","Californium","[251]"),
    (99,"Es","Einsteinium","[252]"),
    (100,"Fm","Fermium","[257]"),
    (101,"Md","Mendelevium","[258]"),
    (102,"No","Nobelium","[259]"),
    (103,"Lr","Lawrencium","[266]"),
    (104,"Rf","Rutherfordium","[267]"),
    (105,"Db","Dubnium","[268]"),
    (106,"Sg","Seaborgium","[269]"),
    (107,"Bh","Bohrium","[270]"),
    (108,"Hs","Hassium","[277]"),
    (109,"Mt","Meitnerium","[278]"),
    (110,"Ds","Darmstadtium","[281]"),
    (111,"Rg","Roentgenium","[282]"),
    (112,"Cn","Copernicium","[285]"),
    (113,"Nh","Nihonium","[286]"),
    (114,"Fl","Flerovium","[289]"),
    (115,"Mc","Moscovium","[290]"),
    (116,"Lv","Livermorium","[293]"),
    (117,"Ts","Tennessine","[294]"),
    (118,"Og","Oganesson","[294]"),
]


# =========================================================
# CLASSIFICATION
# =========================================================

CATEGORY_COLORS = {
    "Alkali metal": "#E7A15B",
    "Alkaline earth metal": "#E7C66A",
    "Transition metal": "#88A9C9",
    "Post-transition metal": "#91B9C9",
    "Metalloid": "#B49ACF",
    "Reactive nonmetal": "#78B99B",
    "Halogen": "#79A9CF",
    "Noble gas": "#A78BCB",
    "Lanthanide": "#C68FB1",
    "Actinide": "#B77E9D",
    "Unknown": "#9299A3",
}

ALKALI = {3, 11, 19, 37, 55, 87}
ALKALINE_EARTH = {4, 12, 20, 38, 56, 88}
METALLOIDS = {5, 14, 32, 33, 51, 52}
POST_TRANSITION = {13, 31, 49, 50, 81, 82, 83, 84}
NONMETALS = {1, 6, 7, 8, 15, 16, 34}
HALOGENS = {9, 17, 35, 53, 85, 117}
NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}


def get_category(n):

    if n in ALKALI:
        return "Alkali metal"
    if n in ALKALINE_EARTH:
        return "Alkaline earth metal"
    if 57 <= n <= 71:
        return "Lanthanide"
    if 89 <= n <= 103:
        return "Actinide"
    if n in METALLOIDS:
        return "Metalloid"
    if n in POST_TRANSITION:
        return "Post-transition metal"
    if n in NONMETALS:
        return "Reactive nonmetal"
    if n in HALOGENS:
        return "Halogen"
    if n in NOBLE_GASES:
        return "Noble gas"
    if 104 <= n <= 108:
        return "Transition metal"
    return "Unknown"


# =========================================================
# PHYSICAL STATES AT 20°C
# =========================================================

GASES = {
    1, 2, 7, 8, 9, 10,
    17, 18, 36, 54, 86
}

LIQUIDS = {35, 80}

UNKNOWN_STATES = {
    85, 87, 89, 93, 94, 95, 96, 97,
    98, 99, 100, 101, 102, 103,
    *range(104, 119)
}


def get_state(n):

    if n in GASES:
        return "Gas"
    if n in LIQUIDS:
        return "Liquid"
    if n in UNKNOWN_STATES:
        return "Unknown"
    return "Solid"


# =========================================================
# TABLE POSITION
# =========================================================

POSITIONS = {}

# Period 1
POSITIONS[1] = (1, 1, 1, 1)
POSITIONS[2] = (1, 18, 1, 18)

# Periods 2 and 3
for period, numbers in [
    (2, range(3, 11)),
    (3, range(11, 19))
]:
    for group, number in zip(
        [1, 2, 13, 14, 15, 16, 17, 18],
        numbers
    ):
        POSITIONS[number] = (period, group, period, group)

# Periods 4 and 5
for period, start in [(4, 19), (5, 37)]:
    for group in range(1, 19):
        number = start + group - 1
        POSITIONS[number] = (period, group, period, group)

# Period 6
POSITIONS[55] = (6, 1, 6, 1)
POSITIONS[56] = (6, 2, 6, 2)
POSITIONS[57] = (6, 3, 6, 3)

for group, number in enumerate(range(72, 87), 4):
    POSITIONS[number] = (6, group, 6, group)

# Period 7
POSITIONS[87] = (7, 1, 7, 1)
POSITIONS[88] = (7, 2, 7, 2)
POSITIONS[89] = (7, 3, 7, 3)

for group, number in enumerate(range(104, 119), 4):
    POSITIONS[number] = (7, group, 7, group)

# Lanthanides
for number in range(58, 72):
    POSITIONS[number] = (
        6, 3, 8, number - 54
    )

# Actinides
for number in range(90, 104):
    POSITIONS[number] = (
        7, 3, 9, number - 86
    )


# =========================================================
# BLOCK
# =========================================================

def get_block(n):

    if n in range(58, 72) or n in range(90, 104):
        return "f"

    if n in {1, 3, 4, 11, 12, 19, 20, 37, 38, 55, 56, 87, 88}:
        return "s"

    if (
        n in range(21, 31)
        or n in range(39, 49)
        or n in range(72, 81)
        or n in range(104, 113)
    ):
        return "d"

    if (
        n in range(5, 11)
        or n in range(13, 19)
        or n in range(31, 37)
        or n in range(49, 55)
        or n in range(81, 87)
        or n in range(113, 119)
    ):
        return "p"

    return "f" if n in {57, 89} else "s"


# =========================================================
# BUILD DATABASE
# =========================================================

ELEMENTS = []

for number, symbol, name, mass in ELEMENTS_RAW:

    period, group, row, column = POSITIONS[number]
    category = get_category(number)

    ELEMENTS.append({
        "number": number,
        "atomic_number": number,
        "symbol": symbol,
        "name": name,
        "mass": mass,
        "atomic_mass": mass,
        "period": period,
        "group": group,
        "row": row,
        "column": column,
        "block": get_block(number),
        "category": category,
        "color": CATEGORY_COLORS[category],
        "state": get_state(number),
    })


# =========================================================
# LOOKUP FUNCTIONS
# =========================================================

def find_element(query):

    if query is None:
        return None

    query = str(query).strip().lower()

    for element in ELEMENTS:
        if (
            query == str(element["number"])
            or query == element["symbol"].lower()
            or query == element["name"].lower()
        ):
            return element

    return None


def search_elements(query):

    if not query:
        return ELEMENTS.copy()

    query = str(query).strip().lower()

    return [
        e for e in ELEMENTS
        if query in e["name"].lower()
        or query in e["symbol"].lower()
        or query == str(e["number"])
    ]


def get_elements_by_category(category):
    return [e for e in ELEMENTS if e["category"] == category]


def get_elements_by_group(group):
    return [e for e in ELEMENTS if e["group"] == group]


def get_elements_by_period(period):
    return [e for e in ELEMENTS if e["period"] == period]


def get_elements_by_block(block):
    return [e for e in ELEMENTS if e["block"] == block.lower()]
