
"""Shared reference data for the 118 chemical elements.

Used by the Periodic Table page and the site assistant.
"""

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
    (45, "Rh", "Rhodium", 102.906),
    (46, "Pd", "Palladium", 106.42),
    (47, "Ag", "Silver", 107.868),
    (48, "Cd", "Cadmium", 112.414),
    (49, "In", "Indium", 114.818),
    (50, "Sn", "Tin", 118.710),
    (51, "Sb", "Antimony", 121.760),
    (52, "Te", "Tellurium", 127.60),
    (53, "I", "Iodine", 126.904),
    (54, "Xe", "Xenon", 131.293),
    (55, "Cs", "Caesium", 132.905),
    (56, "Ba", "Barium", 137.327),
    (57, "La", "Lanthanum", 138.905),
    (58, "Ce", "Cerium", 140.116),
    (59, "Pr", "Praseodymium", 140.908),
    (60, "Nd", "Neodymium", 144.242),
    (61, "Pm", "Promethium", 145),
    (62, "Sm", "Samarium", 150.36),
    (63, "Eu", "Europium", 151.964),
    (64, "Gd", "Gadolinium", 157.25),
    (65, "Tb", "Terbium", 158.925),
    (66, "Dy", "Dysprosium", 162.500),
    (67, "Ho", "Holmium", 164.930),
    (68, "Er", "Erbium", 167.259),
    (69, "Tm", "Thulium", 168.934),
    (70, "Yb", "Ytterbium", 173.045),
    (71, "Lu", "Lutetium", 174.967),
    (72, "Hf", "Hafnium", 178.49),
    (73, "Ta", "Tantalum", 180.948),
    (74, "W", "Tungsten", 183.84),
    (75, "Re", "Rhenium", 186.207),
    (76, "Os", "Osmium", 190.23),
    (77, "Ir", "Iridium", 192.217),
    (78, "Pt", "Platinum", 195.084),
    (79, "Au", "Gold", 196.967),
    (80, "Hg", "Mercury", 200.592),
    (81, "Tl", "Thallium", 204.38),
    (82, "Pb", "Lead", 207.2),
    (83, "Bi", "Bismuth", 208.980),
    (84, "Po", "Polonium", 209),
    (85, "At", "Astatine", 210),
    (86, "Rn", "Radon", 222),
    (87, "Fr", "Francium", 223),
    (88, "Ra", "Radium", 226),
    (89, "Ac", "Actinium", 227),
    (90, "Th", "Thorium", 232.038),
    (91, "Pa", "Protactinium", 231.036),
    (92, "U", "Uranium", 238.029),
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


NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}
HALOGENS = {9, 17, 35, 53, 85, 117}
METALLOIDS = {5, 14, 32, 33, 51, 52}
NONMETALS = {1, 6, 7, 8, 15, 16, 34}
POST_TRANSITION = {13, 31, 49, 50, 81, 82, 83, 84, 113, 114, 115, 116}
LANTHANIDES = set(range(57, 72))
ACTINIDES = set(range(89, 104))


def get_period(number):
    if number <= 2:
        return 1
    if number <= 10:
        return 2
    if number <= 18:
        return 3
    if number <= 36:
        return 4
    if number <= 54:
        return 5
    if number <= 86:
        return 6
    return 7


def get_group(number):
    if number in LANTHANIDES or number in ACTINIDES:
        return None

    groups = {
        1: 1, 2: 2,
        3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 10,
        11: 11, 12: 12, 13: 13, 14: 14, 15: 15, 16: 16,
        17: 17, 18: 18,
    }

    if number <= 2:
        return number

    if 3 <= number <= 10:
        return number - 2

    if 11 <= number <= 18:
        return number - 10

    if 19 <= number <= 36:
        return number - 18

    if 37 <= number <= 54:
        return number - 36

    if 55 <= number <= 56:
        return number - 54

    if 72 <= number <= 86:
        return number - 68

    if 87 <= number <= 88:
        return number - 86

    if 104 <= number <= 118:
        return number - 100

    return None


def get_category(number):
    if number in NOBLE_GASES:
        return "Noble gas"

    if number in HALOGENS:
        return "Halogen"

    if number in METALLOIDS:
        return "Metalloid"

    if number in NONMETALS:
        return "Nonmetal"

    if number in LANTHANIDES:
        return "Lanthanide"

    if number in ACTINIDES:
        return "Actinide"

    if number in POST_TRANSITION:
        return "Post-transition metal"

    if number in {3, 11, 19, 37, 55, 87}:
        return "Alkali metal"

    if number in {4, 12, 20, 38, 56, 88}:
        return "Alkaline earth metal"

    if 21 <= number <= 30 or 39 <= number <= 48 or 72 <= number <= 80:
        return "Transition metal"

    if number in {113, 114, 115, 116}:
        return "Post-transition metal"

    return "Unknown"


def get_state(number):
    if number in {2, 7, 8, 9, 10, 17, 18, 36, 54, 86}:
        return "Gas"

    if number in {35, 80}:
        return "Liquid"

    if number in {117, 118}:
        return "Expected gas"

    if number >= 104:
        return "Unknown"

    return "Solid"


def get_position(number):
    """Return the visual row and column in the periodic table."""

    period = get_period(number)

    if number == 1:
        return 1, 1
    if number == 2:
        return 1, 18

    if period == 2:
        return 2, number - 2
    if period == 3:
        return 3, number - 10

    if period == 4:
        return 4, number - 18
    if period == 5:
        return 5, number - 36

    if period == 6:
        if number == 55:
            return 6, 1
        if number == 56:
            return 6, 2
        if 57 <= number <= 71:
            return 9, number - 54
        return 6, number - 68

    if period == 7:
        if number == 87:
            return 7, 1
        if number == 88:
            return 7, 2
        if 89 <= number <= 103:
            return 10, number - 86
        return 7, number - 100

    return period, 1


ELEMENTS = []

for number, symbol, name, mass in ELEMENTS_RAW:
    row, column = get_position(number)

    ELEMENTS.append({
        "number": number,
        "symbol": symbol,
        "name": name,
        "mass": mass,
        "group": get_group(number),
        "period": get_period(number),
        "category": get_category(number),
        "state": get_state(number),
        "row": row,
        "column": column,
    })


ELEMENT_BY_NUMBER = {
    element["number"]: element for element in ELEMENTS
}

ELEMENT_BY_SYMBOL = {
    element["symbol"].lower(): element for element in ELEMENTS
}

ELEMENT_BY_NAME = {
    element["name"].lower(): element for element in ELEMENTS
}


def find_element(query):
    """Find an element using its name, symbol, or atomic number."""

    if query is None:
        return None

    query = str(query).strip().lower()

    if not query:
        return None

    if query.isdigit():
        return ELEMENT_BY_NUMBER.get(int(query))

    return (
        ELEMENT_BY_NAME.get(query)
        or ELEMENT_BY_SYMBOL.get(query)
    )


def search_elements(query):
    """Search element names and symbols."""

    query = str(query or "").strip().lower()

    if not query:
        return ELEMENTS

    return [
        element for element in ELEMENTS
        if query in element["name"].lower()
        or query in element["symbol"].lower()
        or query == str(element["number"])
    ]
