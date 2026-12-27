"""BMI Calculator with a visual scale and healthy weight range."""

import streamlit as st

from core.tools import BMI_SEGMENTS, BMI_SYSTEMS, bmi_category, bmi_value, healthy_range
from core.ui import result_card, setup_page

SCALE_MIN, SCALE_MAX = 10.0, 40.0
SYSTEMS = BMI_SYSTEMS


def scale_html(bmi):
    widths = [(18.5 - SCALE_MIN), (25 - 18.5), (30 - 25), (SCALE_MAX - 30)]
    total = SCALE_MAX - SCALE_MIN
    bars = ''.join(
        f'<div style="width:{w / total * 100:.2f}%;background:{color}"></div>'
        for w, (_, _, color) in zip(widths, BMI_SEGMENTS)
    )
    position = min(max((bmi - SCALE_MIN) / total, 0), 1) * 100
    return (
        f'<div class="scale-bar">{bars}<div class="scale-marker" style="left:calc({position:.2f}% - 2px)"></div></div>'
        '<div class="scale-labels"><span>10</span><span>18.5</span><span>25</span><span>30</span><span>40+</span></div>'
    )


setup_page(
    'bmi',
    'BMI Calculator',
    'Calculate your Body Mass Index and see where you fall on the scale.',
    '🧮',
    header=False,
    pills=['Metric & imperial', 'Visual scale', 'Healthy range'],
)

st.session_state.setdefault('bmi_system', SYSTEMS[0])
for key, default in (('bmi_w_metric', 60.0), ('bmi_h_metric', 165.0), ('bmi_w_imperial', 132.0), ('bmi_h_imperial', 65.0)):
    st.session_state.setdefault(key, default)

left, right = st.columns([1, 1.25], gap='large')
with left:
    with st.container(border=True):
        st.markdown('#### Your measurements')
        system = st.radio('Measurement system', SYSTEMS, key='bmi_system', horizontal=True)
        metric = system == SYSTEMS[0]
        suffix = 'metric' if metric else 'imperial'
        weight = st.number_input('Weight (kg)' if metric else 'Weight (lb)', min_value=1.0, key=f'bmi_w_{suffix}', format='%g')
        height = st.number_input('Height (cm)' if metric else 'Height (inches)', min_value=1.0, key=f'bmi_h_{suffix}', format='%g')

with right:
    bmi = bmi_value(weight, height, metric)
    low, high = healthy_range(height, metric)
    label, _ = bmi_category(bmi)
    healthy = f'{low:.1f} – {high:.1f} {"kg" if metric else "lb"}'
    result_card('Your Body Mass Index', f'{bmi:.1f}', label, f'Healthy weight range for your height: {healthy}')
    st.markdown(scale_html(bmi), unsafe_allow_html=True)
    st.write('')
    st.caption('BMI is a screening measure, not a medical diagnosis. Adult BMI categories are not intended for '
               'children or teenagers.')
