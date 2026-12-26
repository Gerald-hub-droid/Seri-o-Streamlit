from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class Element:
    number: int
    symbol: str
    name: str
    mass: str
    category: str
    period: int
    group: Optional[int]
    row: int
    col: int
    state: str
    summary: str


CATEGORY_LABELS: Dict[str, str] = {
    "reactive-nonmetal": "Reactive nonmetal",
    "noble-gas": "Noble gas",
    "alkali-metal": "Alkali metal",
    "alkaline-earth-metal": "Alkaline earth metal",
    "metalloid": "Metalloid",
    "halogen": "Halogen",
    "post-transition-metal": "Post-transition metal",
    "transition-metal": "Transition metal",
    "lanthanide": "Lanthanide",
    "actinide": "Actinide",
    "unknown": "Unknown",
}

# RSC Periodic Table layout: 57 (La) and 89 (Ac) stay in the main grid;
# 58-71 (Ce-Lu) and 90-103 (Th-Lr) sit in the bottom rows with no duplicates.
ELEMENTS: List[Element] = [
    Element(1, "H", "Hydrogen", "1.008", "reactive-nonmetal", 1, 1, 1, 1, "Gas", "Lightest and most abundant element."),
    Element(2, "He", "Helium", "4.0026", "noble-gas", 1, 18, 1, 18, "Gas", "Inert noble gas with lowest boiling point."),
    Element(3, "Li", "Lithium", "6.94", "alkali-metal", 2, 1, 2, 1, "Solid", "Soft alkali metal widely used in batteries."),
    Element(4, "Be", "Beryllium", "9.0122", "alkaline-earth-metal", 2, 2, 2, 2, "Solid", "Lightweight, stiff alkaline earth metal."),
    Element(5, "B", "Boron", "10.81", "metalloid", 2, 13, 2, 13, "Solid", "Metalloid used in borosilicate glass and filaments."),
    Element(6, "C", "Carbon", "12.011", "reactive-nonmetal", 2, 14, 2, 14, "Solid", "Basis of organic chemistry and allotropes."),
    Element(7, "N", "Nitrogen", "14.007", "reactive-nonmetal", 2, 15, 2, 15, "Gas", "Makes up ~78% of Earth's atmosphere."),
    Element(8, "O", "Oxygen", "15.999", "reactive-nonmetal", 2, 16, 2, 16, "Gas", "Essential for respiration and combustion."),
    Element(9, "F", "Fluorine", "18.998", "halogen", 2, 17, 2, 17, "Gas", "Most electronegative and reactive element."),
    Element(10, "Ne", "Neon", "20.180", "noble-gas", 2, 18, 2, 18, "Gas", "Noble gas famous for reddish-orange discharge."),
    Element(11, "Na", "Sodium", "22.99", "alkali-metal", 3, 1, 3, 1, "Solid", "Reactive alkali metal; key in table salt."),
    Element(12, "Mg", "Magnesium", "24.305", "alkaline-earth-metal", 3, 2, 3, 2, "Solid", "Light structural metal and chlorophyll center."),
    Element(13, "Al", "Aluminium", "26.982", "post-transition-metal", 3, 13, 3, 13, "Solid", "Corrosion-resistant lightweight metal."),
    Element(14, "Si", "Silicon", "28.085", "metalloid", 3, 14, 3, 14, "Solid", "Semiconductor backbone of electronics."),
    Element(15, "P", "Phosphorus", "30.974", "reactive-nonmetal", 3, 15, 3, 15, "Solid", "Vital to DNA, ATP, and fertilizers."),
    Element(16, "S", "Sulfur", "32.06", "reactive-nonmetal", 3, 16, 3, 16, "Solid", "Yellow nonmetal used in sulfuric acid."),
    Element(17, "Cl", "Chlorine", "35.45", "halogen", 3, 17, 3, 17, "Gas", "Disinfectant halogen forming NaCl."),
    Element(18, "Ar", "Argon", "39.948", "noble-gas", 3, 18, 3, 18, "Gas", "Third most common atmospheric gas."),
    Element(19, "K", "Potassium", "39.098", "alkali-metal", 4, 1, 4, 1, "Solid", "Reactive alkali metal essential for nerves."),
    Element(20, "Ca", "Calcium", "40.078", "alkaline-earth-metal", 4, 2, 4, 2, "Solid", "Structural metal in bones and limestone."),
    Element(21, "Sc", "Scandium", "44.956", "transition-metal", 4, 3, 4, 3, "Solid", "Lightweight transition metal for alloys."),
    Element(22, "Ti", "Titanium", "47.867", "transition-metal", 4, 4, 4, 4, "Solid", "High strength-to-weight corrosion-resistant metal."),
    Element(23, "V", "Vanadium", "50.942", "transition-metal", 4, 5, 4, 5, "Solid", "Used in high-strength steel alloys."),
    Element(24, "Cr", "Chromium", "51.996", "transition-metal", 4, 6, 4, 6, "Solid", "Provides stainless steel corrosion resistance."),
    Element(25, "Mn", "Manganese", "54.938", "transition-metal", 4, 7, 4, 7, "Solid", "Essential in steelmaking and enzymes."),
    Element(26, "Fe", "Iron", "55.845", "transition-metal", 4, 8, 4, 8, "Solid", "Primary component of steel and Earth's core."),
    Element(27, "Co", "Cobalt", "58.933", "transition-metal", 4, 9, 4, 9, "Solid", "Used in superalloys, magnets, and pigments."),
    Element(28, "Ni", "Nickel", "58.693", "transition-metal", 4, 10, 4, 10, "Solid", "Corrosion-resistant metal in alloys and cells."),
    Element(29, "Cu", "Copper", "63.546", "transition-metal", 4, 11, 4, 11, "Solid", "High-conductivity electrical metal."),
    Element(30, "Zn", "Zinc", "65.38", "transition-metal", 4, 12, 4, 12, "Solid", "Used for galvanizing steel and brass."),
    Element(31, "Ga", "Gallium", "69.723", "post-transition-metal", 4, 13, 4, 13, "Solid", "Low-melting metal used in semiconductors."),
    Element(32, "Ge", "Germanium", "72.63", "metalloid", 4, 14, 4, 14, "Solid", "Early semiconductor and fiber-optics material."),
    Element(33, "As", "Arsenic", "74.922", "metalloid", 4, 15, 4, 15, "Solid", "Metalloid used in III-V semiconductors."),
    Element(34, "Se", "Selenium", "78.971", "reactive-nonmetal", 4, 16, 4, 16, "Solid", "Photoconductive nonmetal and trace nutrient."),
    Element(35, "Br", "Bromine", "79.904", "halogen", 4, 17, 4, 17, "Liquid", "Dense reddish-brown liquid halogen."),
    Element(36, "Kr", "Krypton", "83.798", "noble-gas", 4, 18, 4, 18, "Gas", "Heavy noble gas used in specialty lighting."),
    Element(37, "Rb", "Rubidium", "85.468", "alkali-metal", 5, 1, 5, 1, "Solid", "Soft alkali metal used in atomic clocks."),
    Element(38, "Sr", "Strontium", "87.62", "alkaline-earth-metal", 5, 2, 5, 2, "Solid", "Produces red flames in pyrotechnics."),
    Element(39, "Y", "Yttrium", "88.906", "transition-metal", 5, 3, 5, 3, "Solid", "Used in phosphors and YAG lasers."),
    Element(40, "Zr", "Zirconium", "91.224", "transition-metal", 5, 4, 5, 4, "Solid", "Low neutron-absorption reactor cladding metal."),
    Element(41, "Nb", "Niobium", "92.906", "transition-metal", 5, 5, 5, 5, "Solid", "Superconducting alloys and HSLA steel."),
    Element(42, "Mo", "Molybdenum", "95.95", "transition-metal", 5, 6, 5, 6, "Solid", "High-temperature refractory alloy metal."),
    Element(43, "Tc", "Technetium", "98", "transition-metal", 5, 7, 5, 7, "Synthetic", "Lightest predominantly radioactive element."),
    Element(44, "Ru", "Ruthenium", "101.07", "transition-metal", 5, 8, 5, 8, "Solid", "Platinum-group catalyst metal."),
    Element(45, "Rh", "Rhodium", "102.906", "transition-metal", 5, 9, 5, 9, "Solid", "Reflective catalyst used in converters."),
    Element(46, "Pd", "Palladium", "106.42", "transition-metal", 5, 10, 5, 10, "Solid", "Catalytic converter and hydrogen-storage metal."),
    Element(47, "Ag", "Silver", "107.868", "transition-metal", 5, 11, 5, 11, "Solid", "Highest electrical conductivity of any element."),
    Element(48, "Cd", "Cadmium", "112.414", "transition-metal", 5, 12, 5, 12, "Solid", "Used in coatings and specialized cells."),
    Element(49, "In", "Indium", "114.818", "post-transition-metal", 5, 13, 5, 13, "Solid", "Key component of ITO touchscreens."),
    Element(50, "Sn", "Tin", "118.71", "post-transition-metal", 5, 14, 5, 14, "Solid", "Used in solder and bronze alloys."),
    Element(51, "Sb", "Antimony", "121.76", "metalloid", 5, 15, 5, 15, "Solid", "Metalloid used in flame retardants and alloys."),
    Element(52, "Te", "Tellurium", "127.6", "metalloid", 5, 16, 5, 16, "Solid", "Used in thermoelectric and solar films."),
    Element(53, "I", "Iodine", "126.904", "halogen", 5, 17, 5, 17, "Solid", "Violet-subliming halogen and thyroid nutrient."),
    Element(54, "Xe", "Xenon", "131.293", "noble-gas", 5, 18, 5, 18, "Gas", "Heavy noble gas used in ion thrusters."),
    Element(55, "Cs", "Caesium", "132.905", "alkali-metal", 6, 1, 6, 1, "Solid", "Defines the SI second in atomic clocks."),
    Element(56, "Ba", "Barium", "137.327", "alkaline-earth-metal", 6, 2, 6, 2, "Solid", "Dense alkaline earth used in drilling fluids."),
    Element(57, "La", "Lanthanum", "138.905", "lanthanide", 6, 3, 6, 3, "Solid", "First lanthanide; optical glass and batteries."),
    Element(72, "Hf", "Hafnium", "178.49", "transition-metal", 6, 4, 6, 4, "Solid", "High-k dielectric and nuclear control metal."),
    Element(73, "Ta", "Tantalum", "180.948", "transition-metal", 6, 5, 6, 5, "Solid", "Corrosion-proof capacitor metal."),
    Element(74, "W", "Tungsten", "183.84", "transition-metal", 6, 6, 6, 6, "Solid", "Highest melting point of all pure metals."),
    Element(75, "Re", "Rhenium", "186.207", "transition-metal", 6, 7, 6, 7, "Solid", "Used in single-crystal turbine superalloys."),
    Element(76, "Os", "Osmium", "190.23", "transition-metal", 6, 8, 6, 8, "Solid", "Densest naturally occurring element."),
    Element(77, "Ir", "Iridium", "192.217", "transition-metal", 6, 9, 6, 9, "Solid", "Extremely corrosion-resistant platinum metal."),
    Element(78, "Pt", "Platinum", "195.084", "transition-metal", 6, 10, 6, 10, "Solid", "Precious catalytic and jewelry metal."),
    Element(79, "Au", "Gold", "196.967", "transition-metal", 6, 11, 6, 11, "Solid", "Malleable, non-tarnishing precious metal."),
    Element(80, "Hg", "Mercury", "200.592", "transition-metal", 6, 12, 6, 12, "Liquid", "Only metallic element liquid near room temp."),
    Element(81, "Tl", "Thallium", "204.38", "post-transition-metal", 6, 13, 6, 13, "Solid", "Soft, toxic post-transition metal."),
    Element(82, "Pb", "Lead", "207.2", "post-transition-metal", 6, 14, 6, 14, "Solid", "Dense shielding metal."),
    Element(83, "Bi", "Bismuth", "208.98", "post-transition-metal", 6, 15, 6, 15, "Solid", "Diamagnetic metal with hopper crystals."),
    Element(84, "Po", "Polonium", "209", "post-transition-metal", 6, 16, 6, 16, "Solid", "Rare, highly radioactive alpha emitter."),
    Element(85, "At", "Astatine", "210", "halogen", 6, 17, 6, 17, "Solid", "Rarest naturally occurring halogen."),
    Element(86, "Rn", "Radon", "222", "noble-gas", 6, 18, 6, 18, "Gas", "Radioactive noble gas."),
    Element(87, "Fr", "Francium", "223", "alkali-metal", 7, 1, 7, 1, "Solid", "Extremely radioactive alkali metal."),
    Element(88, "Ra", "Radium", "226", "alkaline-earth-metal", 7, 2, 7, 2, "Solid", "Luminescent radioactive alkaline earth."),
    Element(89, "Ac", "Actinium", "227", "actinide", 7, 3, 7, 3, "Solid", "First actinide; neutron and alpha sources."),
    Element(104, "Rf", "Rutherfordium", "267", "transition-metal", 7, 4, 7, 4, "Synthetic", "Superheavy transactinide element."),
    Element(105, "Db", "Dubnium", "268", "transition-metal", 7, 5, 7, 5, "Synthetic", "Superheavy synthetic element."),
    Element(106, "Sg", "Seaborgium", "269", "transition-metal", 7, 6, 7, 6, "Synthetic", "Superheavy synthetic element."),
    Element(107, "Bh", "Bohrium", "270", "transition-metal", 7, 7, 7, 7, "Synthetic", "Superheavy synthetic element."),
    Element(108, "Hs", "Hassium", "277", "transition-metal", 7, 8, 7, 8, "Synthetic", "Superheavy synthetic element."),
    Element(109, "Mt", "Meitnerium", "278", "unknown", 7, 9, 7, 9, "Synthetic", "Superheavy synthetic element."),
    Element(110, "Ds", "Darmstadtium", "281", "unknown", 7, 10, 7, 10, "Synthetic", "Superheavy synthetic element."),
    Element(111, "Rg", "Roentgenium", "282", "unknown", 7, 11, 7, 11, "Synthetic", "Superheavy synthetic element."),
    Element(112, "Cn", "Copernicium", "285", "transition-metal", 7, 12, 7, 12, "Synthetic", "Superheavy volatile metal."),
    Element(113, "Nh", "Nihonium", "286", "unknown", 7, 13, 7, 13, "Synthetic", "Superheavy synthetic element."),
    Element(114, "Fl", "Flerovium", "289", "post-transition-metal", 7, 14, 7, 14, "Synthetic", "Superheavy synthetic element."),
    Element(115, "Mc", "Moscovium", "290", "unknown", 7, 15, 7, 15, "Synthetic", "Superheavy synthetic element."),
    Element(116, "Lv", "Livermorium", "293", "unknown", 7, 16, 7, 16, "Synthetic", "Superheavy synthetic element."),
    Element(117, "Ts", "Tennessine", "294", "halogen", 7, 17, 7, 17, "Synthetic", "Superheavy synthetic element."),
    Element(118, "Og", "Oganesson", "294", "noble-gas", 7, 18, 7, 18, "Synthetic", "Heaviest synthesized element."),
]

LANTHANIDES: List[Element] = [
    Element(58, "Ce", "Cerium", "140.116", "lanthanide", 6, None, 9, 4, "Solid", "Most abundant rare earth; polishing and catalysts."),
    Element(59, "Pr", "Praseodymium", "140.908", "lanthanide", 6, None, 9, 5, "Solid", "Didymium glass and aircraft alloys."),
    Element(60, "Nd", "Neodymium", "144.242", "lanthanide", 6, None, 9, 6, "Solid", "Core of high-strength NdFeB magnets."),
    Element(61, "Pm", "Promethium", "145", "lanthanide", 6, None, 9, 7, "Synthetic", "Radioactive lanthanide; nuclear batteries."),
    Element(62, "Sm", "Samarium", "150.36", "lanthanide", 6, None, 9, 8, "Solid", "High-temperature SmCo magnets."),
    Element(63, "Eu", "Europium", "151.964", "lanthanide", 6, None, 9, 9, "Solid", "Red/blue phosphor in displays and banknotes."),
    Element(64, "Gd", "Gadolinium", "157.25", "lanthanide", 6, None, 9, 10, "Solid", "MRI contrast agent and magnetic cooling."),
    Element(65, "Tb", "Terbium", "158.925", "lanthanide", 6, None, 9, 11, "Solid", "Green phosphors and Terfenol-D actuators."),
    Element(66, "Dy", "Dysprosium", "162.5", "lanthanide", 6, None, 9, 12, "Solid", "Boosts coercivity in EV traction magnets."),
    Element(67, "Ho", "Holmium", "164.93", "lanthanide", 6, None, 9, 13, "Solid", "Strongest magnetic moment of any element."),
    Element(68, "Er", "Erbium", "167.259", "lanthanide", 6, None, 9, 14, "Solid", "Fiber-optic amplifier dopant."),
    Element(69, "Tm", "Thulium", "168.934", "lanthanide", 6, None, 9, 15, "Solid", "Portable X-ray sources and solid-state lasers."),
    Element(70, "Yb", "Ytterbium", "173.045", "lanthanide", 6, None, 9, 16, "Solid", "Atomic clocks and fiber lasers."),
    Element(71, "Lu", "Lutetium", "174.967", "lanthanide", 6, None, 9, 17, "Solid", "Densest, hardest lanthanide; PET scintillators."),
]

ACTINIDES: List[Element] = [
    Element(90, "Th", "Thorium", "232.038", "actinide", 7, None, 10, 4, "Solid", "Fertile actinide studied in molten-salt reactors."),
    Element(91, "Pa", "Protactinium", "231.036", "actinide", 7, None, 10, 5, "Solid", "Rare, radioactive actinide."),
    Element(92, "U", "Uranium", "238.029", "actinide", 7, None, 10, 6, "Solid", "Primary nuclear reactor fuel."),
    Element(93, "Np", "Neptunium", "237", "actinide", 7, None, 10, 7, "Solid", "First transuranic element."),
    Element(94, "Pu", "Plutonium", "244", "actinide", 7, None, 10, 8, "Solid", "Fissile actinide and RTG heat source."),
    Element(95, "Am", "Americium", "243", "actinide", 7, None, 10, 9, "Solid", "Used in ionization smoke detectors."),
    Element(96, "Cm", "Curium", "247", "actinide", 7, None, 10, 10, "Solid", "Alpha-particle spectrometer source."),
    Element(97, "Bk", "Berkelium", "247", "actinide", 7, None, 10, 11, "Solid", "Target material for heavier elements."),
    Element(98, "Cf", "Californium", "251", "actinide", 7, None, 10, 12, "Solid", "Strong portable neutron emitter."),
    Element(99, "Es", "Einsteinium", "252", "actinide", 7, None, 10, 13, "Synthetic", "Synthesized in trace quantities."),
    Element(100, "Fm", "Fermium", "257", "actinide", 7, None, 10, 14, "Synthetic", "Heaviest element formed by neutron capture."),
    Element(101, "Md", "Mendelevium", "258", "actinide", 7, None, 10, 15, "Synthetic", "Synthetic transuranic actinide."),
    Element(102, "No", "Nobelium", "259", "actinide", 7, None, 10, 16, "Synthetic", "Synthetic transuranic actinide."),
    Element(103, "Lr", "Lawrencium", "266", "actinide", 7, None, 10, 17, "Synthetic", "Final actinide; synthetic element."),
]

ALL_ELEMENTS: List[Element] = ELEMENTS + LANTHANIDES + ACTINIDES
ELEMENT_BY_NUMBER: Dict[int, Element] = {el.number: el for el in ALL_ELEMENTS}
