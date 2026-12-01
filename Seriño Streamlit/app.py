
import streamlit as st
from PIL import Image
from pathlib import Path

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

</style>
""", unsafe_allow_html=True)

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

    pages = [
        "Home",
        "About Me",
        "Educational Background",
        "Developer Profile"
    ]

    for page in pages:
        if st.sidebar.button(page, use_container_width=True):
            st.session_state.page = page
            st.rerun()

    st.sidebar.divider()

    if st.sidebar.button("Logout / Welcome Screen",
                         use_container_width=True):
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
            Hello, Gerald!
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

    st.markdown("""
    <h1 style="color:#ffffff !important;">
        👨‍💻 About Me
    </h1>
    <p style="color:#38bdf8 !important;">
        GET TO KNOW ME
    </p>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="
        background: linear-gradient(145deg, #162338, #1e293b);
        padding: 30px;
        border-radius: 20px;
        border: 1px solid #334e75;
        margin-top: 20px;
    ">

        <h2 style="
            color:#ffffff !important;
            font-size:28px;
        ">{NAME}</h2>

        <p style="
            color:#38bdf8 !important;
            font-weight:600;
        ">
            Aspiring Mechanical Engineer | Technology Enthusiast
        </p>

        <hr style="border-color:#334155;">

        <p style="
            color:#e2e8f0 !important;
            font-size:15px;
            line-height:2;
        ">
            Hello! My name is <b>{NAME}</b>. I am currently a sophomore
            student pursuing a Bachelor of Science in Mechanical
            Engineering at North Eastern Mindanao State University
            (NEMSU) - Bislig Campus.
        </p>

        <p style="
            color:#cbd5e1 !important;
            font-size:15px;
            line-height:2;
        ">
            My academic journey includes elementary education,
            the Special Program in the Arts (SPA) - Media Arts section
            during junior high school, and the Science, Technology,
            Engineering, and Mathematics (STEM) strand during senior
            high school.
        </p>

        <p style="
            color:#cbd5e1 !important;
            font-size:15px;
            line-height:2;
        ">
            I am interested in creativity, technology, engineering,
            innovation, and application development. I enjoy learning
            new things and exploring ideas that can help me grow
            academically and personally.
        </p>

        <p style="
            color:#cbd5e1 !important;
            font-size:15px;
            line-height:2;
        ">
            My goal is to continuously improve my knowledge and
            abilities while creating meaningful and practical solutions.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown("""
    <div style="
        background:#102b49;
        padding:18px;
        border-radius:14px;
        text-align:center;
        border:1px solid #334e75;
    ">
        <p style="
            color:#7dd3fc !important;
            font-weight:bold;
            letter-spacing:2px;
        ">
            ENGINEERING • INNOVATION • CREATIVITY
        </p>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# EDUCATIONAL BACKGROUND
# ==========================================

def education_page():

    st.markdown("""
    <h1 style="color:#ffffff !important;">
        🎓 Educational Background
    </h1>
    <p style="color:#38bdf8 !important;">
        MY ACADEMIC JOURNEY
    </p>
    """, unsafe_allow_html=True)

    education = [
        {
            "level": "Elementary Education",
            "school": "Mangagoy Hilltop Elementary School",
            "years": "2013–2019",
            "details": "Elementary Graduate",
            "icon": "🏫"
        },
        {
            "level": "Junior High School",
            "school": "Tabon Maximino Estrella National High School (TMENHS)",
            "years": "2019–2023",
            "details": "Special Program in the Arts (SPA) – Media Arts",
            "icon": "🎨"
        },
        {
            "level": "Senior High School",
            "school": "Tabon Maximino Estrella National High School (TMENHS)",
            "years": "2023–2025",
            "details": "Science, Technology, Engineering, and Mathematics (STEM)",
            "icon": "🔬"
        },
        {
            "level": "College Education",
            "school": "North Eastern Mindanao State University (NEMSU) – Bislig Campus",
            "years": "2025–Present",
            "details": "Bachelor of Science in Mechanical Engineering | Sophomore | BSME-2B",
            "icon": "⚙️"
        }
    ]

    for item in education:

        st.markdown(f"""
        <div style="
            background: linear-gradient(145deg, #162338, #1e293b);
            padding: 25px;
            border-radius: 18px;
            border: 1px solid #334e75;
            margin: 18px 0;
            border-left: 5px solid #38bdf8;
        ">

            <p style="
                color:#38bdf8 !important;
                font-size:13px;
                font-weight:bold;
                letter-spacing:2px;
            ">
                {item['years']}
            </p>

            <h2 style="
                color:#ffffff !important;
                font-size:23px;
            ">
                {item['icon']} {item['level']}
            </h2>

            <p style="
                color:#e2e8f0 !important;
                font-size:16px;
                font-weight:600;
            ">
                {item['school']}
            </p>

            <p style="
                color:#94a3b8 !important;
                font-size:14px;
                line-height:1.8;
            ">
                {item['details']}
            </p>

        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        background:#102b49;
        padding:18px;
        border-radius:14px;
        text-align:center;
        border:1px solid #334e75;
        margin-top:25px;
    ">
        <p style="
            color:#7dd3fc !important;
            font-weight:bold;
            letter-spacing:2px;
        ">
            LEARNING • GROWTH • EXCELLENCE
        </p>
    </div>
    """, unsafe_allow_html=True)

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
# MAIN APPLICATION
# ==========================================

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

    st.markdown("""
    <div class="footer">
        Developed by Gerald Brandon Angus Seriño<br>
        © 2026 All Rights Reserved
    </div>
    """, unsafe_allow_html=True)
