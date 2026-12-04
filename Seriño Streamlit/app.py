
import streamlit as st
from PIL import Image
from pathlib import Path
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.request import Request, urlopen
from urllib.parse import urlencode
import requests

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Gerald Brandon Angus Seriño",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: #0b1120 !important;
    color: #e2e8f0 !important;
}

[data-testid="stAppViewContainer"] {
    background: #0b1120 !important;
}

[data-testid="stHeader"] {
    background: #0b1120 !important;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 4rem;
    padding-bottom: 3rem;
    max-width: 1150px;
}

.hero {
    background: linear-gradient(135deg, #0f172a, #172554, #334155);
    padding: 65px 30px;
    border-radius: 25px;
    text-align: center;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: white;
}

.hero p {
    color: #cbd5e1;
    font-size: 15px;
}

.section-title {
    color: #172554;
    font-weight: 700;
    font-size: 28px;
    margin-bottom: 15px;
}

.profile-card {
    background: white;
    border-radius: 18px;
    padding: 25px;
    border: 1px solid #e2e8f0;
    margin-bottom: 15px;
}

.info-label {
    color: #64748b;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
}

.info-value {
    color: #172554;
    font-size: 15px;
    font-weight: 600;
}

.timeline {
    border-left: 3px solid #334155;
    padding: 5px 0 5px 22px;
    margin: 15px 0;
}

.timeline h4 {
    color: #172554;
    margin-bottom: 5px;
}

.timeline p {
    color: #64748b;
    font-size: 14px;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 12px;
    padding: 25px 0;
}

.stButton > button {
    border-radius: 12px;
    font-weight: 600;
    min-height: 45px;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #162338, #1e293b);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #334155;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

div[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

div[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

/* ==========================================
   PREMIUM SIDEBAR DESIGN
========================================== */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #0b1120 0%,
        #14264a 55%,
        #1e3a5f 100%
    );
    border-right: 2px solid #2563eb;
}

/* Sidebar content spacing */

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

/* Sidebar title */

section[data-testid="stSidebar"] h1 {
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 0.5px;
}

/* Sidebar caption */

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #38bdf8;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

/* Sidebar divider */

section[data-testid="stSidebar"] hr {
    border-color: rgba(56, 189, 248, 0.3);
    margin: 18px 0;
}

/* Navigation buttons */

section[data-testid="stSidebar"] .stButton > button {
    background: rgba(255, 255, 255, 0.07);
    color: #e2e8f0;
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 12px;
    padding: 12px 15px;
    font-size: 14px;
    font-weight: 600;
    text-align: left;
    transition: all 0.25s ease;
    box-shadow: 0 3px 8px rgba(0, 0, 0, 0.15);
}

/* Navigation hover */

section[data-testid="stSidebar"] .stButton > button:hover {
    background: linear-gradient(
        90deg,
        #1d4ed8,
        #2563eb
    );
    color: white;
    border: 1px solid #38bdf8;
    transform: translateX(5px);
    box-shadow: 0 4px 15px rgba(37, 99, 235, 0.3);
}

/* Button focus */

section[data-testid="stSidebar"] .stButton > button:focus {
    color: white;
    border: 1px solid #38bdf8;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.25);
}

/* Logout button */

section[data-testid="stSidebar"] .stButton:last-of-type > button {
    background: rgba(220, 38, 38, 0.12);
    border: 1px solid rgba(248, 113, 113, 0.35);
    color: #fca5a5;
}

section[data-testid="stSidebar"] .stButton:last-of-type > button:hover {
    background: #dc2626;
    color: white;
    border-color: #f87171;
}

/* ==========================================
   FIX INVISIBLE TEXT
========================================== */

.stApp p,
.stApp span,
.stApp label,
.stApp li {
    color: #334155;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #172554;
}

[data-testid="stMarkdownContainer"] p {
    color: #334155;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] .stButton > button p {
    color: #ffffff !important;
}

[data-testid="stMetricLabel"] {
    color: #64748b !important;
}

[data-testid="stMetricValue"] {
    color: #172554 !important;
}

/* ==========================================
   WELCOME SCREEN TEXT VISIBILITY FIX
========================================== */

/* Hero section */
.hero {
    background: linear-gradient(
        135deg,
        #0f172a,
        #172554,
        #334155
    );
    color: #ffffff !important;
}

/* Hero headings */
.hero h1,
.hero h2,
.hero h3 {
    color: #ffffff !important;
}

/* Hero paragraphs */
.hero p {
    color: #cbd5e1 !important;
}

/* Get Started button */
.stButton > button {
    background: linear-gradient(
        90deg,
        #1d4ed8,
        #2563eb
    ) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 50px;
}

/* Button text */
.stButton > button p,
.stButton > button span {
    color: #ffffff !important;
}

/* Button hover effect */
.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #2563eb,
        #3b82f6
    ) !important;
    color: #ffffff !important;
    box-shadow: 0 5px 15px rgba(37, 99, 235, 0.3);
}

/* ==========================================
   FINAL HERO HEADING VISIBILITY FIX
========================================== */

/* WELCOME heading */
.hero h1 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-size: 42px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
    text-shadow: 0 3px 8px rgba(0, 0, 0, 0.45) !important;
}

/* Gerald Brandon Angus Seriño */
.hero h2 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    font-size: 34px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
    text-shadow: 0 3px 8px rgba(0, 0, 0, 0.45) !important;
}

/* Hero descriptions */
.hero p {
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
    opacity: 1 !important;
}

/* ===== COMPLETE DARK THEME ===== */

html, body, [class*="css"] {
    color: #e2e8f0;
}

.stApp {
    background-color: #0b1120 !important;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #ffffff !important;
}

/* Paragraphs and normal text */
.stApp p {
    color: #cbd5e1;
}

/* Hero section */
.hero {
    background: linear-gradient(135deg, #0f172a, #172554, #334155) !important;
    border: 1px solid #334e75;
}

.hero h1,
.hero h2 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

.hero p {
    color: #e2e8f0 !important;
}

/* Dashboard metric cards */
[data-testid="stMetric"] {
    background: #162338 !important;
    border: 1px solid #334155 !important;
    border-radius: 16px !important;
    padding: 20px !important;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

/* Dark containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #162338 !important;
    border-color: #334155 !important;
}

/* Subheaders */
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #ffffff !important;
}

/* Horizontal divider */
hr {
    border-color: #334155 !important;
}

/* Footer */
.footer {
    color: #94a3b8 !important;
}

/* ==========================================
   HOME PAGE HEADING VISIBILITY
========================================== */

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
    opacity: 1 !important;
}

/* Streamlit subheaders */
.stApp [data-testid="stHeader"] {
    color: #ffffff !important;
}

/* Markdown headings */
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Body text */
.stApp p,
.stApp label {
    color: #cbd5e1 !important;
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #38bdf8 !important;
}

/* Info messages */
[data-testid="stAlert"] p {
    color: #ffffff !important;
}

/* DARK PROFILE AND EDUCATION CARDS */

.dark-card {
    background: #162338;
    border: 1px solid #334e75;
    border-left: 5px solid #38bdf8;
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 18px;
}

.dark-card h2,
.dark-card h3 {
    color: #ffffff !important;
}

.dark-card p {
    color: #cbd5e1 !important;
}

/* FIXED LIVE DATE AND TIME */

.live-clock {
    float: right;
    clear: both;

    width: fit-content;
    margin: 12px 0 20px 15px;
    padding: 10px 16px;

    background: linear-gradient(135deg, #142b4a, #1e4975);
    border: 1px solid rgba(56, 189, 248, 0.35);
    border-radius: 12px;

    box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    font-family: 'Poppins', sans-serif;
    text-align: right;
}

.live-clock .time {
    font-size: 20px;
    font-weight: 700;
    color: #38bdf8;
}

.live-clock .date {
    font-size: 10px;
    color: #ffffff;
}

.live-clock .timezone {
    font-size: 9px;
    color: #bae6fd;
}

.live-clock {
    width: fit-content;
    max-width: 230px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# CHESS IMAGE HELPER
# =========================================================

@st.cache_data(ttl=86400)
def get_wikimedia_image(search_term):

    try:
        url = "https://commons.wikimedia.org/w/api.php"

        params = {
            "action": "query",
            "generator": "search",
            "gsrsearch": f"filetype:bitmap {search_term}",
            "gsrnamespace": 6,
            "gsrlimit": 1,
            "prop": "imageinfo",
            "iiprop": "url",
            "iiurlwidth": 900,
            "format": "json"
        }

        response = requests.get(
            url,
            params=params,
            headers={"User-Agent": "TheEngineersHub/1.0"},
            timeout=15
        )

        response.raise_for_status()

        pages = response.json().get("query", {}).get("pages", {})

        for page in pages.values():

            info = page.get("imageinfo", [])

            if info:
                return info[0].get(
                    "thumburl",
                    info[0].get("url")
                )

    except requests.RequestException:
        return None

    return None


def chess_image(search_term, caption=None):

    image_url = get_wikimedia_image(search_term)

    if image_url:
        st.image(
            image_url,
            caption=caption,
            use_container_width=True
        )
    else:
        st.caption("Image currently unavailable.")


# =========================================================
# POKEMON DATA HELPERS
# =========================================================

@st.cache_data(ttl=86400)
def get_pokemon_list():

    response = requests.get(
        "https://pokeapi.co/api/v2/pokemon-species/?limit=2000",
        timeout=20
    )

    response.raise_for_status()

    return response.json()["results"]


@st.cache_data(ttl=86400)
def get_pokemon_details(name):

    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon/{name.lower()}",
        timeout=20
    )

    response.raise_for_status()

    return response.json()


@st.cache_data(ttl=86400)
def get_pokemon_species(name):

    response = requests.get(
        f"https://pokeapi.co/api/v2/pokemon-species/{name.lower()}",
        timeout=20
    )

    response.raise_for_status()

    return response.json()


@st.cache_data(ttl=86400)
def get_evolution_chain(url):

    response = requests.get(url, timeout=20)

    response.raise_for_status()

    return response.json()


def collect_evolutions(chain):

    results = [
        chain["species"]["name"].replace("-", " ").title()
    ]

    for evolution in chain.get("evolves_to", []):
        results.extend(collect_evolutions(evolution))

    return results
    
# ==========================================
# SESSION STATE
# ==========================================

if "started" not in st.session_state:
    st.session_state.started = False

if "page" not in st.session_state:
    st.session_state.page = "Home"

# ==========================================
# PERSONAL INFORMATION
# ==========================================

NAME = "Gerald Brandon Angus Seriño"

EMAIL = "serinogeraldbrandon@gmail.com"
ALT_EMAIL = "sgeraldbrandon@gmail.com"

PHONE = "09976908659"

UNIVERSITY = "North Eastern Mindanao State University"
CAMPUS = "Bislig Campus"
COURSE = "Bachelor of Science in Mechanical Engineering"
YEAR_LEVEL = "Sophomore (2nd Year)"
SECTION = "BSME-2B"


# ==========================================
# WELCOME SCREEN
# ==========================================

def welcome_screen():

    st.markdown("""
    <div class="hero">
        <h1>WELCOME</h1>
        <p>Discover my profile, academic journey, and personal introduction.</p>
        <br>
        <h2>Gerald Brandon Angus Seriño</h2>
        <p>Aspiring Mechanical Engineer | Student | Future Innovator</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        if st.button("🚀 GET STARTED", use_container_width=True):
            st.session_state.started = True
            st.rerun()

    st.markdown("""
    <div class="footer">
        Designed and Developed by Gerald Brandon Angus Seriño<br>
        © 2026 All Rights Reserved
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# NAVIGATION
# ==========================================

def navigation():

    st.sidebar.title("⚙️ The Engineer's Hub")
    st.sidebar.caption("PERSONAL APPLICATION")
    st.sidebar.divider()

    # ==============================
    # PERSONAL PROFILE
    # ==============================
    st.sidebar.markdown("### 👤 PERSONAL PROFILE")

    profile_pages = {
        "🏠 Home": "Home",
        "👨‍💻 About Me": "About Me",
        "🎓 Educational Background": "Educational Background",
        "⚙️ Developer Profile": "Developer Profile"
    }

    for label, page in profile_pages.items():
        if st.sidebar.button(label, use_container_width=True):
            st.session_state.page = page
            st.rerun()

    st.sidebar.divider()

    # ==============================
    # ENGINEERING & UTILITY TOOLS
    # ==============================
    st.sidebar.markdown("### 🛠️ ENGINEERING & UTILITY TOOLS")

    tool_pages = {
        "📏 Unit Converter": "All-in-One Unit Converter",
        "💱 Currency Converter": "Currency Converter",
        "🧮 BMI Calculator": "BMI Calculator"
    }

    for label, page in tool_pages.items():
        if st.sidebar.button(label, use_container_width=True):
            st.session_state.page = page
            st.rerun()

    st.sidebar.divider()
    
    # ==============================
    # PERSONAL INTERESTS
    # ==============================
    st.sidebar.markdown("### 🎮 PERSONAL INTERESTS")

    interest_pages = {
        "♟️ Chess Corner": "Chess Corner",
        "⚡ Pokémon Encyclopedia": "Pokémon Encyclopedia"
    }

    for label, page in interest_pages.items():
        if st.sidebar.button(label, use_container_width=True):
            st.session_state.page = page
            st.rerun()

    st.sidebar.divider()

    # ==============================
    # LOGOUT
    # ==============================
    if st.sidebar.button(
        "↩️ Logout / Welcome Screen",
        use_container_width=True
    ):
        st.session_state.started = False
        st.session_state.page = "Home"
        st.rerun()

# ==========================================
# HOME PAGE
# ==========================================

def home_page():

    # WELCOME BANNER
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #0f172a, #172554, #1e40af);
        padding: 35px;
        border-radius: 20px;
        border: 1px solid #334e75;
    ">
        <h1 style="color: white !important;">
            Hello, Welcome!
        </h1>
        <h3 style="color: #60a5fa !important;">
            Welcome to The Engineer's Hub
        </h3>
        <p style="color: #e2e8f0 !important;">
            Your personal engineering portfolio and digital space.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    # ACADEMIC OVERVIEW
    st.subheader("📊 Academic Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("YEAR LEVEL", "2nd Year")

    with col2:
        st.metric("PROGRAM", "BSME")

    with col3:
        st.metric("SECTION", "BSME-2B")

    st.write("")

    # UNIVERSITY INFORMATION
    st.subheader("🎓 University Information")

    st.info(
        "North Eastern Mindanao State University | Bislig Campus"
    )

    st.write("Bachelor of Science in Mechanical Engineering")

    st.divider()

    # ABOUT APPLICATION
    st.subheader("⚙️ About This Application")

    st.write("""
    This application serves as my personal digital profile,
    showcasing my personal introduction, educational background,
    academic journey, and developer information.

    Explore the different sections using the navigation menu
    and discover more about my interests, experiences, and
    aspirations as an aspiring Mechanical Engineer.
    """)

    st.divider()

    st.caption(
        "ENGINEERING • INNOVATION • CREATIVITY"
    )
    
# ==========================================
# ABOUT ME
# ==========================================

def about_page():

    st.title("👨‍💻 About Me")
    st.caption("GET TO KNOW ME")

    with st.container(border=True):

        st.header(NAME)

        st.markdown("### Aspiring Mechanical Engineer")
        st.caption("Technology Enthusiast | Student Developer")

        st.divider()

        st.subheader("Personal Introduction")

        st.write(
            f"Hello! My name is {NAME}. I am currently a "
            "sophomore student pursuing a Bachelor of Science "
            "in Mechanical Engineering at North Eastern "
            "Mindanao State University (NEMSU) - Bislig Campus."
        )

        st.write(
            "My academic journey includes elementary education, "
            "the Special Program in the Arts (SPA) - Media Arts "
            "section during junior high school, and the Science, "
            "Technology, Engineering, and Mathematics (STEM) "
            "strand during senior high school."
        )

        st.write(
            "I am interested in creativity, technology, engineering, "
            "innovation, and application development. I enjoy "
            "learning new things and exploring ideas that can help "
            "me grow academically and personally."
        )

        st.write(
            "My goal is to continuously improve my knowledge "
            "and abilities while creating meaningful and "
            "practical solutions."
        )

    st.divider()

    st.subheader("My Interests")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("⚙️ Engineering")

    with col2:
        st.info("💻 Technology")

    with col3:
        st.info("💡 Innovation")
    
# ==========================================
# EDUCATIONAL BACKGROUND
# ==========================================

def education_page():

    st.title("🎓 Educational Background")
    st.caption("MY ACADEMIC JOURNEY")

    education = [
        {
            "level": "Elementary Education",
            "school": "Mangagoy Hilltop Elementary School",
            "years": "2013–2019",
            "details": "Elementary Graduate"
        },
        {
            "level": "Junior High School",
            "school": "Tabon Maximino Estrella National High School (TMENHS)",
            "years": "2019–2023",
            "details": "Special Program in the Arts (SPA) – Media Arts"
        },
        {
            "level": "Senior High School",
            "school": "Tabon Maximino Estrella National High School (TMENHS)",
            "years": "2023–2025",
            "details": "Science, Technology, Engineering, and Mathematics (STEM)"
        },
        {
            "level": "College Education",
            "school": "North Eastern Mindanao State University (NEMSU) – Bislig Campus",
            "years": "2025–Present",
            "details": "Bachelor of Science in Mechanical Engineering | Sophomore | BSME-2B"
        }
    ]

    for item in education:

        with st.container(border=True):

            st.caption(item["years"])

            st.subheader(item["level"])

            st.write(item["school"])

            st.info(item["details"])

    st.divider()

    st.success("Learning • Growth • Excellence")

# ==========================================
# DEVELOPER PROFILE
# ==========================================

def developer_page():

    st.markdown(
        '<div class="section-title">Developer Profile</div>',
        unsafe_allow_html=True
    )

    # Profile Picture and Name
    col1, col2 = st.columns([1, 3])

    with col1:
        profile_path = Path(__file__).parent / "profile.jpg"

        if profile_path.exists():
            image = Image.open(profile_path)
            st.image(image, width=180)
        else:
            st.warning("Profile picture not found.")

    with col2:
        st.markdown(
            f"<h2 style='color:#172554;'>{NAME}</h2>",
            unsafe_allow_html=True
        )
        st.caption("Application Owner and Developer")
        st.write("Aspiring Mechanical Engineer | Technology Enthusiast")

    st.divider()

    # Academic Information
    with st.container(border=True):

        st.subheader("Academic Information")

        st.markdown("**UNIVERSITY**")
        st.write(UNIVERSITY)

        st.markdown("**CAMPUS**")
        st.write(CAMPUS)

        st.markdown("**PROGRAM**")
        st.write(COURSE)

        st.markdown("**YEAR LEVEL**")
        st.write(YEAR_LEVEL)

        st.markdown("**SECTION**")
        st.write(SECTION)

    # Contact Information
    st.subheader("Contact Information")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**📧 Primary Email**")
        st.write(EMAIL)

        st.markdown("**📱 Contact Number**")
        st.write(PHONE)

    with col2:
        st.markdown("**📧 Alternative Email**")
        st.write(ALT_EMAIL)
        
# ==========================================
# GLOBAL LIVE DATE AND TIME
# ==========================================

@st.fragment(run_every="1s")
def live_datetime_section():

    now = datetime.now(ZoneInfo("Asia/Manila"))

    st.markdown(f"""
        <div class="live-clock">
            <div class="time">
                {now.strftime("%I:%M:%S %p")}
            </div>
            <div class="date">
                {now.strftime("%A, %B %d, %Y")}
            </div>
            <div class="timezone">
                🌐 Philippine Standard Time (PHT) | UTC+08:00
            </div>
        </div>
    """, unsafe_allow_html=True)
    
# ==========================================================
# ENGINEERING & UTILITY TOOLS
# ==========================================================

# 1. ALL-IN-ONE UNIT CONVERTER

def unit_page():

    st.title("📏 All-in-One Unit Converter")
    st.write("Convert engineering and measurement units.")

    units = {
        "Length": {
            "Meter (m)": 1,
            "Kilometer (km)": 1000,
            "Centimeter (cm)": 0.01,
            "Millimeter (mm)": 0.001,
            "Mile (mi)": 1609.344,
            "Foot (ft)": 0.3048,
            "Inch (in)": 0.0254
        },
        "Mass": {
            "Kilogram (kg)": 1,
            "Gram (g)": 0.001,
            "Milligram (mg)": 0.000001,
            "Pound (lb)": 0.45359237,
            "Ounce (oz)": 0.0283495
        },
        "Area": {
            "Square Meter (m²)": 1,
            "Square Kilometer (km²)": 1000000,
            "Square Centimeter (cm²)": 0.0001,
            "Square Foot (ft²)": 0.092903,
            "Hectare (ha)": 10000,
            "Acre": 4046.856
        },
        "Volume": {
            "Liter (L)": 1,
            "Milliliter (mL)": 0.001,
            "Cubic Meter (m³)": 1000,
            "Cubic Centimeter (cm³)": 0.001,
            "Gallon (US)": 3.78541
        },
        "Speed": {
            "Meter per Second (m/s)": 1,
            "Kilometer per Hour (km/h)": 0.277778,
            "Mile per Hour (mph)": 0.44704,
            "Foot per Second (ft/s)": 0.3048
        },
        "Time": {
            "Second (s)": 1,
            "Minute (min)": 60,
            "Hour (hr)": 3600,
            "Day": 86400
        },
        "Pressure": {
            "Pascal (Pa)": 1,
            "Kilopascal (kPa)": 1000,
            "Megapascal (MPa)": 1000000,
            "Bar": 100000,
            "Atmosphere (atm)": 101325,
            "PSI": 6894.76
        },
        "Energy": {
            "Joule (J)": 1,
            "Kilojoule (kJ)": 1000,
            "Calorie (cal)": 4.184,
            "Kilowatt-hour (kWh)": 3600000
        },
        "Power": {
            "Watt (W)": 1,
            "Kilowatt (kW)": 1000,
            "Horsepower (hp)": 745.7
        }
    }

    category = st.selectbox("Measurement Category", list(units.keys()) + ["Temperature"])

    value = st.number_input("Enter Value", value=1.0)

    if category == "Temperature":
        temp_units = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]

        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox("From", temp_units, key="temp_from")

        with col2:
            target = st.selectbox("To", temp_units, key="temp_to")

        if st.button("🔄 Convert Units", use_container_width=True):

            if source == "Celsius (°C)":
                celsius = value
            elif source == "Fahrenheit (°F)":
                celsius = (value - 32) * 5 / 9
            else:
                celsius = value - 273.15

            if target == "Celsius (°C)":
                result = celsius
            elif target == "Fahrenheit (°F)":
                result = (celsius * 9 / 5) + 32
            else:
                result = celsius + 273.15

            st.success("Conversion Successful!")
            st.metric("Converted Result", f"{result:,.4f}")

    else:
        col1, col2 = st.columns(2)

        with col1:
            source = st.selectbox("From", list(units[category].keys()), key="unit_from")

        with col2:
            target = st.selectbox("To", list(units[category].keys()), index=1, key="unit_to")

        if st.button("🔄 Convert Units", use_container_width=True):

            result = value * units[category][source] / units[category][target]

            st.success("Conversion Successful!")
            st.metric("Converted Result", f"{result:,.6f}")

            st.caption(f"{value} {source} = {result:,.6f} {target}")

# ==========================================================
# 2. CURRENCY CONVERTER
# ==========================================================

@st.cache_data(ttl=3600)
def get_exchange_rate(base, target):

    url = f"https://api.frankfurter.dev/v2/rate/{base}/{target}"

    request = Request(
        url,
        headers={"User-Agent": "EngineersHub/1.0"}
    )

    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    return data["rate"], data["date"]


def currency_page():

    st.title("💱 Currency Converter")
    st.write("Convert currencies using published reference exchange rates.")

    currencies = {
        "Philippine Peso (PHP)": "PHP",
        "US Dollar (USD)": "USD",
        "Euro (EUR)": "EUR",
        "Japanese Yen (JPY)": "JPY",
        "British Pound (GBP)": "GBP",
        "Australian Dollar (AUD)": "AUD",
        "Canadian Dollar (CAD)": "CAD",
        "Singapore Dollar (SGD)": "SGD",
        "Chinese Yuan (CNY)": "CNY",
        "South Korean Won (KRW)": "KRW",
        "Indian Rupee (INR)": "INR",
        "Swiss Franc (CHF)": "CHF",
        "Hong Kong Dollar (HKD)": "HKD",
        "Thai Baht (THB)": "THB",
        "Indonesian Rupiah (IDR)": "IDR"
    }

    col1, col2 = st.columns(2)

    with col1:
        amount = st.number_input("Amount", min_value=0.01, value=100.0)
        source = st.selectbox("From Currency", list(currencies.keys()))

    with col2:
        target = st.selectbox(
            "To Currency",
            list(currencies.keys()),
            index=1
        )

    base = currencies[source]
    destination = currencies[target]

    if st.button("💱 Convert Currency", use_container_width=True):

        if base == destination:
            st.success(f"{amount:,.2f} {destination}")
        else:
            try:
                with st.spinner("Getting exchange rate..."):
                    rate, rate_date = get_exchange_rate(base, destination)

                result = amount * rate

                st.success("Conversion Successful!")
                st.metric("Converted Amount", f"{result:,.2f} {destination}")

                st.write(f"Exchange Rate: 1 {base} = {rate:.6f} {destination}")
                st.caption(f"Reference rate date: {rate_date}")

            except Exception:
                st.error(
                    "Unable to retrieve exchange rates. "
                    "Check your internet connection and try again."
                )

# ==========================================================
# 3. BMI CALCULATOR
# ==========================================================

def bmi_page():

    st.title("🧮 BMI Calculator")
    st.write("Calculate your Body Mass Index.")

    measurement = st.radio(
        "Measurement System",
        ["Metric (kg and cm)", "Imperial (lb and inches)"],
        horizontal=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if measurement == "Metric (kg and cm)":
            weight = st.number_input("Weight (kg)", min_value=1.0, value=60.0)
        else:
            weight = st.number_input("Weight (lb)", min_value=1.0, value=132.0)

    with col2:
        if measurement == "Metric (kg and cm)":
            height = st.number_input("Height (cm)", min_value=1.0, value=165.0)
        else:
            height = st.number_input("Height (inches)", min_value=1.0, value=65.0)

    if st.button("Calculate BMI", use_container_width=True):

        if measurement == "Metric (kg and cm)":
            height_m = height / 100
            bmi = weight / (height_m ** 2)
        else:
            bmi = (weight / (height ** 2)) * 703

        st.subheader("Your BMI Result")
        st.metric("Body Mass Index", f"{bmi:.2f}")

        if bmi < 18.5:
            st.info("Category: Underweight")
        elif bmi < 25:
            st.success("Category: Normal Weight")
        elif bmi < 30:
            st.warning("Category: Overweight")
        else:
            st.error("Category: Obesity")

    st.caption(
        "BMI is a screening measure, not a medical diagnosis. "
        "Adult BMI categories are not intended for children or teenagers."
    )
    
# ==========================================
# PAGE HEADING HELPER
# ==========================================

def page_heading(title, subtitle):

    st.markdown(f"""
        <div class="page-heading">
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
    """, unsafe_allow_html=True)    
# =========================================================
# CHESS CORNER
# =========================================================

def chess_corner_page():

    page_heading(
        "♟️ Chess Corner",
        "Explore the history, rules, pieces, and knowledge of chess"
    )

    st.markdown("""
    <div class="hero">
        <h1>THE WORLD OF CHESS</h1>
        <p>Discover the history, principles, and knowledge behind chess.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("♟️ What is Chess?")

    col1, col2 = st.columns([1.4, 1])

    with col1:
        st.write("""
        Chess is a two-player strategy board game played on an
        8 × 8 board consisting of 64 squares.

        Each player begins with 16 pieces. The objective is to
        checkmate the opponent's king.

        Chess develops logical thinking, patience, planning,
        concentration, and problem-solving skills.
        """)

    with col2:
        chess_image("wooden chess board chess pieces", "A traditional chess set")

    st.divider()

    st.subheader("📜 History of Chess")

    chess_image("historical chess game medieval chess", "Historical chess")

    st.write("""
    Chess originated from an ancient Indian strategy game called
    Chaturanga, which developed around the 6th century.

    It spread through Persia and the Islamic world before reaching
    Europe. Over time, its rules developed into the modern game.
    """)

    st.divider()

    st.subheader("♜ The Six Chess Pieces")

    pieces = [
        ("♔", "King", "The most important piece. Protect it from checkmate."),
        ("♕", "Queen", "Moves horizontally, vertically, and diagonally."),
        ("♖", "Rook", "Moves horizontally and vertically."),
        ("♗", "Bishop", "Moves diagonally."),
        ("♘", "Knight", "Moves in an L-shaped pattern and jumps over pieces."),
        ("♙", "Pawn", "Moves forward and captures diagonally.")
    ]

    for i in range(0, 6, 3):
        cols = st.columns(3)

        for col, piece in zip(cols, pieces[i:i + 3]):
            with col:
                with st.container(border=True):
                    st.markdown(
                        f"<h1 style='text-align:center;'>{piece[0]}</h1>",
                        unsafe_allow_html=True
                    )
                    st.markdown(f"**{piece[1]}**")
                    st.caption(piece[2])

    chess_image("chess pieces king queen rook bishop knight pawn")

    st.divider()

    st.subheader("📖 Basic Chess Rules")

    rules = {
        "Check": "The king is under attack.",
        "Checkmate": "The king is under attack and cannot escape.",
        "Stalemate": "A player has no legal moves but is not in check.",
        "Castling": "A special move involving the king and rook.",
        "En Passant": "A special pawn capture.",
        "Promotion": "A pawn reaching the opposite end can become a queen, rook, bishop, or knight."
    }

    for rule, explanation in rules.items():
        with st.expander(rule):
            st.write(explanation)

    st.divider()

    st.subheader("📚 Famous Chess Openings")

    openings = {
        "Italian Game": (
            "1. e4 e5 2. Nf3 Nc6 3. Bc4",
            "Develops pieces and targets the center."
        ),
        "Ruy Lopez": (
            "1. e4 e5 2. Nf3 Nc6 3. Bb5",
            "A classical opening that pressures Black's position."
        ),
        "Sicilian Defense": (
            "1. e4 c5",
            "A popular response to White's king pawn opening."
        ),
        "Queen's Gambit": (
            "1. d4 d5 2. c4",
            "An opening that offers a pawn to influence the center."
        ),
        "French Defense": (
            "1. e4 e6",
            "A defensive opening that challenges the center."
        )
    }

    for name, (moves, description) in openings.items():
        with st.expander(name):
            st.code(moves)
            st.write(description)

    st.divider()

    st.subheader("🧠 Chess Tactics")

    tactics = {
        "Fork": "One piece attacks two or more enemy pieces.",
        "Pin": "A piece cannot move without exposing a more valuable piece.",
        "Skewer": "An attack forces a valuable piece to move, exposing another.",
        "Discovered Attack": "Moving one piece reveals an attack from another.",
        "Double Check": "Two pieces attack the king simultaneously.",
        "Sacrifice": "Giving up material to gain another advantage."
    }

    chess_image("chess tactical position chess board", "Chess tactics")

    for name, description in tactics.items():
        with st.expander(name):
            st.write(description)

    st.divider()

    st.subheader("🏁 Three Phases of Chess")

    phases = [
        ("Opening", "Develop pieces, control the center, and protect the king."),
        ("Middlegame", "Create plans and look for tactical opportunities."),
        ("Endgame", "Use remaining pieces and pawns to pursue victory.")
    ]

    cols = st.columns(3)

    for col, (name, description) in zip(cols, phases):
        with col:
            with st.container(border=True):
                st.markdown(f"**{name}**")
                st.write(description)

    st.divider()

    st.subheader("🏆 Famous Chess Players")

    players = [
        "Magnus Carlsen",
        "Garry Kasparov",
        "Viswanathan Anand",
        "Judit Polgar",
        "Bobby Fischer"
    ]

    for player in players:
        with st.expander(player):
            chess_image(
                f"{player} chess player portrait",
                player
            )

    st.divider()

    st.subheader("📘 Chess Terminology")

    terms = {
        "Blunder": "A serious mistake.",
        "Gambit": "Offering material for another advantage.",
        "Tempo": "A unit of time represented by one move.",
        "Material": "The total value of pieces and pawns.",
        "Zugzwang": "A situation where any legal move worsens a player's position.",
        "Endgame": "The final phase of a chess game."
    }

    for term, meaning in terms.items():
        with st.expander(term):
            st.write(meaning)

    st.divider()

    st.subheader("🔗 Further Reading")

    st.markdown("""
    - [FIDE – International Chess Federation](https://www.fide.com/)
    - [History of Chess](https://en.wikipedia.org/wiki/History_of_chess)
    - [Chess](https://en.wikipedia.org/wiki/Chess)
    - [Wikimedia Commons – Chess](https://commons.wikimedia.org/wiki/Category:Chess)
    """)
    
# =========================================================
# POKEMON ENCYCLOPEDIA
# =========================================================

def pokemon_encyclopedia_page():

    page_heading(
        "⚡ Pokémon Encyclopedia",
        "Explore Pokémon species, characteristics, and evolutions"
    )

    st.markdown("""
    <div class="hero">
        <h1>WELCOME TO THE POKÉDEX</h1>
        <p>
            Discover Pokémon from different generations.
            Explore their types, abilities, characteristics,
            and evolutionary families.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "Search using a Pokémon name or National Pokédex number."
    )

    st.subheader("🔎 Search Pokémon")

    try:
        pokemon_list = get_pokemon_list()

        search = st.text_input(
            "Enter Pokémon name or Pokédex number",
            placeholder="Example: Pikachu or 25"
        ).strip().lower()

        if search:

            selected_name = None

            if search.isdigit():

                number = int(search)

                if 1 <= number <= len(pokemon_list):
                    selected_name = pokemon_list[number - 1]["name"]

            else:

                matches = [
                    item["name"]
                    for item in pokemon_list
                    if search in item["name"]
                ]

                if search in matches:
                    selected_name = search

                elif len(matches) == 1:
                    selected_name = matches[0]

                elif matches:
                    selected_name = st.selectbox(
                        "Choose a Pokémon",
                        matches[:30],
                        format_func=lambda x: x.replace("-", " ").title()
                    )

            if selected_name:

                pokemon = get_pokemon_details(selected_name)
                species = get_pokemon_species(selected_name)

                st.divider()

                st.subheader(
                    f"#{pokemon['id']:04d} — "
                    f"{selected_name.replace('-', ' ').title()}"
                )

                col1, col2 = st.columns(2)

                with col1:

                    artwork = (
                        pokemon.get("sprites", {})
                        .get("other", {})
                        .get("official-artwork", {})
                        .get("front_default")
                    )

                    if artwork:
                        st.image(
                            artwork,
                            use_container_width=True
                        )
                    else:
                        st.info("Artwork unavailable.")

                with col2:

                    st.markdown("### Basic Information")

                    st.write(f"**Pokédex Number:** #{pokemon['id']:04d}")

                    st.write(
                        f"**Height:** {pokemon['height'] / 10:.1f} m"
                    )

                    st.write(
                        f"**Weight:** {pokemon['weight'] / 10:.1f} kg"
                    )

                    types = [
                        item["type"]["name"].title()
                        for item in pokemon["types"]
                    ]

                    st.write("**Type:** " + " / ".join(types))

                    generation = species["generation"]["name"]

                    st.write(
                        "**Generation:** " +
                        generation.replace("-", " ").title()
                    )

                st.divider()

                st.subheader("📖 Pokédex Description")

                descriptions = [
                    entry["flavor_text"]
                    .replace("\n", " ")
                    .replace("\f", " ")
                    for entry in species.get("flavor_text_entries", [])
                    if entry["language"]["name"] == "en"
                ]

                if descriptions:
                    st.write(descriptions[0])
                else:
                    st.write("No description available.")

                st.divider()

                st.subheader("✨ Abilities")

                abilities = pokemon.get("abilities", [])

                cols = st.columns(min(len(abilities), 3) or 1)

                for i, ability in enumerate(abilities):

                    with cols[i % len(cols)]:

                        with st.container(border=True):

                            name = (
                                ability["ability"]["name"]
                                .replace("-", " ")
                                .title()
                            )

                            st.markdown(f"**{name}**")

                            st.caption(
                                "Hidden Ability"
                                if ability["is_hidden"]
                                else "Regular Ability"
                            )

                st.divider()

                st.subheader("🔄 Evolution Family")

                evolution_url = species.get(
                    "evolution_chain", {}
                ).get("url")

                if evolution_url:

                    evolution_data = get_evolution_chain(evolution_url)

                    evolution_names = collect_evolutions(
                        evolution_data["chain"]
                    )

                    cols = st.columns(
                        min(len(evolution_names), 3)
                    )

                    for i, name in enumerate(evolution_names):

                        with cols[i % len(cols)]:

                            with st.container(border=True):
                                st.markdown(f"**{name}**")

                else:
                    st.write("Evolution information unavailable.")

                st.divider()

                st.subheader("🌿 Additional Information")

                col1, col2 = st.columns(2)

                with col1:

                    habitat = species.get("habitat")

                    st.markdown("**Habitat**")

                    st.write(
                        habitat["name"].replace("-", " ").title()
                        if habitat else "Unknown"
                    )

                with col2:

                    color = species.get("color")

                    st.markdown("**Pokémon Color**")

                    st.write(
                        color["name"].title()
                        if color else "Unknown"
                    )

                st.divider()

                st.subheader("📊 Base Statistics")

                st.caption(
                    "General species statistics, not competitive rankings."
                )

                for stat in pokemon["stats"]:

                    stat_name = (
                        stat["stat"]["name"]
                        .replace("-", " ")
                        .title()
                    )

                    stat_value = stat["base_stat"]

                    st.write(f"**{stat_name}: {stat_value}**")

                    st.progress(min(stat_value / 255, 1.0))

            else:

                st.warning(
                    "Pokémon not found. Check the spelling or number."
                )

    except requests.RequestException:

        st.error(
            "Unable to retrieve Pokémon information. "
            "Check your internet connection."
        )

    except (KeyError, ValueError, IndexError):

        st.error("Unable to display this Pokémon's information.")

    st.divider()

    st.caption(
        "Pokémon data provided by PokéAPI. Pokémon and related "
        "names are trademarks of their respective owners."
    )
    
# ==========================================
# MAIN APPLICATION
# ==========================================

# ALWAYS VISIBLE LIVE DATE AND TIME
live_datetime_section()

if not st.session_state.started:

    welcome_screen()

else:

    navigation()

    if st.session_state.page == "Home":
        home_page()

    elif st.session_state.page == "About Me":
        about_page()

    elif st.session_state.page == "Educational Background":
        education_page()

    elif st.session_state.page == "Developer Profile":
        developer_page()
        
    elif st.session_state.page == "All-in-One Unit Converter":
        unit_page()

    elif st.session_state.page == "Currency Converter":
        currency_page()

    elif st.session_state.page == "BMI Calculator":
        bmi_page()
        
    elif st.session_state.page == "Chess Corner":
        chess_corner_page()

    elif st.session_state.page == "Pokémon Encyclopedia":
        pokemon_encyclopedia_page()
        
    st.markdown("""
    <div class="footer">
        Developed by Gerald Brandon Angus Seriño<br>
        © 2026 All Rights Reserved
    </div>
    """, unsafe_allow_html=True)
