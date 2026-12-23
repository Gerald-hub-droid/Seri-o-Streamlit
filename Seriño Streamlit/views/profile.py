"""Profile: all personal information lives here (and only here)."""

import html
from pathlib import Path

import streamlit as st
from PIL import Image

from core import profile_data as p
from core.auth import perform_logout
from core.ui import key_value_rows, setup_page


# ============================================================
# PATH CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent.parent


# ============================================================
# PAGE SETUP
# ============================================================

setup_page(
    'profile',
    'Profile',
    'About the developer behind The Engineer\'s Hub.',
    '👤',
)


# ============================================================
# PROFILE IMAGE STYLING
# ============================================================

st.markdown(
    """
    <style>
        [data-testid="stImage"] img {
            border-radius: 18px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# PROFILE LAYOUT
# ============================================================

left, right = st.columns(
    [1, 2.4],
    gap='large',
)


# ============================================================
# LEFT COLUMN: PERSONAL PROFILE
# ============================================================

with left:

    with st.container(border=True):

        photo = next(
            (
                path
                for path in (
                    ROOT / 'profile.jpg',
                    Path('profile.jpg'),
                )
                if path.exists()
            ),
            None,
        )

        if photo:

            st.image(
                Image.open(photo),
                width='stretch',
            )

        else:

            st.markdown(
                f'<div class="avatar">{html.escape(p.INITIALS)}</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            f"<h3 style='text-align:center;margin:6px 0 0'>"
            f"{html.escape(p.NAME)}</h3>",
            unsafe_allow_html=True,
        )

        st.markdown(
            f"<p style='text-align:center;color:#94a3b8;margin:2px 0 14px'>"
            f"{html.escape(p.ROLE)}</p>",
            unsafe_allow_html=True,
        )

        key_value_rows([
            ('University', 'NEMSU'),
            ('Campus', p.CAMPUS),
            ('Program', 'BSME'),
            ('Year', '2nd Year'),
            ('Section', p.SECTION),
        ])

        st.write('')

        st.link_button(
            '✉️  Email me',
            f'mailto:{p.EMAIL}',
            type='primary',
            width='stretch',
        )


# ============================================================
# RIGHT COLUMN: PROFILE INFORMATION TABS
# ============================================================

with right:

    about, education, academic, contact, this_app = st.tabs(
        [
            '👋 About',
            '🎓 Education',
            '🏫 Academic',
            '📬 Contact',
            '🛠️ This App',
        ]
    )


    # ========================================================
    # ABOUT TAB
    # ========================================================

    with about:

        st.subheader('Personal Introduction')

        st.caption(p.TAGLINE)

        for paragraph in p.ABOUT_PARAGRAPHS:
            st.write(paragraph)

        st.markdown('#### Interests')

        st.markdown(
            ''.join(
                f'<span class="pill">{html.escape(i)}</span>'
                for i in p.INTERESTS
            ),
            unsafe_allow_html=True,
        )


    # ========================================================
    # EDUCATION TAB
    # ========================================================

    with education:

        st.subheader('Academic Journey')

        items = ''.join(
            '<div class="tl-item">'
            f'<div class="tl-years">{html.escape(e["years"])}</div>'
            f'<div class="tl-title">{html.escape(e["level"])}</div>'
            f'<div class="tl-school">{html.escape(e["school"])}</div>'
            f'<div class="tl-detail">{html.escape(e["details"])}</div>'
            '</div>'
            for e in p.EDUCATION
        )

        st.markdown(
            f'<div class="timeline">{items}</div>',
            unsafe_allow_html=True,
        )

        st.success('Learning • Growth • Excellence')


    # ========================================================
    # ACADEMIC TAB
    # ========================================================

    with academic:

        st.subheader('Academic Information')

        with st.container(border=True):

            key_value_rows([
                ('University', p.UNIVERSITY),
                ('Campus', p.CAMPUS),
                ('Program', p.COURSE),
                ('Year level', p.YEAR_LEVEL),
                ('Section', p.SECTION),
            ])


    # ========================================================
    # CONTACT TAB
    # ========================================================

    with contact:

        st.subheader('Contact Information')

        c1, c2 = st.columns(2)

        with c1:

            st.markdown('**📧 Primary email**')

            st.code(
                p.EMAIL,
                language=None,
            )

            st.markdown('**📱 Contact number**')

            st.code(
                p.PHONE,
                language=None,
            )

        with c2:

            st.markdown('**📧 Alternative email**')

            st.code(
                p.ALT_EMAIL,
                language=None,
            )

        st.caption(
            'Tap the copy icon on any field to copy it.'
        )


    # ========================================================
    # THIS APP TAB
    # ========================================================

    with this_app:

        st.subheader("About The Engineer's Hub")

        st.write(
            'A personal engineering toolbox and portfolio: converters and a BMI calculator for everyday work, '
            'a chess corner, a Pokédex, and a built-in site assistant that can open pages, run quick '
            'conversions and look things up.'
        )

        st.markdown('#### Built with')

        st.markdown(
            ''.join(
                f'<span class="pill">{html.escape(t)}</span>'
                for t in [
                    'Python',
                    'Streamlit',
                    'Pandas',
                    'PokéAPI',
                    'Frankfurter API',
                ]
            ),
            unsafe_allow_html=True,
        )

        st.write('')

        st.caption(
            f'© 2026 {p.NAME}. All rights reserved.'
        )


# ============================================================
# ACCOUNT AND SESSION
# ============================================================

st.divider()

with st.container(border=True):

    left_acct, right_acct = st.columns(
        [3, 1],
        vertical_alignment='center',
    )

    with left_acct:

        st.subheader('Account & Session')

        st.caption(
            'End your current session on this device and return to the welcome screen.'
        )

    with right_acct:

        if st.button(
            '↪ Log Out',
            key='profile_logout_button',
            width='stretch',
        ):

            perform_logout()
