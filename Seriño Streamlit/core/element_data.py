"""Element reference data for The Engineer's Hub periodic table.

The dataset contains the 118 officially named elements, their atomic masses,
periodic-table positions, categories, groups, periods, and blocks.
"""

ELEMENTS_RAW = [(1, 'H', 'Hydrogen', 1.008), (2, 'He', 'Helium', 4.0026), (3, 'Li', 'Lithium', 6.94), (4, 'Be', 'Beryllium', 9.0122), (5, 'B', 'Boron', 10.81), (6, 'C', 'Carbon', 12.011), (7, 'N', 'Nitrogen', 14.007), (8, 'O', 'Oxygen', 15.999), (9, 'F', 'Fluorine', 18.998), (10, 'Ne', 'Neon', 20.18), (11, 'Na', 'Sodium', 22.99), (12, 'Mg', 'Magnesium', 24.305), (13, 'Al', 'Aluminium', 26.982), (14, 'Si', 'Silicon', 28.085), (15, 'P', 'Phosphorus', 30.974), (16, 'S', 'Sulfur', 32.06), (17, 'Cl', 'Chlorine', 35.45), (18, 'Ar', 'Argon', 39.948), (19, 'K', 'Potassium', 39.098), (20, 'Ca', 'Calcium', 40.078), (21, 'Sc', 'Scandium', 44.956), (22, 'Ti', 'Titanium', 47.867), (23, 'V', 'Vanadium', 50.942), (24, 'Cr', 'Chromium', 51.996), (25, 'Mn', 'Manganese', 54.938), (26, 'Fe', 'Iron', 55.845), (27, 'Co', 'Cobalt', 58.933), (28, 'Ni', 'Nickel', 58.693), (29, 'Cu', 'Copper', 63.546), (30, 'Zn', 'Zinc', 65.38), (31, 'Ga', 'Gallium', 69.723), (32, 'Ge', 'Germanium', 72.63), (33, 'As', 'Arsenic', 74.922), (34, 'Se', 'Selenium', 78.971), (35, 'Br', 'Bromine', 79.904), (36, 'Kr', 'Krypton', 83.798), (37, 'Rb', 'Rubidium', 85.468), (38, 'Sr', 'Strontium', 87.62), (39, 'Y', 'Yttrium', 88.906), (40, 'Zr', 'Zirconium', 91.224), (41, 'Nb', 'Niobium', 92.906), (42, 'Mo', 'Molybdenum', 95.95), (43, 'Tc', 'Technetium', 98), (44, 'Ru', 'Ruthenium', 101.07), (45, 'Rh', 'Rhodium', 102.906), (46, 'Pd', 'Palladium', 106.42), (47, 'Ag', 'Silver', 107.868), (48, 'Cd', 'Cadmium', 112.414), (49, 'In', 'Indium', 114.818), (50, 'Sn', 'Tin', 118.71), (51, 'Sb', 'Antimony', 121.76), (52, 'Te', 'Tellurium', 127.6), (53, 'I', 'Iodine', 126.904), (54, 'Xe', 'Xenon', 131.293), (55, 'Cs', 'Caesium', 132.905), (56, 'Ba', 'Barium', 137.327), (57, 'La', 'Lanthanum', 138.905), (58, 'Ce', 'Cerium', 140.116), (59, 'Pr', 'Praseodymium', 140.908), (60, 'Nd', 'Neodymium', 144.242), (61, 'Pm', 'Promethium', 145), (62, 'Sm', 'Samarium', 150.36), (63, 'Eu', 'Europium', 151.964), (64, 'Gd', 'Gadolinium', 157.25), (65, 'Tb', 'Terbium', 158.925), (66, 'Dy', 'Dysprosium', 162.5), (67, 'Ho', 'Holmium', 164.93), (68, 'Er', 'Erbium', 167.259), (69, 'Tm', 'Thulium', 168.934), (70, 'Yb', 'Ytterbium', 173.045), (71, 'Lu', 'Lutetium', 174.967), (72, 'Hf', 'Hafnium', 178.49), (73, 'Ta', 'Tantalum', 180.948), (74, 'W', 'Tungsten', 183.84), (75, 'Re', 'Rhenium', 186.207), (76, 'Os', 'Osmium', 190.23), (77, 'Ir', 'Iridium', 192.217), (78, 'Pt', 'Platinum', 195.084), (79, 'Au', 'Gold', 196.967), (80, 'Hg', 'Mercury', 200.592), (81, 'Tl', 'Thallium', 204.38), (82, 'Pb', 'Lead', 207.2), (83, 'Bi', 'Bismuth', 208.98), (84, 'Po', 'Polonium', 209), (85, 'At', 'Astatine', 210), (86, 'Rn', 'Radon', 222), (87, 'Fr', 'Francium', 223), (88, 'Ra', 'Radium', 226), (89, 'Ac', 'Actinium', 227), (90, 'Th', 'Thorium', 232.038), (91, 'Pa', 'Protactinium', 231.036), (92, 'U', 'Uranium', 238.029), (93, 'Np', 'Neptunium', 237), (94, 'Pu', 'Plutonium', 244), (95, 'Am', 'Americium', 243), (96, 'Cm', 'Curium', 247), (97, 'Bk', 'Berkelium', 247), (98, 'Cf', 'Californium', 251), (99, 'Es', 'Einsteinium', 252), (100, 'Fm', 'Fermium', 257), (101, 'Md', 'Mendelevium', 258), (102, 'No', 'Nobelium', 259), (103, 'Lr', 'Lawrencium', 266), (104, 'Rf', 'Rutherfordium', 267), (105, 'Db', 'Dubnium', 268), (106, 'Sg', 'Seaborgium', 269), (107, 'Bh', 'Bohrium', 270), (108, 'Hs', 'Hassium', 277), (109, 'Mt', 'Meitnerium', 278), (110, 'Ds', 'Darmstadtium', 281), (111, 'Rg', 'Roentgenium', 282), (112, 'Cn', 'Copernicium', 285), (113, 'Nh', 'Nihonium', 286), (114, 'Fl', 'Flerovium', 289), (115, 'Mc', 'Moscovium', 290), (116, 'Lv', 'Livermorium', 293), (117, 'Ts', 'Tennessine', 294), (118, 'Og', 'Oganesson', 294)]

CATEGORY_COLORS = {
    "Alkali metal": "#e98b62",
    "Alkaline earth metal": "#e8b45f",
    "Transition metal": "#7da9cf",
    "Post-transition metal": "#6eafaa",
    "Metalloid": "#9ab875",
    "Reactive nonmetal": "#5faeb4",
    "Halogen": "#9b8bd0",
    "Noble gas": "#b18bc9",
    "Lanthanide": "#d58eaf",
    "Actinide": "#bf829c",
    "Unknown": "#7d8994",
}

_ALKALI = {3, 11, 19, 37, 55, 87}
_ALKALINE_EARTH = {4, 12, 20, 38, 56, 88}
_METALLOIDS = {5, 14, 32, 33, 51, 52, 84}
_REACTIVE_NONMETALS = {1, 6, 7, 8, 15, 16, 34}
_HALOGENS = {9, 17, 35, 53, 85, 117}
_NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}
_POST_TRANSITION = {13, 31, 49, 50, 81, 82, 83, 113, 114, 115, 116}
_LANTHANIDES = set(range(57, 72))
_ACTINIDES = set(range(89, 104))


def get_category(number):
    if number in _ALKALI: return "Alkali metal"
    if number in _ALKALINE_EARTH: return "Alkaline earth metal"
    if number in _LANTHANIDES: return "Lanthanide"
    if number in _ACTINIDES: return "Actinide"
    if number in _METALLOIDS: return "Metalloid"
    if number in _REACTIVE_NONMETALS: return "Reactive nonmetal"
    if number in _HALOGENS: return "Halogen"
    if number in _NOBLE_GASES: return "Noble gas"
    if number in _POST_TRANSITION: return "Post-transition metal"
    if number >= 109: return "Unknown"
    return "Transition metal"


def get_group(number):
    # Hydrogen is group 1; helium is group 18.
    if number in {1, 3, 11, 19, 37, 55, 87}: return 1
    if number in {4, 12, 20, 38, 56, 88}: return 2
    if number == 2: return 18
    if number in _LANTHANIDES or number in _ACTINIDES: return 3
    if 21 <= number <= 30: return number - 18
    if 39 <= number <= 48: return number - 36
    if 72 <= number <= 80: return number - 68
    if 104 <= number <= 112: return number - 100
    if number in {5,13,31,49,81,113}: return 13
    if number in {6,14,32,50,82,114}: return 14
    if number in {7,15,33,51,83,115}: return 15
    if number in {8,16,34,52,84,116}: return 16
    if number in {9,17,35,53,85,117}: return 17
    if number in {10,18,36,54,86,118}: return 18
    return 3


def get_period(number):
    if number <= 2: return 1
    if number <= 10: return 2
    if number <= 18: return 3
    if number <= 36: return 4
    if number <= 54: return 5
    if number <= 86: return 6
    return 7


def get_block(number, group):
    if number in _LANTHANIDES or number in _ACTINIDES: return "f"
    if group in (1, 2): return "s"
    if group >= 13: return "p"
    return "d"


def get_position(number, group, period):
    if 58 <= number <= 71: return (8, number - 54)
    if 90 <= number <= 103: return (9, number - 86)
    return (period, group)


ELEMENTS = []
for atomic_number, symbol, name, mass in ELEMENTS_RAW:
    group = get_group(atomic_number)
    period = get_period(atomic_number)
    category = get_category(atomic_number)
    row, column = get_position(atomic_number, group, period)
    ELEMENTS.append({
        "number": atomic_number,
        "atomic_number": atomic_number,
        "symbol": symbol,
        "name": name,
        "mass": mass,
        "atomic_mass": mass,
        "category": category,
        "group": group,
        "period": period,
        "block": get_block(atomic_number, group),
        "row": row,
        "column": column,
        "table_row": row,
        "table_col": column,
        "color": CATEGORY_COLORS[category],
        "is_metal": category not in {"Metalloid", "Reactive nonmetal", "Halogen", "Noble gas", "Unknown"},
    })

ELEMENT_BY_NUMBER = {element["number"]: element for element in ELEMENTS}
ELEMENT_BY_SYMBOL = {element["symbol"].casefold(): element for element in ELEMENTS}
ELEMENT_BY_NAME = {element["name"].casefold(): element for element in ELEMENTS}


def find_element(query):
    """Return one element by atomic number, symbol, or full name."""
    if query is None:
        return None
    value = str(query).strip()
    if not value:
        return None
    if value.isdigit():
        return ELEMENT_BY_NUMBER.get(int(value))
    key = value.casefold()
    if key in ELEMENT_BY_SYMBOL:
        return ELEMENT_BY_SYMBOL[key]
    if key in ELEMENT_BY_NAME:
        return ELEMENT_BY_NAME[key]
    matches = [e for e in ELEMENTS if key in e["name"].casefold()]
    return matches[0] if len(matches) == 1 else None


def search_elements(query):
    """Return elements whose name, symbol, or atomic number matches query."""
    key = str(query or "").strip().casefold()
    if not key:
        return ELEMENTS.copy()
    return [e for e in ELEMENTS if key in e["name"].casefold()
            or key in e["symbol"].casefold() or key == str(e["number"])]


# Approximate physical state at standard room temperature (~25 °C).
_GASES = {1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86}
_LIQUIDS = {35, 80}
_UNKNOWN_STATE = set(range(104, 119)) | {85, 117, 118}

for _element in ELEMENTS:
    _n = _element["number"]
    if _n in _UNKNOWN_STATE:
        _element["state"] = "Unknown"
    elif _n in _GASES:
        _element["state"] = "Gas"
    elif _n in _LIQUIDS:
        _element["state"] = "Liquid"
    else:
        _element["state"] = "Solid"

    _element["group_label"] = (
        "f-block" if _element["number"] in _LANTHANIDES | _ACTINIDES
        else str(_element["group"])
    )


def get_element(query):
    """Compatibility alias for find_element."""
    return find_element(query)
