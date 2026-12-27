
"""Periodic Table element data for The Engineer's Hub.

Classification labels may overlap. Some classifications vary by scientific
convention. Missing scientific values are represented by None.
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


# ---------------------------------------------------------
# CLASSIFICATION COLORS
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# ELEMENT SETS
# ---------------------------------------------------------

ALKALI = {3, 11, 19, 37, 55, 87}
ALKALINE_EARTH = {4, 12, 20, 38, 56, 88}

METALLOIDS = {5, 14, 32, 33, 51, 52}
REACTIVE_NONMETALS = {1, 6, 7, 8, 15, 16, 34}

HALOGENS = {9, 17, 35, 53, 85, 117}
NOBLE_GASES = {2, 10, 18, 36, 54, 86, 118}

POST_TRANSITION = {
    13, 31, 49, 50, 81, 82, 83,
    113, 114, 115, 116
}

LANTHANIDES = set(range(57, 72))
ACTINIDES = set(range(89, 104))
TRANSURANIUM = set(range(93, 119))

# Elements shown with a bracketed representative isotope mass rather than a
# standard atomic weight in conventional periodic tables.
REPRESENTATIVE_MASS_ELEMENTS = {
    43, 61, 84, 85, 86, 87, 88, 89, *range(93, 119)
}

DIATOMIC_ELEMENTS = {1, 7, 8, 9, 17, 35, 53}
POLYATOMIC_NONMETALS = {6, 15, 16, 34}

# Elements without stable isotopes.
NO_STABLE_ISOTOPES = {43, 61, 83, *range(84, 119)}

# Predominantly synthetic elements.
SYNTHETIC_ELEMENTS = {43, 61, *range(93, 119)}


# ---------------------------------------------------------
# PERIODIC GROUP FAMILIES
# ---------------------------------------------------------

GROUP_FAMILIES = {
    1: "Alkali metals",
    2: "Alkaline earth metals",
    3: "Scandium family",
    4: "Titanium family",
    5: "Vanadium family",
    6: "Chromium family",
    7: "Manganese family",
    8: "Iron family",
    9: "Cobalt family",
    10: "Nickel family",
    11: "Coinage metals",
    12: "Zinc group",
    13: "Boron group (triels)",
    14: "Carbon group (tetrels)",
    15: "Nitrogen group (pnictogens)",
    16: "Oxygen group (chalcogens)",
    17: "Halogens",
    18: "Noble gases",
}


# ---------------------------------------------------------
# SCIENTIFIC DATA
#
# This is a curated subset. Values not included here are
# deliberately displayed as "Not available" in the page.
# ---------------------------------------------------------

SCIENTIFIC_DATA = {
    1: {
        "electron_configuration": "1s¹",
        "density": 0.08988,
        "density_unit": "g/L",
        "ionisation_energy": 1312.0,
        "isotopes": "¹H, ²H (stable); ³H (radioactive)",
        "melting_k": 13.99,
        "boiling_k": 20.27,
        "uses": "Ammonia production, fuel cells, petroleum refining and hydrogenation.",
    },
    2: {
        "electron_configuration": "1s²",
        "density": 0.1785,
        "density_unit": "g/L",
        "ionisation_energy": 2372.3,
        "isotopes": "³He, ⁴He (stable)",
        "melting_k": None,
        "boiling_k": 4.22,
        "uses": "Cryogenics, leak detection, shielding atmospheres and balloons.",
    },
    6: {
        "electron_configuration": "1s² 2s² 2p²",
        "density": 2.267,
        "density_unit": "g/cm³",
        "ionisation_energy": 1086.5,
        "isotopes": "¹²C, ¹³C (stable); ¹⁴C (radioactive)",
        "melting_k": None,
        "boiling_k": None,
        "uses": "Organic chemistry, steelmaking, electrodes, filters and advanced materials.",
    },
    7: {
        "electron_configuration": "1s² 2s² 2p³",
        "density": 1.2506,
        "density_unit": "g/L",
        "ionisation_energy": 1402.3,
        "isotopes": "¹⁴N, ¹⁵N (stable)",
        "melting_k": 63.15,
        "boiling_k": 77.36,
        "uses": "Ammonia and fertilizer production; inert atmospheres.",
    },
    8: {
        "electron_configuration": "1s² 2s² 2p⁴",
        "density": 1.429,
        "density_unit": "g/L",
        "ionisation_energy": 1313.9,
        "isotopes": "¹⁶O, ¹⁷O, ¹⁸O (stable)",
        "melting_k": 54.36,
        "boiling_k": 90.19,
        "uses": "Medical oxygen, steelmaking, water treatment and chemical processes.",
    },
    11: {
        "electron_configuration": "[Ne] 3s¹",
        "density": 0.968,
        "density_unit": "g/cm³",
        "ionisation_energy": 495.8,
        "isotopes": "²³Na (stable)",
        "melting_k": 370.87,
        "boiling_k": 1156,
        "uses": "Chemical manufacture, heat-transfer systems and sodium-vapour lamps.",
    },
    13: {
        "electron_configuration": "[Ne] 3s² 3p¹",
        "density": 2.70,
        "density_unit": "g/cm³",
        "ionisation_energy": 577.5,
        "isotopes": "²⁷Al (stable)",
        "melting_k": 933.47,
        "boiling_k": 2792,
        "uses": "Transport, packaging, construction, electrical conductors and alloys.",
    },
    14: {
        "electron_configuration": "[Ne] 3s² 3p²",
        "density": 2.329,
        "density_unit": "g/cm³",
        "ionisation_energy": 786.5,
        "isotopes": "²⁸Si, ²⁹Si, ³⁰Si (stable)",
        "melting_k": 1687,
        "boiling_k": 3538,
        "uses": "Semiconductors, glass, concrete, ceramics and solar cells.",
    },
    17: {
        "electron_configuration": "[Ne] 3s² 3p⁵",
        "density": 3.2,
        "density_unit": "g/L",
        "ionisation_energy": 1251.2,
        "isotopes": "³⁵Cl, ³⁷Cl (stable)",
        "melting_k": 171.6,
        "boiling_k": 239.1,
        "uses": "Water disinfection, PVC manufacture and chemical synthesis.",
    },
    26: {
        "electron_configuration": "[Ar] 3d⁶ 4s²",
        "density": 7.874,
        "density_unit": "g/cm³",
        "ionisation_energy": 762.5,
        "isotopes": "⁵⁴Fe, ⁵⁶Fe, ⁵⁷Fe, ⁵⁸Fe (stable)",
        "melting_k": 1811,
        "boiling_k": 3134,
        "uses": "Steel, construction, machinery, tools and biological systems.",
    },
    29: {
        "electron_configuration": "[Ar] 3d¹⁰ 4s¹",
        "density": 8.96,
        "density_unit": "g/cm³",
        "ionisation_energy": 745.5,
        "isotopes": "⁶³Cu, ⁶⁵Cu (stable)",
        "melting_k": 1357.77,
        "boiling_k": 2835,
        "uses": "Electrical wiring, plumbing, electronics, alloys and heat exchangers.",
    },
    47: {
        "electron_configuration": "[Kr] 4d¹⁰ 5s¹",
        "density": 10.49,
        "density_unit": "g/cm³",
        "ionisation_energy": 731.0,
        "isotopes": "¹⁰⁷Ag, ¹⁰⁹Ag (stable)",
        "melting_k": 1234.93,
        "boiling_k": 2435,
        "uses": "Electronics, mirrors, jewelry, antimicrobial coatings and photography.",
    },
    79: {
        "electron_configuration": "[Xe] 4f¹⁴ 5d¹⁰ 6s¹",
        "density": 19.32,
        "density_unit": "g/cm³",
        "ionisation_energy": 890.1,
        "isotopes": "¹⁹⁷Au (stable)",
        "melting_k": 1337.33,
        "boiling_k": 3129,
        "uses": "Electronics, dentistry, jewelry, investment and corrosion-resistant contacts.",
    },
    80: {
        "electron_configuration": "[Xe] 4f¹⁴ 5d¹⁰ 6s²",
        "density": 13.534,
        "density_unit": "g/cm³",
        "ionisation_energy": 1007.1,
        "isotopes": "Multiple isotopes; ²⁰²Hg is stable",
        "melting_k": 234.32,
        "boiling_k": 629.88,
        "uses": "Specialty instruments, lamps and research. Use is restricted due to toxicity.",
    },
    92: {
        "electron_configuration": "[Rn] 5f³ 6d¹ 7s²",
        "density": 19.05,
        "density_unit": "g/cm³",
        "ionisation_energy": 597.6,
        "isotopes": "²³⁸U, ²³⁵U, ²³⁴U (radioactive)",
        "melting_k": 1405.3,
        "boiling_k": 4404,
        "uses": "Nuclear fuel, scientific research and radiometric dating.",
    },
}


# ---------------------------------------------------------
# CLASSIFICATION FUNCTIONS
# ---------------------------------------------------------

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
    if number >= 104:
        return "Unknown"
    return "Transition metal"


def get_group(number):
    if number == 2:
        return 18
    if number in {57, 89}:
        return 3
    if number in ALKALI:
        return 1
    if number in ALKALINE_EARTH:
        return 2
    if number in LANTHANIDES or number in ACTINIDES:
        return 3

    if 21 <= number <= 30:
        return number - 18
    if 39 <= number <= 48:
        return number - 36
    if 72 <= number <= 80:
        return number - 68
    if 104 <= number <= 112:
        return number - 100

    group_map = {
        5: 13, 13: 13, 31: 13, 49: 13, 81: 13, 113: 13,
        6: 14, 14: 14, 32: 14, 50: 14, 82: 14, 114: 14,
        7: 15, 15: 15, 33: 15, 51: 15, 83: 15, 115: 15,
        8: 16, 16: 16, 34: 16, 52: 16, 84: 16, 116: 16,
        9: 17, 17: 17, 35: 17, 53: 17, 85: 17, 117: 17,
        10: 18, 18: 18, 36: 18, 54: 18, 86: 18, 118: 18,
    }

    return group_map.get(number, 1)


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


def get_block(number, group=None):
    if number in LANTHANIDES or number in ACTINIDES:
        return "f"
    if number == 2:
        return "s"

    group = group if group is not None else get_group(number)

    if group in (1, 2):
        return "s"
    if group >= 13:
        return "p"
    return "d"


def get_classifications(number, category=None, group=None, block=None):
    category = category or get_category(number)
    group = get_group(number) if group is None else group
    block = get_block(number, group) if block is None else block

    tags = []

    if category != "Unknown":
        tags.append(category)

    # Primary chemical classification
    if category in {
        "Alkali metal", "Alkaline earth metal", "Transition metal",
        "Post-transition metal", "Lanthanide", "Actinide"
    }:
        tags.append("Metal")
    elif category == "Metalloid":
        tags.append("Metalloid")
    elif category in {"Reactive nonmetal", "Halogen", "Noble gas"}:
        tags.append("Nonmetal")
    else:
        tags.append("Unknown chemical properties")

    if number in REACTIVE_NONMETALS:
        tags.append("Reactive nonmetal")

    # Periodic group families
    tags.append(GROUP_FAMILIES[group])

    # Blocks
    tags.append({
        "s": "S-block",
        "p": "P-block",
        "d": "D-block",
        "f": "F-block",
    }[block])

    # Main group
    if group in {1, 2, 13, 14, 15, 16, 17, 18}:
        tags.append("Main-group element")

    # Inner transition
    if block == "f":
        tags.append("Inner-transition element")

    # Rare earth conventions commonly include Sc, Y and lanthanides.
    if number in {21, 39} or number in LANTHANIDES:
        tags.append("Rare-earth element")

    if number in LANTHANIDES:
        tags.append("Lanthanoid")

    if number in ACTINIDES:
        tags.append("Actinoid")

    if number in SYNTHETIC_ELEMENTS:
        tags.append("Synthetic or predominantly synthetic")
    else:
        tags.append("Naturally occurring")

    if number in TRANSURANIUM:
        tags.append("Transuranium element")

    if number in NO_STABLE_ISOTOPES:
        tags.append("No stable isotopes")

    if number in DIATOMIC_ELEMENTS:
        tags.append("Diatomic elemental form")

    if number in POLYATOMIC_NONMETALS:
        tags.append("Polyatomic nonmetal")

    return list(dict.fromkeys(tags))


# ---------------------------------------------------------
# PHYSICAL STATE
# ---------------------------------------------------------

GASES = {1, 2, 7, 8, 9, 10, 17, 18, 36, 54, 86}
LIQUIDS = {35, 80}
UNKNOWN_STATE = {85, 117, 118, *range(104, 119)}


def get_state(number, temperature_k=298.15):
    data = SCIENTIFIC_DATA.get(number, {})

    melting = data.get("melting_k")
    boiling = data.get("boiling_k")

    if melting is not None and boiling is not None:
        if temperature_k < melting:
            return "Solid"
        if temperature_k < boiling:
            return "Liquid"
        return "Gas"

    if number in UNKNOWN_STATE:
        return "Unknown"

    if abs(temperature_k - 298.15) < 0.1:
        if number in GASES:
            return "Gas"
        if number in LIQUIDS:
            return "Liquid"
        return "Solid"

    return "Not established for this temperature"


# ---------------------------------------------------------
# BUILD ELEMENT DATABASE
# ---------------------------------------------------------

ELEMENTS = []

for number, symbol, name, mass in ELEMENTS_RAW:
    group = get_group(number)
    period = get_period(number)
    category = get_category(number)
    block = get_block(number, group)

    row = period
    column = group

    # Separate f-block rows
    if 58 <= number <= 71:
        row, column = 8, number - 54

    if 90 <= number <= 103:
        row, column = 9, number - 86

    if number == 57:
        row, column = 6, 3

    if number == 89:
        row, column = 7, 3

    tags = get_classifications(number, category, group, block)
    scientific = SCIENTIFIC_DATA.get(number, {})

    if category == "Metalloid":
        primary = "Metalloid"
    elif category == "Unknown":
        primary = "Unknown"
    elif "Metal" in tags:
        primary = "Metal"
    else:
        primary = "Nonmetal"

    ELEMENTS.append({
        "number": number,
        "atomic_number": number,
        "symbol": symbol,
        "name": name,
        "protons": number,
        "electrons": number,
        "mass": mass,
        "atomic_mass": mass,
        "mass_basis": (
            "Representative isotope mass number"
            if number in REPRESENTATIVE_MASS_ELEMENTS
            else "Relative atomic mass"
        ),
        "mass_display": (
            f"[{mass:g}]"
            if number in REPRESENTATIVE_MASS_ELEMENTS
            else f"{mass:g}"
        ),

        "category": category,
        "primary_classification": primary,
        "classifications": tags,

        "group": group,
        "group_family": GROUP_FAMILIES[group],
        "period": period,
        "block": block,

        "row": row,
        "column": column,
        "table_row": row,
        "table_col": column,

        "color": CATEGORY_COLORS[category],
        "is_metal": primary == "Metal",

        "state": get_state(number),
        "state_confidence": (
            "Uncertain"
            if number in UNKNOWN_STATE
            else "Standard-state reference"
        ),

        "electron_configuration": scientific.get("electron_configuration"),
        "density": scientific.get("density"),
        "density_unit": scientific.get("density_unit"),
        "ionisation_energy": scientific.get("ionisation_energy"),
        "isotopes": scientific.get("isotopes"),
        "melting_k": scientific.get("melting_k"),
        "boiling_k": scientific.get("boiling_k"),
        "uses": scientific.get("uses"),

        "supply_risk": None,
        "discovery": None,
        "discoverer": None,

        "radioactive": number in NO_STABLE_ISOTOPES,
        "synthetic": number in SYNTHETIC_ELEMENTS,
        "transuranium": number in TRANSURANIUM,
    })


# ---------------------------------------------------------
# LOOKUP HELPERS
# ---------------------------------------------------------

ELEMENT_BY_NUMBER = {e["number"]: e for e in ELEMENTS}
ELEMENT_BY_SYMBOL = {e["symbol"].casefold(): e for e in ELEMENTS}
ELEMENT_BY_NAME = {e["name"].casefold(): e for e in ELEMENTS}


def find_element(query):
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

    matches = [
        e for e in ELEMENTS
        if key in e["name"].casefold()
    ]

    return matches[0] if len(matches) == 1 else None


def search_elements(query):
    key = str(query or "").strip().casefold()

    if not key:
        return ELEMENTS.copy()

    return [
        e for e in ELEMENTS
        if key in e["name"].casefold()
        or key in e["symbol"].casefold()
        or key == str(e["number"])
    ]
