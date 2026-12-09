
import streamlit as st
from PIL import Image
from pathlib import Path
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.request import Request, urlopen
from urllib.parse import urlencode
import requests
import html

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
    "🧮 BMI Calculator": "BMI Calculator",
    "🤖 NEXUS AI": "NEXUS AI",
    "🧮 Scientific Calculator": "Scientific Calculator",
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

    # =========================================================
    # CHESS OPENINGS
    # =========================================================

    st.subheader("♟️ Chess Openings")

    st.write(
        "Chess openings are the first moves of a chess game. "
        "They help players control the center, develop their pieces, "
        "protect their king, and prepare for the middle game."
    )

    st.info(
        "Explore popular chess openings below, including "
        "their starting moves, descriptions, and board positions."
    )

    # =========================================================
    # OPEN GAMES
    # =========================================================

    st.markdown("## 1. Open Games")
    st.caption("Open Games begin with 1. e4 e5.")

    open_games = [
        (
            "Italian Game",
            "1. e4 e5 2. Nf3 Nc6 3. Bc4",
            "White develops the bishop toward the center and "
            "targets Black's vulnerable f7 square.",
            "Italian Game chess opening position diagram"
        ),
        (
            "Ruy Lopez",
            "1. e4 e5 2. Nf3 Nc6 3. Bb5",
            "White attacks the knight defending Black's e5 pawn "
            "and builds long-term central pressure.",
            "Ruy Lopez chess opening position diagram"
        ),
        (
            "Scotch Game",
            "1. e4 e5 2. Nf3 Nc6 3. d4",
            "White immediately challenges the center and opens "
            "the position for active piece development.",
            "Scotch Game chess opening position diagram"
        ),
        (
            "Four Knights Game",
            "1. e4 e5 2. Nf3 Nc6 3. Nc3 Nf6",
            "Both players develop their knights early and "
            "fight for control of the center.",
            "Four Knights Game chess opening position diagram"
        ),
        (
            "King's Gambit",
            "1. e4 e5 2. f4",
            "White offers a pawn to gain space and open attacking "
            "lines toward the Black king.",
            "Kings Gambit chess opening position diagram"
        ),
        (
            "Vienna Game",
            "1. e4 e5 2. Nc3",
            "White develops the knight and prepares flexible "
            "central and attacking plans.",
            "Vienna Game chess opening position diagram"
        ),
        (
            "Petrov's Defense",
            "1. e4 e5 2. Nf3 Nf6",
            "Black responds symmetrically by attacking White's "
            "e4 pawn with the knight.",
            "Petrov Defense chess opening position diagram"
        ),
        (
            "Philidor Defense",
            "1. e4 e5 2. Nf3 d6",
            "Black supports the e5 pawn with d6 and builds "
            "a solid but somewhat passive position.",
            "Philidor Defense chess opening position diagram"
        )
    ]

    for i in range(0, len(open_games), 2):

        col1, col2 = st.columns(2)

        for col, opening in zip(
            [col1, col2],
            open_games[i:i + 2]
        ):

            with col:

                name, moves, description, image = opening

                with st.container(border=True):

                    st.markdown(f"### {name}")

                    st.markdown(f"**Starting Moves:** `{moves}`")

                    st.write(description)

    # =========================================================
    # SEMI-OPEN GAMES
    # =========================================================

    st.markdown("## 2. Semi-Open Games")
    st.caption(
        "Semi-Open Games begin with 1. e4, but Black replies "
        "with a move other than 1...e5."
    )

    semi_open_games = [
        (
            "Sicilian Defense",
            "1. e4 c5",
            "Black challenges White's control of the center "
            "from the side and creates an unbalanced position.",
            "Sicilian Defense chess opening position diagram"
        ),
        (
            "French Defense",
            "1. e4 e6",
            "Black prepares to challenge the center with ...d5 "
            "and creates a solid pawn structure.",
            "French Defense chess opening position diagram"
        ),
        (
            "Caro-Kann Defense",
            "1. e4 c6",
            "Black prepares ...d5 while maintaining a solid "
            "pawn structure.",
            "Caro Kann Defense chess opening position diagram"
        ),
        (
            "Pirc Defense",
            "1. e4 d6",
            "Black allows White to build a central pawn center "
            "before challenging it with pieces and pawns.",
            "Pirc Defense chess opening position diagram"
        ),
        (
            "Modern Defense",
            "1. e4 g6",
            "Black develops the bishop through a fianchetto "
            "and controls the center from a distance.",
            "Modern Defense chess opening position diagram"
        ),
        (
            "Scandinavian Defense",
            "1. e4 d5",
            "Black immediately challenges White's central pawn "
            "with a direct pawn attack.",
            "Scandinavian Defense chess opening position diagram"
        ),
        (
            "Alekhine's Defense",
            "1. e4 Nf6",
            "Black attacks White's e4 pawn with the knight "
            "and invites White to advance.",
            "Alekhine Defense chess opening position diagram"
        ),
        (
            "Nimzowitsch Defense",
            "1. e4 Nc6",
            "Black develops the knight early and places pressure "
            "on White's central pawns.",
            "Nimzowitsch Defense chess opening position diagram"
        )
    ]

    for i in range(0, len(semi_open_games), 2):

        col1, col2 = st.columns(2)

        for col, opening in zip(
            [col1, col2],
            semi_open_games[i:i + 2]
        ):

            with col:

                name, moves, description, image = opening

                with st.container(border=True):

                    st.markdown(f"### {name}")

                    st.markdown(f"**Starting Moves:** `{moves}`")

                    st.write(description)

    # =========================================================
    # CLOSED GAMES
    # =========================================================

    st.markdown("## 3. Closed Games")
    st.caption(
        "Closed Games commonly begin with 1. d4 d5."
    )

    closed_games = [
        (
            "Queen's Gambit",
            "1. d4 d5 2. c4",
            "White offers the c-pawn to challenge Black's "
            "central pawn and gain central control.",
            "Queens Gambit chess opening position diagram"
        ),
        (
            "Slav Defense",
            "1. d4 d5 2. c4 c6",
            "Black supports the d5 pawn with c6 and maintains "
            "a solid central structure.",
            "Slav Defense chess opening position diagram"
        ),
        (
            "Queen's Gambit Declined",
            "1. d4 d5 2. c4 e6",
            "Black refuses the gambit pawn and strengthens "
            "the center with e6.",
            "Queens Gambit Declined chess opening position diagram"
        ),
        (
            "London System",
            "1. d4 d5 2. Bf4",
            "White develops the dark-squared bishop early "
            "and builds a dependable setup.",
            "London System chess opening position diagram"
        ),
        (
            "Colle System",
            "1. d4 d5 2. Nf3 Nf6 3. e3",
            "White develops solidly and prepares a central "
            "pawn advance with e4.",
            "Colle System chess opening position diagram"
        ),
        (
            "Trompowsky Attack",
            "1. d4 Nf6 2. Bg5",
            "White pins or pressures Black's knight and "
            "creates an early imbalance.",
            "Trompowsky Attack chess opening position diagram"
        )
    ]

    for i in range(0, len(closed_games), 2):

        col1, col2 = st.columns(2)

        for col, opening in zip(
            [col1, col2],
            closed_games[i:i + 2]
        ):

            with col:

                name, moves, description, image = opening

                with st.container(border=True):

                    st.markdown(f"### {name}")

                    st.markdown(f"**Starting Moves:** `{moves}`")

                    st.write(description)

    # =========================================================
    # INDIAN DEFENSES
    # =========================================================

    st.markdown("## 4. Indian Defenses")
    st.caption(
        "Indian Defenses usually begin with 1. d4 Nf6."
    )

    indian_defenses = [
        (
            "King's Indian Defense",
            "1. d4 Nf6 2. c4 g6 3. Nc3 Bg7",
            "Black develops the bishop on g7 and prepares "
            "to challenge White's center.",
            "Kings Indian Defense chess opening position diagram"
        ),
        (
            "Queen's Indian Defense",
            "1. d4 Nf6 2. c4 e6 3. Nf3 b6",
            "Black develops the bishop to b7 and controls "
            "important central squares.",
            "Queens Indian Defense chess opening position diagram"
        ),
        (
            "Nimzo-Indian Defense",
            "1. d4 Nf6 2. c4 e6 3. Nc3 Bb4",
            "Black pins the knight on c3 and places pressure "
            "on White's central structure.",
            "Nimzo Indian Defense chess opening position diagram"
        ),
        (
            "Grünfeld Defense",
            "1. d4 Nf6 2. c4 g6 3. Nc3 d5",
            "Black allows White to occupy the center and then "
            "attacks it with pieces and pawns.",
            "Grunfeld Defense chess opening position diagram"
        ),
        (
            "Benoni Defense",
            "1. d4 Nf6 2. c4 c5 3. d5",
            "Black creates an unbalanced pawn structure "
            "and looks for active counterplay.",
            "Benoni Defense chess opening position diagram"
        ),
        (
            "Benko Gambit",
            "1. d4 Nf6 2. c4 c5 3. d5 b5",
            "Black offers a pawn to gain active queenside "
            "pressure and open files.",
            "Benko Gambit chess opening position diagram"
        )
    ]

    for i in range(0, len(indian_defenses), 2):

        col1, col2 = st.columns(2)

        for col, opening in zip(
            [col1, col2],
            indian_defenses[i:i + 2]
        ):

            with col:

                name, moves, description, image = opening

                with st.container(border=True):

                    st.markdown(f"### {name}")

                    st.markdown(f"**Starting Moves:** `{moves}`")

                    st.write(description)

    # =========================================================
    # FLANK OPENINGS
    # =========================================================

    st.markdown("## 5. Flank Openings")
    st.caption(
        "Flank openings begin with a pawn or knight move "
        "other than the usual 1. e4 or 1. d4."
    )

    flank_openings = [
        (
            "English Opening",
            "1. c4",
            "White controls the d5 square and develops "
            "a flexible queenside-oriented setup.",
            "English Opening chess opening position diagram"
        ),
        (
            "Réti Opening",
            "1. Nf3 d5 2. c4",
            "White uses flexible development and pressures "
            "the center from the sides.",
            "Reti Opening chess opening position diagram"
        ),
        (
            "Bird's Opening",
            "1. f4",
            "White controls the e5 square and may prepare "
            "an attacking setup on the kingside.",
            "Birds Opening chess opening position diagram"
        ),
        (
            "Larsen's Opening",
            "1. b3",
            "White prepares to develop the bishop to b2 "
            "and control long diagonals.",
            "Larsen Opening chess opening position diagram"
        ),
        (
            "Réti King's Indian Attack",
            "1. Nf3 d5 2. g3",
            "White prepares a kingside fianchetto and "
            "a flexible central setup.",
            "Kings Indian Attack chess opening position diagram"
        ),
        (
            "Polish Opening",
            "1. b4",
            "White immediately expands on the queenside "
            "and prepares to develop the bishop.",
            "Polish Opening chess opening position diagram"
        )
    ]

    for i in range(0, len(flank_openings), 2):

        col1, col2 = st.columns(2)

        for col, opening in zip(
            [col1, col2],
            flank_openings[i:i + 2]
        ):

            with col:

                name, moves, description, image = opening

                with st.container(border=True):

                    st.markdown(f"### {name}")

                    st.markdown(f"**Starting Moves:** `{moves}`")

                    st.write(description)

    st.divider()

    # =========================================================
    # COMPLETE CHESS TACTICS ENCYCLOPEDIA
    # =========================================================

    st.subheader("🧠 Chess Tactics Encyclopedia")

    st.write(
        "Explore common and advanced chess tactics. "
        "Each tactic includes an illustration, explanation, "
        "and a practical example."
    )

    tactics = [

        # BASIC TACTICS
        (
            "1. Fork",
            "Chess fork tactic diagram",
            "One piece attacks two or more enemy pieces "
            "at the same time.",
            "A knight attacks the enemy king and queen simultaneously.",
            "Basic Tactics"
        ),
        (
            "2. Pin",
            "Chess pin tactic diagram",
            "A piece cannot safely move because doing so "
            "would expose a more valuable piece behind it.",
            "A bishop pins a knight against the enemy king.",
            "Basic Tactics"
        ),
        (
            "3. Skewer",
            "Chess skewer tactic diagram",
            "A valuable piece is attacked first. When it moves, "
            "a less valuable piece behind it becomes exposed.",
            "A rook checks the king and captures the queen behind it.",
            "Basic Tactics"
        ),
        (
            "4. Discovered Attack",
            "Chess discovered attack tactic diagram",
            "Moving one piece reveals an attack from another "
            "piece positioned behind it.",
            "A knight moves away, revealing a bishop's attack on a queen.",
            "Basic Tactics"
        ),
        (
            "5. Double Attack",
            "Chess double attack tactic diagram",
            "One move creates two separate threats that "
            "the opponent must deal with.",
            "A queen attacks a rook while threatening checkmate.",
            "Basic Tactics"
        ),
        (
            "6. Double Check",
            "Chess double check tactic diagram",
            "Two pieces give check to the enemy king at the "
            "same time.",
            "A discovered attack causes both a bishop and rook to check.",
            "Basic Tactics"
        ),

        # ADVANCED TACTICS
        (
            "7. Deflection",
            "Chess deflection tactic diagram",
            "An enemy defender is forced away from an important "
            "square or defensive responsibility.",
            "A queen sacrifice draws a rook away from protecting the king.",
            "Advanced Tactics"
        ),
        (
            "8. Decoy",
            "Chess decoy tactic diagram",
            "An opponent's piece is lured onto a vulnerable "
            "square where it can be attacked.",
            "A sacrifice attracts the enemy king into a mating net.",
            "Advanced Tactics"
        ),
        (
            "9. Attraction",
            "Chess attraction tactic diagram",
            "An enemy piece is deliberately drawn toward "
            "a square where it becomes vulnerable.",
            "A sacrifice attracts the king into a forced combination.",
            "Advanced Tactics"
        ),
        (
            "10. Interference",
            "Chess interference tactic diagram",
            "A piece blocks the connection between two "
            "enemy pieces, disrupting their coordination.",
            "A bishop moves between a rook and its defending piece.",
            "Advanced Tactics"
        ),
        (
            "11. Clearance",
            "Chess clearance tactic diagram",
            "A piece moves away to open a file, rank, "
            "diagonal, or important square for another piece.",
            "A pawn moves to open a bishop's attacking diagonal.",
            "Advanced Tactics"
        ),
        (
            "12. Overloading",
            "Chess overloading tactic diagram",
            "An enemy piece is given too many defensive "
            "responsibilities to handle at once.",
            "A rook must defend both a queen and a checkmate threat.",
            "Advanced Tactics"
        ),

        # SACRIFICE TACTICS
        (
            "13. Sacrifice",
            "Chess sacrifice tactic diagram",
            "A player intentionally gives up material to gain "
            "an attacking or positional advantage.",
            "A bishop is sacrificed to expose the enemy king.",
            "Sacrifice Tactics"
        ),
        (
            "14. Greek Gift Sacrifice",
            "Chess Greek gift sacrifice diagram",
            "A bishop sacrifice on h7 or h2 intended to expose "
            "the enemy king to a dangerous attack.",
            "A bishop captures the h7 pawn to begin a kingside attack.",
            "Sacrifice Tactics"
        ),
        (
            "15. Exchange Sacrifice",
            "Chess exchange sacrifice diagram",
            "A player gives up a rook for a minor piece to "
            "obtain compensation.",
            "A rook is exchanged for a knight to weaken the king's defense.",
            "Sacrifice Tactics"
        ),
        (
            "16. Clearance Sacrifice",
            "Chess clearance sacrifice diagram",
            "A piece is sacrificed to clear an important "
            "square or line for another piece.",
            "A rook is sacrificed to open a queen's attacking route.",
            "Sacrifice Tactics"
        ),

        # MATE AND ATTACKING PATTERNS
        (
            "17. Back-Rank Mate",
            "Chess back rank checkmate diagram",
            "A rook or queen checkmates a king trapped behind "
            "its own pawns on the back rank.",
            "A rook delivers checkmate along the eighth rank.",
            "Mating Patterns"
        ),
        (
            "18. Smothered Mate",
            "Chess smothered mate diagram",
            "A knight checkmates a king surrounded by its "
            "own pieces, leaving it with no escape.",
            "A knight delivers checkmate to a trapped king.",
            "Mating Patterns"
        ),
        (
            "19. Arabian Mate",
            "Chess Arabian mate diagram",
            "A rook and knight work together to trap the "
            "enemy king near a corner.",
            "A knight controls escape squares while a rook delivers mate.",
            "Mating Patterns"
        ),
        (
            "20. Anastasia's Mate",
            "Chess Anastasias mate diagram",
            "A rook and knight coordinate to trap the king "
            "against the side of the board.",
            "A knight blocks escape squares while a rook attacks the king.",
            "Mating Patterns"
        ),

        # PAWN AND ENDGAME TACTICS
        (
            "21. Zwischenzug",
            "Chess zwischenzug intermediate move diagram",
            "An unexpected intermediate move is played "
            "instead of the expected recapture.",
            "A player gives a checking move before recapturing a piece.",
            "Special Tactics"
        ),
        (
            "22. Zwischenzug Check",
            "Chess intermediate check tactic diagram",
            "A player inserts a check into a sequence "
            "to gain time or improve the position.",
            "A player checks the king before capturing an exposed rook.",
            "Special Tactics"
        ),
        (
            "23. Windmill",
            "Chess windmill tactic diagram",
            "A repeated series of discovered checks allows "
            "a player to capture multiple enemy pieces.",
            "A rook and bishop repeatedly coordinate discovered checks.",
            "Special Tactics"
        ),
        (
            "24. Perpetual Check",
            "Chess perpetual check tactic diagram",
            "A player continuously checks the opponent's king, "
            "often forcing a draw.",
            "A queen repeatedly checks the king so it cannot escape.",
            "Special Tactics"
        )
    ]

    # DISPLAY TACTICS BY CATEGORY

    categories = [
        "Basic Tactics",
        "Advanced Tactics",
        "Sacrifice Tactics",
        "Mating Patterns",
        "Special Tactics"
    ]

    for category in categories:

        st.markdown(f"## {category}")

        category_tactics = [
            tactic for tactic in tactics
            if tactic[4] == category
        ]

        for i in range(0, len(category_tactics), 2):

            col1, col2 = st.columns(2)

            for col, tactic in zip(
                [col1, col2],
                category_tactics[i:i + 2]
            ):

                with col:

                    name, image, description, example, _ = tactic

                    with st.container(border=True):

                        st.markdown(f"### {name}")

                        st.write(description)

                        st.caption(
                            f"Example: {example}"
                        )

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

    # =========================================================
    # TOP 15 GREATEST CHESS PLAYERS
    # =========================================================
    
    st.divider()
    
    st.subheader("🏆 Top 15 Greatest Chess Players")
    
    st.write(
        "Explore 15 of the most influential and accomplished "
        "chess players in history. This editorial ranking considers "
        "world championship achievements, playing strength, "
        "longevity, and historical influence."
    )
    

    players = [
        ("1. Magnus Carlsen", "Norway", "World Champion: 2013–2023",
         "Record 2882 peak classical rating. Dominated classical, rapid, and blitz chess through exceptional consistency.",
         "magnus_carlsen.jpg"),

        ("2. Garry Kasparov", "Russia", "World Champion: 1985–2000",
         "One of the most dominant champions in chess history. Known for aggressive play, preparation, and calculation.",
         "garry_kasparov.jpg"),

        ("3. Bobby Fischer", "United States", "World Champion: 1972–1975",
         "Known for extraordinary competitive dominance, deep calculation, and precise positional understanding.",
         "bobby_fischer.jpg"),

        ("4. José Raúl Capablanca", "Cuba", "World Champion: 1921–1927",
         "Famous for natural talent, simplicity, and outstanding endgame technique.",
         "jose_raul_capablanca.jpg"),

        ("5. Emanuel Lasker", "Germany", "World Champion: 1894–1921",
         "Held the world championship for 27 years. Known for practical play and psychological resilience.",
         "emanuel_lasker.jpg"),

        ("6. Anatoly Karpov", "Soviet Union / Russia", "World Champion: 1975–1985",
         "Master of positional chess, strategic pressure, and restricting an opponent's options.",
         "anatoly_karpov.jpg"),

        ("7. Mikhail Botvinnik", "Soviet Union",
         "World Champion: 1948–1957, 1958–1960, 1961–1963",
         "Three-time world champion and influential chess educator. Helped shape the Soviet chess school.",
         "mikhail_botvinnik.jpg"),

        ("8. Alexander Alekhine", "Russia / France",
         "World Champion: 1927–1935, 1937–1946",
         "Known for complex combinations, attacking creativity, and ambitious opening preparation.",
         "alexander_alekhine.jpg"),

        ("9. Mikhail Tal", "Latvia / Soviet Union",
         "World Champion: 1960–1961",
         "Nicknamed the Magician from Riga. Famous for imaginative sacrifices and attacking combinations.",
         "mikhail_tal.jpg"),

        ("10. Viswanathan Anand", "India",
         "World Champion: 2000–2002 (FIDE), 2007–2013",
         "A versatile champion recognized for fast calculation, adaptability, and longevity.",
         "viswanathan_anand.jpg"),

        ("11. Vladimir Kramnik", "Russia",
         "World Champion: 2000–2007",
         "Defeated Garry Kasparov in 2000 and became known for his deep positional understanding and opening theory.",
         "vladimir_kramnik.jpg"),

        ("12. Vasily Smyslov", "Soviet Union",
         "World Champion: 1957–1958",
         "Known for harmonious piece coordination, excellent endgame technique, and positional understanding.",
         "vasily_smyslov.jpg"),

        ("13. Boris Spassky", "Soviet Union / France",
         "World Champion: 1969–1972",
         "A versatile player capable of both strategic and aggressive chess. Faced Bobby Fischer in 1972.",
         "boris_spassky.jpg"),

        ("14. Tigran Petrosian", "Soviet Union",
         "World Champion: 1963–1969",
         "Famous for defensive mastery, prophylactic thinking, and preventing opponents' plans.",
         "tigran_petrosian.jpg"),

        ("15. Paul Morphy", "United States",
         "19th-century chess legend",
         "One of the strongest players of his era. Helped establish the importance of rapid development and open-piece play.",
         "paul_morphy.jpg")
    ]

    # DISPLAY PLAYERS

    for player in players:

        col1, col2 = st.columns([1, 3])

        with col1:

            image_path = Path("images") / player[4]

            if image_path.exists():

                img = Image.open(image_path).convert("RGB")

                st.image(img, width=200)

            else:
                st.warning(f"Image missing: {player[4]}")

        with col2:

            st.markdown(f"### {player[0]}")
            st.write(f"**Country:** {player[1]}")
            st.write(f"**Achievement:** {player[2]}")
            st.write(player[3])

        st.divider()
    
    # =========================================================
    # HONORABLE MENTION
    # =========================================================
    
    st.divider()
    
    st.subheader("⭐ Honorable Mention")
    
    st.markdown("### Hikaru Nakamura")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
    
        hikaru_image = Path("images") / "hikaru_nakamura.jpg"
    
        if hikaru_image.exists():
            st.image(
                str(hikaru_image),
                use_container_width=True
            )
        else:
            st.warning("Image missing: hikaru_nakamura.jpg")
    
    with col2:
    
        st.markdown("**Country:** United States")
    
        st.markdown(
            "**Known for:** Elite blitz and bullet chess, "
            "online chess influence, and strong classical performances."
        )
    
        st.write(
            "Hikaru Nakamura is one of the strongest modern chess "
            "grandmasters. His achievements in speed chess and his "
            "influence on online chess make him an important figure "
            "in contemporary chess history."
        )
    
    st.caption(
        "Note: This is an editorial historical ranking, "
        "not an official FIDE ranking. Player positions are subjective."
    )
    
    # =========================================================
    # CHESS TERMINOLOGY GLOSSARY
    # =========================================================
    
    st.divider()
    
    st.subheader("📚 Chess Terminologies")
    
    st.write(
        "Discover the language of chess through important "
        "strategic, positional, analytical, and competitive terms."
    )
    
    chess_terms = {
    
        "🧠 Strategic Concepts": [
    
            ("Initiative", "The ability to make threats and force the opponent to respond."),
    
            ("Tempo", "A unit of time measured in moves. Gaining a tempo means making useful progress without losing a move."),
    
            ("Prophylaxis", "Preventing an opponent's plans before they become dangerous."),
    
            ("Compensation", "Positional or tactical benefits received in exchange for sacrificed material."),
    
            ("Positional Play", "Improving piece placement and coordination to gain long-term advantages."),
    
            ("Space Advantage", "Having more room to maneuver pieces and control important squares."),
    
            ("Coordination", "How effectively a player's pieces work together."),
    
            ("King Safety", "The degree to which a king is protected from potential attacks."),
    
            ("Simplification", "Exchanging pieces to make a position easier to handle or convert."),
    
            ("Imbalance", "A difference between the two positions, such as different pawn structures, material, or piece activity."),
    
            ("Dynamic Play", "Play based on activity, initiative, and changing tactical possibilities."),
    
            ("Static Advantage", "A lasting positional benefit that does not depend on immediate tactical activity."),
    
            ("Counterplay", "Creating active threats or opportunities while defending against an opponent's plans."),
    
            ("Conversion", "Turning an advantage into a winning position or victory."),
    
            ("Restriction", "Limiting the movement and activity of an opponent's pieces.")
        ],
    
        "♟️ Pawn Structure and Positional Terms": [
    
            ("Pawn Structure", "The arrangement of pawns on the chessboard."),
    
            ("Pawn Chain", "A connected line of pawns that protect one another."),
    
            ("Pawn Island", "A group of connected pawns separated from other pawn groups."),
    
            ("Isolated Pawn", "A pawn without friendly pawns on neighboring files."),
    
            ("Doubled Pawns", "Two friendly pawns occupying the same file."),
    
            ("Backward Pawn", "A pawn that cannot safely advance and is difficult to protect with neighboring pawns."),
    
            ("Passed Pawn", "A pawn with no opposing pawn able to stop it from promoting."),
    
            ("Connected Passed Pawns", "Two or more passed pawns that support one another."),
    
            ("Pawn Majority", "Having more pawns than the opponent on one side of the board."),
    
            ("Pawn Minority", "Having fewer pawns than the opponent on one side of the board."),
    
            ("Weak Square", "A square that is difficult to defend, often because friendly pawns cannot control it."),
    
            ("Outpost", "A strong square, often in enemy territory, where a piece can establish itself."),
    
            ("Blockade", "Preventing an opposing passed pawn from advancing."),
    
            ("Pawn Break", "A pawn advance or exchange intended to change the pawn structure and open lines."),
    
            ("Pawn Storm", "Advancing several pawns toward the opponent's king or position."),
    
            ("Pawn Lever", "A pawn move that challenges or attacks an opposing pawn structure."),
    
            ("Pawn Breakthrough", "A sequence of pawn advances that creates a passed pawn or opens a path to promotion."),
    
            ("Open File", "A file containing no pawns."),
    
            ("Semi-Open File", "A file containing pawns belonging to only one player."),
    
            ("Weak Pawn", "A pawn that is difficult to defend or vulnerable to attack."),
    
            ("Pawn Island", "A separate group of pawns with no connection to other friendly pawn groups.")
        ],
    
        "♜ Piece Activity and Coordination": [
    
            ("Piece Activity", "How effectively a piece influences squares and participates in the game."),
    
            ("Piece Mobility", "The number and quality of squares available to a piece."),
    
            ("Active Piece", "A piece occupying a useful square and creating threats or controlling important areas."),
    
            ("Passive Piece", "A piece with limited activity or influence."),
    
            ("Good Bishop", "A bishop whose movement is relatively unrestricted by its own pawns."),
    
            ("Bad Bishop", "A bishop whose movement is restricted by its own pawns."),
    
            ("Bishop Pair", "Having both bishops while the opponent has lost at least one bishop."),
    
            ("Knight Outpost", "A strong square where a knight can establish itself, often protected by a pawn."),
    
            ("Rook Lift", "Moving a rook vertically and then horizontally to an attacking position."),
    
            ("Rook Activity", "The effectiveness of a rook in controlling files, ranks, and important squares."),
    
            ("Connected Rooks", "Two friendly rooks that protect one another along the same rank or file."),
    
            ("Battery", "Two or more pieces lined up to attack along the same file, rank, or diagonal."),
    
            ("Coordination Failure", "A situation where friendly pieces do not support one another effectively."),
    
            ("Exchange Advantage", "Having a rook for a minor piece, usually giving a material advantage."),
    
            ("Minor Pieces", "Bishops and knights."),
    
            ("Major Pieces", "Queens and rooks."),
    
            ("Heavy Pieces", "Queens and rooks."),
    
            ("Piece Harmony", "A position where pieces cooperate efficiently and support a common plan.")
        ],
    
        "🏰 Advanced Endgame Concepts": [
    
            ("King Activity", "Using the king actively to support pawns and attack weaknesses."),
    
            ("Triangulation", "A king maneuver that loses a tempo to reach a desired position."),
    
            ("Shouldering", "Using the king to prevent the opposing king from reaching important squares."),
    
            ("Lucena Position", "A famous rook endgame position demonstrating how to win with a rook and a passed pawn."),
    
            ("Philidor Position", "A defensive rook endgame position that can secure a draw."),
    
            ("Fortress", "A defensive setup that prevents the opponent from making progress."),
    
            ("Outside Passed Pawn", "A passed pawn located far away from the remaining pawns."),
    
            ("Opposite-Colored Bishops", "An endgame in which each player has a bishop operating on different square colors."),
    
            ("Rook Endgame", "An endgame involving rooks, kings, and sometimes pawns."),
    
            ("Minor Piece Endgame", "An endgame involving bishops and/or knights."),
    
            ("Pawn Race", "A situation where both players attempt to promote their passed pawns first."),
    
            ("Corresponding Squares", "Pairs of squares where a king must occupy one square to prevent the opposing king from reaching another."),
    
            ("Vancura Position", "A defensive rook endgame technique used against a rook pawn supported by its king."),
    
            ("Rule of the Square", "A method of determining whether a king can catch a passed pawn without assistance."),
    
            ("Opposition", "A king positioning concept used to restrict the opposing king."),
    
            ("Tablebase", "A computer database containing theoretically perfect evaluations of endgame positions with a limited number of pieces."),
    
            ("Dead Draw", "A position that cannot be won by either player with correct play."),
    
            ("Fortress Draw", "A draw achieved by maintaining an unbreakable defensive position.")
        ],
    
        "📝 Chess Analysis and Notation": [
    
            ("Algebraic Notation", "The standard system for recording chess moves using letters and numbers."),
    
            ("SAN", "Standard Algebraic Notation, such as Nf3 or Bxe5."),
    
            ("UCI", "Universal Chess Interface move notation, such as e2e4."),
    
            ("PGN", "Portable Game Notation, a text format used to record chess games."),
    
            ("FEN", "Forsyth–Edwards Notation, a format used to describe a chess position."),
    
            ("Evaluation", "An assessment of which side has the better position."),
    
            ("Engine", "A computer program that analyzes chess positions and suggests moves."),
    
            ("Candidate Move", "A move considered during the process of choosing a move."),
    
            ("Variation Tree", "A collection of possible move sequences analyzed from a position."),
    
            ("Analysis", "Examining possible moves and positions to understand their consequences."),
    
            ("Opening Repertoire", "The collection of openings and variations a player regularly uses."),
    
            ("Novelty", "A new move or idea introduced in a previously analyzed position."),
    
            ("Move Order", "The sequence in which moves are played."),
    
            ("Transposition", "Reaching the same or a similar position through a different sequence of moves."),
    
            ("Deep Calculation", "Analyzing several possible moves and responses ahead."),
    
            ("Horizon Effect", "A limitation in computer analysis where an important consequence falls beyond the engine's search depth."),
    
            ("Evaluation Bar", "A visual indicator showing a chess engine's assessment of a position."),
    
            ("Search Depth", "How many half-moves a chess engine examines during its analysis."),
    
            ("Best Move", "The move considered strongest according to the position and analysis."),
    
            ("Critical Position", "A position where an important decision can significantly affect the game's outcome.")
        ],
    
        "🏅 Tournament and Competitive Terms": [
    
            ("Elo Rating", "A numerical rating used to estimate a player's playing strength."),
    
            ("FIDE", "The International Chess Federation, the global governing body of chess."),
    
            ("Arbiter", "An official responsible for enforcing tournament rules."),
    
            ("Pairing", "The process of assigning opponents in a tournament round."),
    
            ("Swiss System", "A tournament format in which players are paired with others on similar scores."),
    
            ("Round Robin", "A tournament format in which every participant plays every other participant."),
    
            ("Tiebreak", "A method used to determine final standings when players have equal scores."),
    
            ("Time Control", "The amount of time allocated to each player."),
    
            ("Increment", "Additional time added to a player's clock after each move."),
    
            ("Flagging", "Losing on time when a player's clock runs out."),
    
            ("Sudden Death", "A time control in which players must finish before their remaining time expires."),
    
            ("Classical Chess", "A chess format with longer time controls."),
    
            ("Rapid Chess", "A format with more than 10 minutes but less than 60 minutes per player under standard FIDE definitions."),
    
            ("Blitz Chess", "A format with more than 3 minutes but no more than 10 minutes per player under standard FIDE definitions."),
    
            ("Bullet Chess", "A very fast chess format, commonly played with one or two minutes per player."),
    
            ("Over-the-Board Chess", "Chess played physically using a chessboard and pieces."),
    
            ("Simultaneous Exhibition", "An event where one player plays multiple opponents at the same time."),
    
            ("Blindfold Chess", "Chess played without visually seeing the board."),
    
            ("Performance Rating", "An estimate of a player's playing strength based on results in a particular event."),
    
            ("Norm", "A performance requirement that contributes toward earning certain FIDE titles.")
        ]
    }
    
    # SEARCH TERMINOLOGIES
    
    search_term = st.text_input(
        "🔍 Search Chess Terminologies",
        placeholder="Search a term or definition..."
    )
    
    # COUNT ALL TERMS
    
    total_terms = sum(
        len(terms) for terms in chess_terms.values()
    )
    
    st.caption(
        f"{total_terms} glossary entries across "
        f"{len(chess_terms)} categories."
    )
    
    # DISPLAY GLOSSARY
    
    for category, terms in chess_terms.items():
    
        filtered_terms = [
            (term, meaning)
            for term, meaning in terms
            if search_term.lower() in term.lower()
            or search_term.lower() in meaning.lower()
        ]
    
        if filtered_terms:
    
            with st.expander(
                f"{category} ({len(filtered_terms)} terms)",
                expanded=bool(search_term)
            ):
    
                for term, meaning in filtered_terms:
    
                    st.markdown(f"**{term}**")
    
                    st.write(meaning)
    
                    st.divider()
    
    # NO RESULTS MESSAGE
    
    if search_term and not any(
        search_term.lower() in term.lower()
        or search_term.lower() in meaning.lower()
        for terms in chess_terms.values()
        for term, meaning in terms
    ):
    
        st.warning(
            "No matching terminology found. "
            "Try another keyword."
            )
    
    st.caption(
        "This glossary focuses on additional chess vocabulary "
        "and avoids repeating the separate rules, openings, "
        "tactics, and player sections."
    )
    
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

import re
from collections import Counter


# =========================================================
# NEXUS AI KNOWLEDGE DATABASE
# =========================================================

NEXUS_KNOWLEDGE = [

    {
        "title": "Mechanical Engineering",
        "category": "Engineering",
        "keywords": ["mechanical engineering", "mechanical engineer"],
        "content": """
Mechanical Engineering is a branch of engineering focused on
designing, analyzing, manufacturing, and maintaining mechanical
systems. It involves mechanics, thermodynamics, materials science,
machine design, and energy systems.
"""
    },

    {
        "title": "Newton's First Law",
        "category": "Physics",
        "keywords": ["newton first law", "inertia"],
        "content": """
Newton's First Law states that an object remains at rest or
continues moving at constant velocity unless acted upon by
an external unbalanced force.

This is also known as the Law of Inertia.
"""
    },

    {
        "title": "Newton's Second Law",
        "category": "Physics",
        "keywords": ["newton second law", "force", "mass acceleration"],
        "content": """
Newton's Second Law states that the net force acting on an
object equals its mass multiplied by its acceleration.

Formula: F = ma

F = Force (N)
m = Mass (kg)
a = Acceleration (m/s²)
"""
    },

    {
        "title": "Newton's Third Law",
        "category": "Physics",
        "keywords": ["newton third law", "action reaction"],
        "content": """
For every action, there is an equal and opposite reaction.
These forces act on different objects.
"""
    },

    {
        "title": "Work",
        "category": "Physics",
        "keywords": ["work", "work formula"],
        "content": """
Work is done when a force causes displacement.

Formula: W = Fd cos(θ)

W = Work (J)
F = Force (N)
d = Displacement (m)
θ = Angle between force and displacement
"""
    },

    {
        "title": "Power",
        "category": "Engineering",
        "keywords": ["power", "mechanical power"],
        "content": """
Power is the rate at which work is performed.

Formula: P = W/t

P = Power (W)
W = Work (J)
t = Time (s)
"""
    },

    {
        "title": "Kinetic Energy",
        "category": "Physics",
        "keywords": ["kinetic energy", "energy of motion"],
        "content": """
Kinetic energy is the energy possessed by an object
because of its motion.

Formula: KE = ½mv²

m = Mass (kg)
v = Velocity (m/s)
"""
    },

    {
        "title": "Potential Energy",
        "category": "Physics",
        "keywords": ["potential energy", "gravitational energy"],
        "content": """
Gravitational potential energy is the energy stored
in an object due to its position or height.

Formula: PE = mgh

m = Mass (kg)
g = Gravitational acceleration (m/s²)
h = Height (m)
"""
    },

    {
        "title": "Density",
        "category": "Engineering",
        "keywords": ["density", "mass volume"],
        "content": """
Density is the mass per unit volume of a substance.

Formula: ρ = m/V

ρ = Density (kg/m³)
m = Mass (kg)
V = Volume (m³)
"""
    },

    {
        "title": "Stress",
        "category": "Engineering",
        "keywords": ["stress", "normal stress"],
        "content": """
Stress is the internal resisting force per unit area
within a material.

Formula: σ = F/A

σ = Stress (Pa)
F = Force (N)
A = Area (m²)
"""
    },

    {
        "title": "Strain",
        "category": "Engineering",
        "keywords": ["strain", "deformation"],
        "content": """
Strain measures the deformation of a material
relative to its original dimension.

Formula: ε = ΔL/L₀

ΔL = Change in length
L₀ = Original length
"""
    },

    {
        "title": "Thermodynamics",
        "category": "Engineering",
        "keywords": ["thermodynamics", "heat", "temperature"],
        "content": """
Thermodynamics is the study of heat, work, temperature,
and energy transfer. It is important in engines,
refrigerators, power plants, and thermal systems.
"""
    },

    {
        "title": "Differentiation",
        "category": "Calculus",
        "keywords": ["differentiation", "derivative", "differentiate"],
        "content": """
Differentiation determines the rate of change of a function.

Power Rule:
d/dx(xⁿ) = nxⁿ⁻¹

Example:
d/dx(x³) = 3x²
"""
    },

    {
        "title": "Integration",
        "category": "Calculus",
        "keywords": ["integration", "integral", "integrate"],
        "content": """
Integration is the reverse process of differentiation.

Power Rule:
∫xⁿ dx = xⁿ⁺¹/(n+1) + C

where n ≠ -1.
"""
    },

    {
        "title": "Limits",
        "category": "Calculus",
        "keywords": ["limit", "limits in calculus"],
        "content": """
A limit describes the value a function approaches
as its input approaches a particular number.
Limits are fundamental to derivatives and continuity.
"""
    },

    {
        "title": "Differentiation Rules",
        "category": "Calculus",
        "keywords": [
            "derivative rules",
            "product rule",
            "quotient rule",
            "chain rule",
            "sum rule"
        ],
        "content": """
Common differentiation rules:

Power Rule: d/dx(xⁿ) = nxⁿ⁻¹

Sum Rule: (f + g)' = f' + g'

Product Rule: (fg)' = f'g + fg'

Quotient Rule: (f/g)' = (f'g - fg')/g²

Chain Rule: d/dx[f(g(x))] = f'(g(x))g'(x)
"""
    },

    {
        "title": "Chess",
        "category": "Personal Interests",
        "keywords": ["chess", "chess game", "how to play chess"],
        "content": """
Chess is a two-player strategy board game played on
an 8×8 board. Each player starts with 16 pieces.
The objective is to checkmate the opponent's king.
"""
    },

    {
        "title": "Pokémon",
        "category": "Personal Interests",
        "keywords": ["pokemon", "pokémon", "pokemon game"],
        "content": """
Pokémon is a franchise featuring fictional creatures
that can be collected, trained, and explored with.
Pokémon have different types, abilities, and forms.
"""
    }

]


# =========================================================
# SMART SEARCH ENGINE
# =========================================================

def nexus_search_database(query):

    query = query.lower().strip()

    ignored_words = {
        "what", "is", "the", "a", "an", "of", "for",
        "how", "does", "do", "can", "you", "me",
        "explain", "tell", "about", "please", "give",
        "formula", "define", "meaning"
    }

    query_words = {
        word for word in re.findall(r"\w+", query)
        if word not in ignored_words and len(word) > 1
    }

    results = []

    for item in NEXUS_KNOWLEDGE:

        searchable = (
            item["title"] + " " +
            item["category"] + " " +
            " ".join(item["keywords"]) + " " +
            item["content"]
        ).lower()

        searchable_words = set(re.findall(r"\w+", searchable))

        score = len(query_words.intersection(searchable_words))

        if query and query in searchable:
            score += 3

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda result: result[0], reverse=True)

    return [item for score, item in results]


# =========================================================
# NEXUS CHAT RESPONSE SYSTEM
# =========================================================

def nexus_get_response(prompt):

    text = prompt.lower().strip()

    if any(word in text for word in [
        "hello", "hi", "hey",
        "good morning", "good afternoon",
        "good evening"
    ]):

        return (
            "Hello! I'm **NEXUS AI**, your smart assistant "
            "inside The Engineer's Hub. 👋\n\n"
            "You can ask me about engineering, mathematics, "
            "physics, calculus, chess, and Pokémon.\n\n"
            "What would you like to learn today?"
        )

    if any(phrase in text for phrase in [
        "who are you", "what are you",
        "your name", "what is nexus"
    ]):

        return (
            "I'm **NEXUS AI**, the built-in smart assistant "
            "of The Engineer's Hub. 🤖\n\n"
            "I use a programmed knowledge database to help "
            "with engineering, mathematics, physics, "
            "and other educational topics."
        )

    if any(phrase in text for phrase in [
        "thank you", "thanks"
    ]):

        return "You're welcome! 😊 Feel free to ask another question."

    if any(phrase in text for phrase in [
        "goodbye", "bye", "see you"
    ]):

        return "Goodbye! Keep learning and exploring! 👋"

    if any(phrase in text for phrase in [
        "what can you do", "help me",
        "your features", "capabilities"
    ]):

        return (
            "Here are the topics I can help you explore:\n\n"
            "- Engineering concepts and formulas\n"
            "- Physics fundamentals\n"
            "- Calculus rules and definitions\n"
            "- Basic chess knowledge\n"
            "- Pokémon information\n"
            "- Searching my built-in knowledge database\n"
            "- Basic text analysis\n\n"
            "Try asking: **Explain Newton's Second Law.**"
        )

    results = nexus_search_database(text)

    if results:

        best_match = results[0]

        return (
            f"### {best_match['title']}\n"
            f"**Category:** {best_match['category']}\n\n"
            f"{best_match['content']}\n\n"
            "---\n"
            "*This response comes from NEXUS AI's "
            "built-in knowledge database.*"
        )

    return (
        "I couldn't find a reliable answer to that question "
        "in my current knowledge database.\n\n"
        "Try using different keywords or asking about "
        "engineering, physics, calculus, chess, or Pokémon.\n\n"
        "My knowledge database can be expanded with more topics."
    )


# =========================================================
# NEXUS TEXT ANALYZER
# =========================================================

def nexus_text_analyzer(text):

    words = re.findall(r"\b[\w'-]+\b", text.lower())

    sentences = [
        sentence for sentence in re.split(r"[.!?]+", text)
        if sentence.strip()
    ]

    common_words = {
        "the", "and", "for", "that", "this", "with",
        "from", "are", "was", "were", "you", "your",
        "have", "has", "had", "but", "not", "can",
        "will", "into", "about", "its", "they", "their"
    }

    keywords = [
        word for word in words
        if word not in common_words and len(word) > 2
    ]

    frequent_words = Counter(keywords).most_common(5)

    return {
        "characters": len(text),
        "words": len(words),
        "sentences": len(sentences),
        "paragraphs": len([
            paragraph for paragraph in text.split("\n")
            if paragraph.strip()
        ]),
        "keywords": frequent_words
    }


# =========================================================
# NEXUS AI PAGE
# =========================================================

def nexus_ai_page():

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #071B3A, #145DA0);
            padding: 28px;
            border-radius: 18px;
            color: white;
            margin-bottom: 20px;
        ">
            <h1 style="margin: 0;">🤖 NEXUS AI</h1>
            <p style="margin-bottom: 0;">
                Your Smart Learning and Engineering Assistant
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.caption(
        "A free, knowledge-based assistant powered by Python and Streamlit."
    )

    chat_tab, search_tab, analyzer_tab, knowledge_tab = st.tabs([
        "💬 Chat Assistant",
        "🔎 Smart Search",
        "📝 Text Analyzer",
        "📚 Knowledge Base"
    ])

    # -----------------------------------------------------
    # CHAT ASSISTANT
    # -----------------------------------------------------

    with chat_tab:

        st.subheader("💬 Talk to NEXUS")

        st.write(
            "Ask questions about engineering, physics, "
            "calculus, chess, and more."
        )

        if "nexus_messages" not in st.session_state:

            st.session_state.nexus_messages = [
                {
                    "role": "assistant",
                    "content": (
                        "Hello! I'm NEXUS AI. 👋\n\n"
                        "What would you like to learn today?"
                    )
                }
            ]

        col1, col2 = st.columns([3, 1])

        with col2:

            if st.button(
                "🗑️ Clear Chat",
                use_container_width=True,
                key="nexus_clear_chat"
            ):

                st.session_state.nexus_messages = [
                    {
                        "role": "assistant",
                        "content": (
                            "Chat cleared! What would you "
                            "like to ask me?"
                        )
                    }
                ]

                st.rerun()

        for message in st.session_state.nexus_messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        prompt = st.chat_input(
            "Ask NEXUS AI something...",
            key="nexus_chat_input"
        )

        if prompt:

            st.session_state.nexus_messages.append({
                "role": "user",
                "content": prompt
            })

            answer = nexus_get_response(prompt)

            st.session_state.nexus_messages.append({
                "role": "assistant",
                "content": answer
            })

            st.rerun()

    # -----------------------------------------------------
    # SMART SEARCH
    # -----------------------------------------------------

    with search_tab:

        st.subheader("🔎 Knowledge Search")

        st.write(
            "Search the built-in database for engineering "
            "and educational information."
        )

        search_query = st.text_input(
            "Enter a topic or keyword:",
            placeholder="Example: Newton's Second Law",
            key="nexus_search_query"
        )

        if search_query:

            results = nexus_search_database(search_query)

            if results:

                st.success(
                    f"Found {len(results)} matching topic(s)."
                )

                for item in results:

                    with st.expander(
                        f"📘 {item['title']} — {item['category']}"
                    ):

                        st.write(item["content"])

            else:

                st.warning(
                    "No matching information found. "
                    "Try another keyword."
                )

    # -----------------------------------------------------
    # TEXT ANALYZER
    # -----------------------------------------------------

    with analyzer_tab:

        st.subheader("📝 Text Analyzer")

        st.write(
            "Analyze the length and common keywords "
            "of any text you enter."
        )

        user_text = st.text_area(
            "Enter or paste your text:",
            height=200,
            placeholder="Paste your paragraph here...",
            key="nexus_analyzer_text"
        )

        if st.button(
            "🔍 Analyze Text",
            key="nexus_analyze_button"
        ):

            if user_text.strip():

                analysis = nexus_text_analyzer(user_text)

                st.markdown("### Analysis Results")

                col1, col2 = st.columns(2)
                col3, col4 = st.columns(2)

                col1.metric(
                    "Characters",
                    analysis["characters"]
                )

                col2.metric(
                    "Words",
                    analysis["words"]
                )

                col3.metric(
                    "Sentences",
                    analysis["sentences"]
                )

                col4.metric(
                    "Paragraphs",
                    analysis["paragraphs"]
                )

                st.markdown("### Most Frequent Keywords")

                if analysis["keywords"]:

                    for word, count in analysis["keywords"]:

                        st.write(
                            f"• **{word}** — {count} occurrence(s)"
                        )

                else:

                    st.info("No significant keywords found.")

            else:

                st.warning("Please enter some text first.")

    # -----------------------------------------------------
    # KNOWLEDGE BASE
    # -----------------------------------------------------

    with knowledge_tab:

        st.subheader("📚 NEXUS Knowledge Base")

        st.write(
            "Explore the topics currently available "
            "in NEXUS AI."
        )

        categories = sorted(set(
            item["category"] for item in NEXUS_KNOWLEDGE
        ))

        selected_category = st.selectbox(
            "Choose a category:",
            ["All Categories"] + categories,
            key="nexus_category"
        )

        filtered_knowledge = [

            item for item in NEXUS_KNOWLEDGE

            if selected_category == "All Categories"
            or item["category"] == selected_category

        ]

        st.caption(
            f"{len(filtered_knowledge)} available topic(s)"
        )

        for item in filtered_knowledge:

            with st.expander(item["title"]):

                st.caption(item["category"])

                st.write(item["content"])

    st.divider()

    st.caption(
        "NEXUS AI | The Engineer's Hub | "
        "Knowledge-Based Assistant"
    )
    
# =========================================================
# CANON F-789SGA-INSPIRED SCIENTIFIC CALCULATOR
# =========================================================

import math
import ast
import operator
import html

# =========================================================
# SAFE MATHEMATICAL EVALUATOR
# =========================================================

def calculator_evaluate(expression, angle_mode="DEG"):

    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")
    expression = expression.replace("−", "-")
    expression = expression.replace("^", "**")
    expression = expression.replace("π", "pi")
    expression = expression.replace("√", "sqrt")

    if not expression.strip():
        raise ValueError("Enter an expression first.")

    def sin_func(x):
        return math.sin(math.radians(x)) if angle_mode == "DEG" else math.sin(x)

    def cos_func(x):
        return math.cos(math.radians(x)) if angle_mode == "DEG" else math.cos(x)

    def tan_func(x):
        return math.tan(math.radians(x)) if angle_mode == "DEG" else math.tan(x)

    def asin_func(x):
        result = math.asin(x)
        return math.degrees(result) if angle_mode == "DEG" else result

    def acos_func(x):
        result = math.acos(x)
        return math.degrees(result) if angle_mode == "DEG" else result

    def atan_func(x):
        result = math.atan(x)
        return math.degrees(result) if angle_mode == "DEG" else result

    functions = {
        "sin": sin_func,
        "cos": cos_func,
        "tan": tan_func,
        "asin": asin_func,
        "acos": acos_func,
        "atan": atan_func,
        "sqrt": math.sqrt,
        "log": math.log10,
        "ln": math.log,
        "exp": math.exp,
        "abs": abs,
        "factorial": math.factorial,
        "floor": math.floor,
        "ceil": math.ceil
    }

    variables = st.session_state.canon_variables

    constants = {
        "pi": math.pi,
        "e": math.e,
        "Ans": st.session_state.canon_answer,
        **variables
    }

    binary_operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod
    }

    unary_operations = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg
    }

    def calculate(node):

        if isinstance(node, ast.Expression):
            return calculate(node.body)

        elif isinstance(node, ast.Constant):

            if isinstance(node.value, (int, float)):
                return node.value

            raise ValueError("Invalid value.")

        elif isinstance(node, ast.Name):

            if node.id in constants:
                return constants[node.id]

            raise ValueError(f"Unknown variable: {node.id}")

        elif isinstance(node, ast.BinOp):

            operation = binary_operations.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            left = calculate(node.left)
            right = calculate(node.right)

            if isinstance(node.op, ast.Pow) and abs(right) > 1000:
                raise ValueError("Exponent is too large.")

            return operation(left, right)

        elif isinstance(node, ast.UnaryOp):

            operation = unary_operations.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation.")

            return operation(calculate(node.operand))

        elif isinstance(node, ast.Call):

            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function.")

            function_name = node.func.id

            if function_name not in functions:
                raise ValueError("Unknown function.")

            if len(node.args) != 1 or node.keywords:
                raise ValueError("This function requires one argument.")

            argument = calculate(node.args[0])

            if function_name == "factorial":

                if argument < 0 or not float(argument).is_integer():
                    raise ValueError(
                        "Factorial requires a non-negative integer."
                    )

                if argument > 170:
                    raise ValueError("Factorial input is too large.")

            return functions[function_name](argument)

        raise ValueError("Invalid mathematical expression.")

    try:

        tree = ast.parse(expression, mode="eval")
        result = calculate(tree)

        if isinstance(result, complex):
            raise ValueError("Complex results are not supported.")

        if not isinstance(result, (int, float)):
            raise ValueError("Invalid result.")

        if not math.isfinite(result):
            raise ValueError("Result is outside the supported range.")

        return result

    except ZeroDivisionError:
        raise ValueError("Cannot divide by zero.")

    except OverflowError:
        raise ValueError("Result is too large.")

    except SyntaxError:
        raise ValueError("Check your mathematical expression.")

    except (ValueError, TypeError):
        raise

    except Exception:
        raise ValueError("Unable to calculate this expression.")


# =========================================================
# RESULT FORMATTER
# =========================================================

def calculator_format_result(value):

    if isinstance(value, float):

        if value.is_integer():
            return str(int(value))

        return f"{value:.12g}"

    return str(value)

# =========================================================
# SCIENTIFIC CALCULATOR PAGE
# =========================================================


def scientific_calculator_page():

    # -----------------------------------------------------
    # SESSION STATE
    # -----------------------------------------------------

    defaults = {
        "canon_expression": "",
        "canon_display_expression": "",
        "canon_history": [],
        "canon_answer": 0,
        "canon_has_answer": False,
        "canon_shift": False,
        "canon_alpha": False,
        "canon_angle": "DEG",
        "canon_show_modes": False,
        "canon_variables": {
            "A": 0,
            "B": 0,
            "C": 0,
            "D": 0,
            "E": 0,
            "X": 0,
            "Y": 0,
            "M": 0
        }
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # -----------------------------------------------------
    # PAGE HEADING
    # -----------------------------------------------------

    page_heading(
        "🧮 Scientific Calculator",
        "Canon F-789SGA-inspired scientific calculator"
    )

    # -----------------------------------------------------
    # CALCULATOR CSS
    # -----------------------------------------------------

    st.markdown("""
    <style>

    /* OUTER CALCULATOR BODY */

    div[data-testid="stVerticalBlockBorderWrapper"]:has(.canon-brand) {
        max-width: 590px;
        margin: 15px auto;
        padding: 12px;
        background: linear-gradient(145deg, #17283d, #0b1422);
        border: 2px solid #52657a;
        border-radius: 22px;
        box-shadow: 0 12px 30px rgba(0,0,0,0.25);
    }

    /* CANON BRAND */

    .canon-brand {
        color: #ffffff;
        font-size: 28px;
        font-weight: 900;
        letter-spacing: 4px;
        margin-bottom: 4px;
    }

    .canon-model {
        color: #aebed0;
        font-size: 10px;
        letter-spacing: 2px;
        font-weight: 600;
    }

   /* LCD SCREEN */

    .canon-screen {
        background: #c4d5b0;
        border: 5px solid #52657a;
        border-radius: 10px;
        padding: 16px;
        margin-top: 22px;
        margin-bottom: 18px;
        color: #17251b;
        box-shadow: inset 0 2px 8px rgba(0,0,0,0.2);
    }

    .canon-screen-label {
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 1.5px;
        color: #405342;
    }

    .canon-expression {
        min-height: 35px;
        font-size: 20px;
        font-weight: 600;
        color: #17251b;
        overflow-wrap: anywhere;
        margin: 8px 0 14px;
    }

    .canon-result {
        min-height: 35px;
        font-size: 26px;
        font-weight: 800;
        color: #17251b;
        overflow-wrap: anywhere;
        text-align: right;
        margin-top: 8px;
    }
    
    /* MODE INDICATOR */

    .canon-status {
        padding: 11px;
        background: #253950;
        border: 1px solid #536b85;
        border-radius: 8px;
        color: #e2e8f0;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1px;
        text-align: center;
        margin-top: 27px;
    }

    /* KEYPAD */

    [class*="st-key-canon_key_"] button {
        min-height: 52px;
        height: 52px;
        width: 100%;
        border-radius: 10px;
        border: 1px solid #64758a;
        background: linear-gradient(145deg, #354a63, #25374d);
        color: #ffffff;
        font-size: 14px;
        font-weight: 800;
        padding: 4px;
        box-shadow: 0 3px 0 #111e2d;
        transition: all 0.15s ease;
    }

    [class*="st-key-canon_key_"] button:hover {
        background: #49627f;
        border-color: #7dd3fc;
        color: #ffffff;
        transform: translateY(-1px);
    }

    /* SHIFT */

    [class*="st-key-canon_key_0_0"] button {
        background: #facc15;
        color: #422006;
        border-color: #eab308;
        box-shadow: 0 3px 0 #a16207;
    }

    /* ALPHA */

    [class*="st-key-canon_key_0_1"] button {
        background: #f472b6;
        color: #500724;
        border-color: #ec4899;
        box-shadow: 0 3px 0 #9d174d;
    }

    /* AC */

    [class*="st-key-canon_key_0_4"] button {
        background: #dc4545;
        color: #ffffff;
        border-color: #b91c1c;
        box-shadow: 0 3px 0 #7f1d1d;
    }

    /* EQUALS */

    [class*="st-key-canon_key_6_4"] button {
        background: #16a34a;
        color: #ffffff;
        border-color: #15803d;
        box-shadow: 0 3px 0 #14532d;
    }

    /* MOBILE */

    @media (max-width: 600px) {

        .canon-brand {
            font-size: 23px;
        }

        .canon-expression {
            font-size: 17px;
        }

        .canon-result {
            font-size: 21px;
        }

        [class*="st-key-canon_key_"] button {
            min-height: 43px;
            height: 43px;
            font-size: 11px;
        }
    }

    </style>
    """, unsafe_allow_html=True)

    # -----------------------------------------------------
    # BUTTON DEFINITIONS
    # -----------------------------------------------------

    buttons = [

        [
            ("SHIFT", "SHIFT", "SHIFT"),
            ("ALPHA", "ALPHA", "ALPHA"),
            ("MODE", "MODE", "MODE"),
            ("DEL", "DEL", "DEL"),
            ("AC", "AC", "AC")
        ],

        [
            ("x⁻¹", "x⁻¹", "x⁻¹"),
            ("sin", "asin", "A"),
            ("cos", "acos", "B"),
            ("tan", "atan", "C"),
            ("√", "sqrt(", "D")
        ],

        [
            ("x²", "x³", "E"),
            ("xʸ", "xʸ", "X"),
            ("log", "10^(", "Y"),
            ("ln", "exp(", "M"),
            ("n!", "factorial(", "n!")
        ],

        [
            ("(", "(", "("),
            (")", ")", ")"),
            ("π", "π", "π"),
            ("e", "e", "e"),
            ("Ans", "Ans", "Ans")
        ],

        [
            ("7", "7", "7"),
            ("8", "8", "8"),
            ("9", "9", "9"),
            ("÷", "÷", "÷"),
            ("%", "%", "%")
        ],

        [
            ("4", "4", "4"),
            ("5", "5", "5"),
            ("6", "6", "6"),
            ("×", "×", "×"),
            ("−", "−", "−")
        ],

        [
            ("1", "1", "1"),
            ("2", "2", "2"),
            ("3", "3", "3"),
            ("+", "+", "+"),
            ("=", "=", "=")
        ],

        [
            ("0", "0", "0"),
            (".", ".", "."),
            ("EXP", "EXP", "EXP"),
            ("(-)", "(-)", "(-)"),
            ("M+", "M+", "M+")
        ]

    ]

    # -----------------------------------------------------
    # COMPLETE CALCULATOR BODY
    # -----------------------------------------------------

    with st.container(border=True):

        # BRAND

        st.markdown("""
        <div class="canon-brand">CANON</div>
        <div class="canon-model">
            SCIENTIFIC CALCULATOR · F-789SGA STYLE
        </div>
        """, unsafe_allow_html=True)

        # ANGLE AND MODE

        angle_col, mode_col = st.columns([1, 2])

        with angle_col:

            angle_mode = st.selectbox(
                "ANGLE",
                ["DEG", "RAD"],
                index=0 if st.session_state.canon_angle == "DEG" else 1,
                key="canon_angle_selector"
            )

        st.session_state.canon_angle = angle_mode

        with mode_col:

            status = []

            if st.session_state.canon_shift:
                status.append("SHIFT")

            if st.session_state.canon_alpha:
                status.append("ALPHA")

            status_text = " + ".join(status) if status else "NORMAL"

            st.markdown(
                f"""
                <div class="canon-status">
                    MODE: {status_text} &nbsp; | &nbsp;
                    {angle_mode}
                </div>
                """,
                unsafe_allow_html=True
            )

            # LCD SCREEN
            
            display_expression = (
                st.session_state.canon_expression
                or st.session_state.canon_display_expression
                or "0"
            )
            
            result_display = (
                calculator_format_result(st.session_state.canon_answer)
                if st.session_state.canon_has_answer
                else ""
            )
            
            st.markdown(
                f"""
                <div class="canon-screen">
            
                    <div class="canon-screen-label">
                        {st.session_state.canon_angle} MODE - EXPRESSION
                    </div>
            
                    <div class="canon-expression">
                        {html.escape(str(display_expression))}
                    </div>
            
                    <div class="canon-screen-label">
                        RESULT
                    </div>
            
                    <div class="canon-result">
                        {html.escape(str(result_display))}
                    </div>
            
                </div>
                """,
                unsafe_allow_html=True
            )
            
        # KEYPAD

        for row_index, row in enumerate(buttons):

            cols = st.columns(5, gap="small")

            for col_index, button_data in enumerate(row):

                main_label, shift_label, alpha_label = button_data

                if main_label in ["SHIFT", "ALPHA"]:
                    label = main_label

                elif st.session_state.canon_alpha:
                    label = alpha_label

                elif st.session_state.canon_shift:
                    label = shift_label

                else:
                    label = main_label

                with cols[col_index]:

                    if st.button(
                        label,
                        key=f"canon_key_{row_index}_{col_index}",
                        use_container_width=True
                    ):

                        # SHIFT

                        if main_label == "SHIFT":

                            st.session_state.canon_shift = (
                                not st.session_state.canon_shift
                            )

                            st.session_state.canon_alpha = False

                        # ALPHA

                        elif main_label == "ALPHA":

                            st.session_state.canon_alpha = (
                                not st.session_state.canon_alpha
                            )

                            st.session_state.canon_shift = False

                        # AC

                        elif main_label == "AC":

                            st.session_state.canon_expression = ""
                            st.session_state.canon_display_expression = ""
                            st.session_state.canon_has_answer = False
                            st.session_state.canon_shift = False
                            st.session_state.canon_alpha = False

                            st.session_state.pop("canon_error", None)

                        # DELETE

                        elif main_label == "DEL":

                            st.session_state.canon_expression = (
                                st.session_state.canon_expression[:-1]
                            )

                            st.session_state.canon_display_expression = ""
                            st.session_state.canon_has_answer = False

                        # EQUALS

                        elif main_label == "=":

                            try:

                                expression_before = (
                                    st.session_state.canon_expression
                                )

                                if not expression_before.strip():
                                    raise ValueError(
                                        "Enter an expression first."
                                    )

                                answer = calculator_evaluate(
                                    expression_before,
                                    st.session_state.canon_angle
                                )

                                st.session_state.canon_answer = answer
                                st.session_state.canon_has_answer = True
                                st.session_state.canon_display_expression = expression_before
                                st.session_state.canon_expression = ""

                                st.session_state.canon_history.insert(
                                    0,
                                    {
                                        "expression": expression_before,
                                        "answer": calculator_format_result(answer)
                                    }
                                )

                                st.session_state.pop("canon_error", None)

                            except Exception as error:

                                st.session_state.canon_error = str(error)

                        # MEMORY ADD

                        elif main_label == "M+":

                            try:

                                if st.session_state.canon_expression.strip():

                                    current = calculator_evaluate(
                                        st.session_state.canon_expression,
                                        st.session_state.canon_angle
                                    )

                                elif st.session_state.canon_has_answer:

                                    current = st.session_state.canon_answer

                                else:

                                    raise ValueError(
                                        "Enter a value before using M+."
                                    )

                                st.session_state.canon_variables["M"] += current

                                st.session_state.canon_expression = ""
                                st.session_state.canon_display_expression = ""
                                st.session_state.canon_has_answer = False

                                st.session_state.pop("canon_error", None)

                            except Exception as error:

                                st.session_state.canon_error = str(error)

                        # MODE

                        elif main_label == "MODE":

                            st.session_state.canon_show_modes = (
                                not st.session_state.canon_show_modes
                            )

                        # OTHER KEYS

                        else:

                            if st.session_state.canon_alpha:
                                selected = alpha_label

                            elif st.session_state.canon_shift:
                                selected = shift_label

                            else:
                                selected = main_label

                            # SPECIAL CONVERSIONS

                            conversions = {
                                "x⁻¹": "**(-1)",
                                "x²": "**2",
                                "x³": "**3",
                                "xʸ": "**(",
                                "√": "sqrt(",
                                "sin": "sin(",
                                "cos": "cos(",
                                "tan": "tan(",
                                "asin": "asin(",
                                "acos": "acos(",
                                "atan": "atan(",
                                "sqrt(": "sqrt(",
                                "log": "log(",
                                "ln": "ln(",
                                "10^(": "10**(",
                                "exp(": "exp(",
                                "n!": "factorial(",
                                "factorial(": "factorial(",
                                "%": "/100",
                                "(-)": "-",
                                "EXP": "*10**(",
                                "π": "pi",
                                "÷": "/",
                                "×": "*",
                                "−": "-"
                            }

                            selected = conversions.get(selected, selected)

                            # START A NEW EXPRESSION AFTER A RESULT

                            starts_new_expression = (
                                selected[0:1].isdigit()
                                or selected in [
                                    ".", "(", "pi", "e", "Ans",
                                    "sin(", "cos(", "tan(",
                                    "asin(", "acos(", "atan(",
                                    "sqrt(", "log(", "ln(",
                                    "factorial("
                                ]
                            )

                            if st.session_state.canon_has_answer:

                                if starts_new_expression:
                                    st.session_state.canon_expression = ""

                                else:
                                    st.session_state.canon_expression = (
                                        calculator_format_result(
                                            st.session_state.canon_answer
                                        )
                                    )

                                st.session_state.canon_display_expression = ""
                                st.session_state.canon_has_answer = False

                            st.session_state.canon_expression += selected

                            st.session_state.canon_shift = False
                            st.session_state.canon_alpha = False

                            st.session_state.pop("canon_error", None)

                        st.rerun()

    # -----------------------------------------------------
    # ERROR DISPLAY
    # -----------------------------------------------------

    if "canon_error" in st.session_state:

        st.error(st.session_state.canon_error)

        if st.button(
            "Dismiss Error",
            key="canon_dismiss_error"
        ):

            del st.session_state.canon_error
            st.rerun()

    # -----------------------------------------------------
    # CALCULATOR MODES
    # -----------------------------------------------------

    if st.session_state.canon_show_modes:

        st.divider()

        st.subheader("⚙️ Calculator Modes")

        st.info(
            "This calculator currently supports standard scientific "
            "calculations. Matrix, vector, statistics, and equation "
            "solver modes are not yet implemented."
        )

        if st.button("Close Modes", key="canon_close_modes"):

            st.session_state.canon_show_modes = False
            st.rerun()

    # -----------------------------------------------------
    # CALCULATION HISTORY
    # -----------------------------------------------------

    st.divider()

    st.subheader("📜 Calculation History")

    if st.session_state.canon_history:

        for item in st.session_state.canon_history[:15]:

            st.markdown(
                f"**{item['expression']}** = `{item['answer']}`"
            )

        if st.button("🗑️ Clear History", key="canon_clear_history"):

            st.session_state.canon_history = []
            st.rerun()

    else:

        st.caption("Your calculation history will appear here.")

    # -----------------------------------------------------
    # MEMORY AND VARIABLES
    # -----------------------------------------------------

    st.divider()

    with st.expander("🧠 Memory and Variables"):

        for variable, value in st.session_state.canon_variables.items():

            st.write(
                f"**{variable}:** {calculator_format_result(value)}"
            )

        st.caption(
            "Variables can be used in expressions. "
            "They initially contain zero. M+ adds the current "
            "expression or answer to memory M."
        )

    # -----------------------------------------------------
    # FOOTER
    # -----------------------------------------------------

    st.caption(
        "Canon F-789SGA-inspired calculator | The Engineer's Hub"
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

    elif st.session_state.page == "NEXUS AI":
        nexus_ai_page()

    elif st.session_state.page == "Scientific Calculator":
        scientific_calculator_page()
        
    st.markdown("""
    <div class="footer">
        Developed by Gerald Brandon Angus Seriño<br>
        © 2026 All Rights Reserved
    </div>
    """, unsafe_allow_html=True)
