import os
import streamlit as st

# ---------------------------------------------------------
# Eshani Pandey - E-Portfolio
# ---------------------------------------------------------

st.set_page_config(
    page_title="Eshani Pandey | E-Portfolio",
    page_icon="📁",
    layout="wide"
)

# Simple styling
st.markdown("""
<style>
    .main-title {
        font-size: 42px;
        font-weight: 750;
        margin-bottom: 0;
    }
    .subtitle {
        color: #777777;
        font-size: 17px;
    }
    .section-label {
        color: #777777;
        font-size: 13px;
        letter-spacing: 2px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

PAGES = [
    "Home",
    "About",
    "Experience",
    "Projects",
    "Skills",
    "Certifications",
    "Beyond Academics",
    "Contact",
]

st.sidebar.title("ESHANI PANDEY")
st.sidebar.caption("MANAGEMENT · BUSINESS · CONTINUOUS LEARNING")
page = st.sidebar.radio("Navigate", PAGES)

# ---------------------------------------------------------
# HOME
# ---------------------------------------------------------
if page == "Home":
    left, right = st.columns([2, 1])

    with left:
        st.markdown('<p class="section-label">MANAGEMENT · BUSINESS · CONTINUOUS LEARNING</p>',
                    unsafe_allow_html=True)
        st.markdown('<p class="main-title">Eshani Pandey</p>', unsafe_allow_html=True)
        st.subheader("B.Com Graduate | MBA Student, FIIB")
        st.write(
            "Curious about how businesses work, how decisions are made, "
            "and how ideas turn into practical outcomes. I bring a foundation "
            "in commerce, hands-on exposure to accounting and operations, "
            "and a growing interest in data, finance and business problem-solving."
        )
        st.write("**Current programme:** MBA, Fortune Institute of International Business (FIIB), New Delhi")
        st.write("**Undergraduate:** Bachelor of Commerce, Lucknow University · 2025")
        st.write("**Based in:** Lucknow / New Delhi")

    with right:
        if os.path.exists("eshani-profile.jpg"):
            st.image("eshani-profile.jpg", use_container_width=True)
        elif os.path.exists("eshani-profile.png"):
            st.image("eshani-profile.png", use_container_width=True)
        else:
            st.info(
                "Add your professional photo to the main GitHub repository "
                "as `eshani-profile.jpg` or `eshani-profile.png`."
            )

    st.divider()
    st.subheader("Explore My E-Portfolio")
    st.write(
        "Use the navigation menu on the left to explore my education, "
        "experience, projects, skills, certifications and contact details."
    )

# ---------------------------------------------------------
# ABOUT
# ---------------------------------------------------------
elif page == "About":
    st.title("A Little About Me")
    st.write("A practical learner who enjoys connecting classroom concepts with real business situations.")

    col1, col2 = st.columns([1, 2])
    with col1:
        if os.path.exists("eshani-profile.jpg"):
            st.image("eshani-profile.jpg", use_container_width=True)
        elif os.path.exists("eshani-profile.png"):
            st.image("eshani-profile.png", use_container_width=True)
        else:
            st.info("Professional photograph: add eshani-profile.jpg to the repository.")

    with col2:
        st.header("Eshani Pandey")
        st.subheader("B.Com Graduate | MBA Student, FIIB")
        st.write(
            "I am a commerce graduate currently pursuing management studies "
            "at the Fortune Institute of International Business (FIIB), New Delhi. "
            "My academic background and internship experience have helped me build "
            "an understanding of accounting, business operations, documentation "
            "and data handling."
        )
        st.write(
            "During my learning journey, I have explored business analytics, "
            "cost analysis, regulatory compliance and international business exposure. "
            "I enjoy working with people, learning through new experiences and taking "
            "on responsibilities that help me grow."
        )
        st.write(
            "Outside academics, I enjoy music, singing, drawing, dancing and creating "
            "content. I have also participated in cultural activities and competitions, "
            "which have helped me become more confident and expressive."
        )

    st.divider()
    st.subheader("Education")
    st.markdown("""
    **MBA — In Progress**  
    Fortune Institute of International Business, New Delhi

    **Bachelor of Commerce — 2025**  
    Lucknow University

    **School — Completed 2022**  
    Holy Cross School, Ballia
    """)
    st.subheader("Career Interests")
    st.write("Finance · Business Operations · Analytics")

# ---------------------------------------------------------
# EXPERIENCE
# ---------------------------------------------------------
elif page == "Experience":
    st.title("Learning by Doing")
    st.write("Experience that strengthened my attention to detail, coordination and ownership.")

    with st.container(border=True):
        st.subheader("Account & Operations Intern")
        st.caption("Shyama Shyam Service Centre, Lucknow · December 2025 – May 2026")
        st.markdown("""
        - Supported day-to-day operations, including billing, documentation,
          inventory coordination and record management.
        - Prepared operational records and reports and coordinated administrative processes.
        - Built practical skills in accuracy, organisation, analytical thinking and problem-solving.
        """)

    with st.container(border=True):
        st.subheader("Additional Experience")
        st.caption("Volunteer · Tutor · Pet Sitter")
        st.markdown("""
        - Supported community initiatives and event logistics for local programmes.
        - Helped students strengthen their academic understanding through tutoring.
        - Balanced multiple responsibilities, developing reliability and time management.
        """)

# ---------------------------------------------------------
# PROJECTS
# ---------------------------------------------------------
elif page == "Projects":
    st.title("Projects & Learning Experiences")
    st.write(
        "A selection of academic and applied work. Each project is organised "
        "around its purpose, process and outcome."
    )

    projects = [
        {
            "category": "DATA ANALYTICS",
            "title": "Amazon Sales Data Analysis",
            "purpose": "Understand patterns in product ratings and pricing-related variables.",
            "process": "Data cleaning, exploratory analysis, visualisation and regression modelling.",
            "outcome": "Developed an analytical notebook and model comparison for the project.",
            "evidence": "Notebook/report link to be added."
        },
        {
            "category": "COST & OPERATIONS",
            "title": "Sunil Bakery Cost Analysis",
            "purpose": "Understand and interpret the bakery's cost structure.",
            "process": "Reviewed the Excel cost sheet and connected the figures with the presentation.",
            "outcome": "Built a clearer understanding of cost analysis and managerial decision-making.",
            "evidence": "Excel workbook and presentation link to be added."
        },
        {
            "category": "REGULATORY COMPLIANCE",
            "title": "RBI Regulations & Financial Services",
            "purpose": "Understand the practical role of regulatory compliance.",
            "process": "Reviewed RBI regulatory themes, including digital lending, card directions and data protection.",
            "outcome": "Developed a structured understanding of compliance topics for further research.",
            "evidence": "Presentation and meeting notes link to be added."
        },
        {
            "category": "GLOBAL IMMERSION",
            "title": "Malaysia Global Immersion — Sustainability & Design Thinking",
            "purpose": "Learn in an international academic and cultural environment.",
            "process": "Attended sessions and collaborated on a Clean Delhi presentation and sustainability/design-thinking work.",
            "outcome": "Gained exposure to cross-cultural teamwork and global perspectives.",
            "evidence": "Presentation, photographs and reflection link to be added."
        },
    ]

    for project in projects:
        with st.container(border=True):
            st.caption(project["category"])
            st.subheader(project["title"])
            st.markdown("**PURPOSE**")
            st.write(project["purpose"])
            st.markdown("**PROCESS**")
            st.write(project["process"])
            st.markdown("**OUTCOME**")
            st.write(project["outcome"])
            st.caption("Evidence: " + project["evidence"])

# ---------------------------------------------------------
# SKILLS
# ---------------------------------------------------------
elif page == "Skills":
    st.title("Skills & Tools")
    st.write(
        "Skills and tools are listed separately and reflect the experience "
        "and learning shown in this portfolio."
    )

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Skills")
        st.markdown("""
        - Financial Accounting
        - Data Analysis
        - Basic Taxation
        - Business Communication
        - Problem Solving
        - Decision Making
        - Time Management
        - Team Collaboration
        - Documentation
        - Operational Coordination
        - Attention to Detail
        """)
    with col2:
        st.subheader("Tools & Platforms")
        st.markdown("""
        - Microsoft Excel
        - Google Colab
        - Python (project use)
        - Canva
        - AI productivity tools
        - Google Cloud learning
        """)

    st.info(
        "Tool proficiency is developing; project-specific evidence should be "
        "reviewed alongside each skill."
    )

# ---------------------------------------------------------
# CERTIFICATIONS
# ---------------------------------------------------------
elif page == "Certifications":
    st.title("Learning Beyond the Classroom")
    st.write(
        "Selected certificates and simulations. Add the actual certificate "
        "PDF links when the documents are ready."
    )

    certificates = [
        ("EY Technology Risk Virtual Job Simulation", "Forage · May 2026"),
        ("Deloitte Cyber Job Simulation", "Forage · May 2026"),
        ("TCS iON Career Edge — Generative AI Essentials", "TCS iON · June 2026"),
        ("Introduction to Soft Skills", "TCS iON · May 2026"),
        ("AI Tools & ChatGPT Workshop", "Be10X · May 2026"),
        ("Accounting Foundations: Managerial Accounting", "LinkedIn Learning · December 2026"),
        ("McKinsey Forward Program", "McKinsey & Company"),
        ("Trust and Security with Google Cloud", "Google Cloud · 2026"),
        ("Introduction to MS Excel", "Microsoft & Simplilearn · 2026"),
    ]

    for name, issuer in certificates:
        with st.container(border=True):
            st.subheader(name)
            st.caption(issuer)
            st.write("Certificate link/document to be added.")

# ---------------------------------------------------------
# BEYOND ACADEMICS
# ---------------------------------------------------------
elif page == "Beyond Academics":
    st.title("Interests & Highlights")

    with st.container(border=True):
        st.subheader("Creative Interests")
        st.write(
            "Music, singing, drawing, dancing and content creation are important "
            "parts of my life. I have received recognition in singing and "
            "school-level painting competitions."
        )

    with st.container(border=True):
        st.subheader("People & Experiences")
        st.write(
            "I enjoy listening, spending time with people, exploring new places "
            "and learning from different perspectives. Volunteering and tutoring "
            "have helped me become more responsible and collaborative."
        )

# ---------------------------------------------------------
# CONTACT
# ---------------------------------------------------------
elif page == "Contact":
    st.title("Let's Connect")
    st.write(
        "I'm open to learning opportunities, meaningful conversations "
        "and opportunities to contribute."
    )

    st.markdown("**Email:** [eshanipandey29@gmail.com](mailto:eshanipandey29@gmail.com)")
    st.markdown("**Phone:** +91 85450 1285")
    st.markdown("**LinkedIn:** Add your LinkedIn profile URL here.")
    st.markdown("**Resume:** Add your resume PDF link here.")

    st.divider()
    st.subheader("Professional Interests")
    st.write("Finance · Business Operations · Analytics")

# Footer
st.divider()
st.caption("© 2026 Eshani Pandey · E-Portfolio")
st.caption("Built around the FIIB E-Portfolio Development Framework")
