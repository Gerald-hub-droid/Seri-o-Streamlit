"""Shared tool logic used by both the tool pages and the site assistant."""

import ast
import json
import math
import operator
import re
from urllib.request import Request, urlopen

import streamlit as st

# ---------------------------------------------------------------------------
# Units
# ---------------------------------------------------------------------------

UNITS = {
    'Length': {'Meter (m)': 1, 'Kilometer (km)': 1000, 'Centimeter (cm)': 0.01, 'Millimeter (mm)': 0.001, 'Mile (mi)': 1609.344, 'Foot (ft)': 0.3048, 'Inch (in)': 0.0254},
    'Mass': {'Kilogram (kg)': 1, 'Gram (g)': 0.001, 'Milligram (mg)': 1e-06, 'Pound (lb)': 0.45359237, 'Ounce (oz)': 0.0283495},
    'Area': {'Square Meter (m²)': 1, 'Square Kilometer (km²)': 1000000, 'Square Centimeter (cm²)': 0.0001, 'Square Foot (ft²)': 0.092903, 'Hectare (ha)': 10000, 'Acre': 4046.856},
    'Volume': {'Liter (L)': 1, 'Milliliter (mL)': 0.001, 'Cubic Meter (m³)': 1000, 'Cubic Centimeter (cm³)': 0.001, 'Gallon (US)': 3.78541},
    'Speed': {'Meter per Second (m/s)': 1, 'Kilometer per Hour (km/h)': 0.277778, 'Mile per Hour (mph)': 0.44704, 'Foot per Second (ft/s)': 0.3048},
    'Time': {'Second (s)': 1, 'Minute (min)': 60, 'Hour (hr)': 3600, 'Day': 86400},
    'Pressure': {'Pascal (Pa)': 1, 'Kilopascal (kPa)': 1000, 'Megapascal (MPa)': 1000000, 'Bar': 100000, 'Atmosphere (atm)': 101325, 'PSI': 6894.76},
    'Energy': {'Joule (J)': 1, 'Kilojoule (kJ)': 1000, 'Calorie (cal)': 4.184, 'Kilowatt-hour (kWh)': 3600000},
    'Power': {'Watt (W)': 1, 'Kilowatt (kW)': 1000, 'Horsepower (hp)': 745.7},
}
TEMPERATURES = ['Celsius (°C)', 'Fahrenheit (°F)', 'Kelvin (K)']


def short_name(unit):
    return unit.split('(')[-1].rstrip(')') if '(' in unit else unit


def to_celsius(value, unit):
    if unit == TEMPERATURES[0]:
        return value
    if unit == TEMPERATURES[1]:
        return (value - 32) * 5 / 9
    return value - 273.15


def from_celsius(celsius, unit):
    if unit == TEMPERATURES[0]:
        return celsius
    if unit == TEMPERATURES[1]:
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def convert(category, value, source, target):
    if category == 'Temperature':
        return from_celsius(to_celsius(value, source), target)
    return value * UNITS[category][source] / UNITS[category][target]


def _norm_alias(text):
    text = text.lower().strip().replace('²', '2').replace('³', '3').replace('°', '')
    text = re.sub(r'^(?:degrees?|deg)\s+', '', text)
    text = re.sub(r'\s*/\s*', '/', text)
    return re.sub(r'\s+', ' ', text)


def _build_unit_aliases():
    table = {}

    def add(alias, category, unit):
        table.setdefault(_norm_alias(alias), (category, unit))

    for category, units in UNITS.items():
        for unit in units:
            match = re.match(r'(.+?)\s*\((.+)\)$', unit)
            full, short = (match.group(1), match.group(2)) if match else (unit, None)
            if short and short.lower() != 'us':
                add(short, category, unit)
            add(full, category, unit)
            add(full + 's', category, unit)
            if ' per ' in full.lower():
                add(full.lower().replace(' per ', '/'), category, unit)
    for unit, aliases in {
        'Foot (ft)': ['feet', 'foot', 'ft'], 'Inch (in)': ['inches', 'inch'], 'Pound (lb)': ['lbs', 'pounds', 'pound'],
        'Kilogram (kg)': ['kilo', 'kilos'], 'Meter (m)': ['metre', 'metres', 'meters'],
        'Kilometer (km)': ['kilometre', 'kilometres', 'kilometers'], 'Liter (L)': ['litre', 'litres', 'liters'],
        'Gallon (US)': ['gal', 'gallon', 'gallons'], 'Second (s)': ['sec', 'secs', 'seconds'],
        'Minute (min)': ['mins', 'minutes', 'minute'], 'Hour (hr)': ['h', 'hrs', 'hours', 'hour'],
        'Kilometer per Hour (km/h)': ['kph', 'kmh', 'kilometers per hour'], 'Mile per Hour (mph)': ['miles per hour'],
        'Meter per Second (m/s)': ['meters per second'], 'Day': ['days'], 'Acre': ['acres'],
        'Horsepower (hp)': ['horsepower'], 'Square Meter (m²)': ['sqm', 'square meters'],
        'Square Foot (ft²)': ['sqft', 'sq ft', 'square feet', 'square foot'], 'Kilowatt-hour (kWh)': ['kwh'],
    }.items():
        category = next(c for c, u in UNITS.items() if unit in u)
        for alias in aliases:
            add(alias, category, unit)
    for unit, aliases in zip(TEMPERATURES, [['c', 'celsius', 'centigrade'], ['f', 'fahrenheit'], ['k', 'kelvin']]):
        for alias in aliases:
            add(alias, 'Temperature', unit)
    return table


UNIT_ALIASES = _build_unit_aliases()


def resolve_unit(text):
    return UNIT_ALIASES.get(_norm_alias(text.rstrip('.?! ')))


# ---------------------------------------------------------------------------
# Currency
# ---------------------------------------------------------------------------

CURRENCIES = {
    'Philippine Peso (PHP)': 'PHP', 'US Dollar (USD)': 'USD', 'Euro (EUR)': 'EUR', 'Japanese Yen (JPY)': 'JPY',
    'British Pound (GBP)': 'GBP', 'Australian Dollar (AUD)': 'AUD', 'Canadian Dollar (CAD)': 'CAD',
    'Singapore Dollar (SGD)': 'SGD', 'Chinese Yuan (CNY)': 'CNY', 'South Korean Won (KRW)': 'KRW',
    'Indian Rupee (INR)': 'INR', 'Swiss Franc (CHF)': 'CHF', 'Hong Kong Dollar (HKD)': 'HKD',
    'Thai Baht (THB)': 'THB', 'Indonesian Rupiah (IDR)': 'IDR',
}
CURRENCY_ALIASES = {
    'peso': 'PHP', 'pesos': 'PHP', 'philippine peso': 'PHP', 'dollar': 'USD', 'dollars': 'USD', 'us dollar': 'USD',
    'us dollars': 'USD', 'bucks': 'USD', 'euro': 'EUR', 'euros': 'EUR', 'yen': 'JPY', 'pound': 'GBP', 'pounds': 'GBP',
    'sterling': 'GBP', 'australian dollar': 'AUD', 'canadian dollar': 'CAD', 'singapore dollar': 'SGD', 'yuan': 'CNY',
    'renminbi': 'CNY', 'won': 'KRW', 'rupee': 'INR', 'rupees': 'INR', 'franc': 'CHF', 'francs': 'CHF',
    'hong kong dollar': 'HKD', 'baht': 'THB', 'rupiah': 'IDR',
}
for _label, _code in CURRENCIES.items():
    CURRENCY_ALIASES.setdefault(_code.lower(), _code)
    CURRENCY_ALIASES.setdefault(_label.split(' (')[0].lower(), _code)


def resolve_currency(text):
    return CURRENCY_ALIASES.get(re.sub(r'\s+', ' ', text.lower().strip().rstrip('.?! ')))


@st.cache_data(ttl=3600)
def get_exchange_rate(base, target):
    url = f'https://api.frankfurter.dev/v2/rate/{base}/{target}'
    request = Request(url, headers={'User-Agent': 'EngineersHub/1.0'})
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode('utf-8'))
    return data['rate'], data['date']


# ---------------------------------------------------------------------------
# BMI
# ---------------------------------------------------------------------------

BMI_SYSTEMS = ['Metric (kg and cm)', 'Imperial (lb and inches)']
BMI_SEGMENTS = [  # (upper limit, label, color)
    (18.5, 'Underweight', '#3b82f6'),
    (25.0, 'Normal weight', '#22c55e'),
    (30.0, 'Overweight', '#f59e0b'),
    (float('inf'), 'Obesity', '#ef4444'),
]


def bmi_category(bmi):
    for limit, label, color in BMI_SEGMENTS:
        if bmi < limit:
            return label, color
    return BMI_SEGMENTS[-1][1], BMI_SEGMENTS[-1][2]


def bmi_value(weight, height, metric=True):
    """metric: kg and cm. imperial: lb and inches."""
    if metric:
        return weight / (height / 100) ** 2
    return weight / height ** 2 * 703


def healthy_range(height, metric=True):
    if metric:
        h = height / 100
        return 18.5 * h ** 2, 24.9 * h ** 2
    return 18.5 * height ** 2 / 703, 24.9 * height ** 2 / 703


# ---------------------------------------------------------------------------
# Safe calculator
# ---------------------------------------------------------------------------

_BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
           ast.Pow: operator.pow, ast.Mod: operator.mod, ast.FloorDiv: operator.floordiv}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_FUNCS = {'sqrt': math.sqrt, 'abs': abs, 'round': round, 'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
          'log': math.log10, 'ln': math.log, 'exp': math.exp}
_CONSTS = {'pi': math.pi, 'e': math.e}


def safe_eval(expression):
    """Evaluate a plain arithmetic expression safely. Raises ValueError if it is not valid."""
    text = (expression.replace('×', '*').replace('÷', '/').replace('−', '-').replace('^', '**')
            .replace('π', 'pi').replace(',', ''))
    if len(text) > 120:
        raise ValueError('That expression is too long.')

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name) and node.id in _CONSTS:
            return _CONSTS[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError('That exponent is too large.')
            return _BINARY[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
            return _UNARY[type(node.op)](walk(node.operand))
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCS
                and len(node.args) == 1 and not node.keywords):
            return _FUNCS[node.func.id](walk(node.args[0]))
        raise ValueError('I can only do basic arithmetic here.')

    try:
        value = walk(ast.parse(text, mode='eval'))
    except ZeroDivisionError:
        raise ValueError('Cannot divide by zero.')
    except (SyntaxError, TypeError, OverflowError):
        raise ValueError('I could not read that calculation.')
    if isinstance(value, complex) or not math.isfinite(value):
        raise ValueError('That result is outside the range I can show.')
    return value
