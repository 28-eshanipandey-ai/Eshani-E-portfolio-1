import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Eshani Pandey | E-Portfolio", page_icon="✨", layout="wide")
ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
.stApp{background:#fbf9f6;color:#252525}
.block-container{max-width:1100px;padding-top:2rem;padding-bottom:4rem}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
h1,h2,h3{color:#252525}
.kicker{color:#a94f5d;letter-spacing:.16em;font-size:.78rem;font-weight:700}
.hero{font-family:'Playfair Display',serif;font-size:clamp(3rem,7vw,5.4rem);line-height:1.02}
.sub{font-size:1.12rem;color:#615c58}
.card{background:white;border:1px solid #e9e2dc;border-radius:16px;padding:1rem 1.2rem;margin:.5rem 0}
.muted{color:#77736f}
.pill{display:inline-block;padding:.35rem .65rem;border:1px solid #e9e2dc;border-radius:99px;margin:.2rem;background:white;font-size:.86rem}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="kicker">MANAGEMENT · BUSINESS · CONTINUOUS LEARNING</div>', unsafe_allow_html=True)
st.markdown('<div class="hero">Eshani<br>Pandey</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">B.Com Graduate | MBA Student, FIIB</div>', unsafe_allow_html=True)
st.write("Curious about how businesses work, how decisions are made, and how ideas turn into practical outcomes. I bring a foundation in commerce, hands-on exposure to accounting and operations, and a growing interest in data, finance and business problem-solving.")
resume = ASSETS / "Eshani_Pandey_Resume.pdf"
if resume.exists():
    st.download_button("View Resume", resume.read_bytes(), file_name=resume.name, mime="application/pdf")
st.caption("FIIB, New Delhi · Current programme  |  B.Com · Commerce foundation  |  Lucknow · Based in")
st.markdown("---")

def heading(no, label, title, intro=None):
    st.markdown(f'<div class="kicker">{no} / {label.upper()}</div><h2>{title}</h2>', unsafe_allow_html=True)
    if intro: st.write(intro)

heading("01","About","A little about me","A practical learner who enjoys connecting classroom concepts with real business situations.")
st.write("I am a commerce graduate currently pursuing management studies at the Fortune Institute of International Business (FIIB), New Delhi. My academic background and internship experience have helped me build an understanding of accounting, business operations, documentation and data handling.")
st.write("During my learning journey, I have explored business analytics, cost analysis, regulatory compliance and international business exposure. I enjoy working with people, learning through new experiences and taking on responsibilities that help me grow.")
st.write("Outside academics, I enjoy music, singing, drawing, dancing and creating content. I have also participated in cultural activities and competitions, which have helped me become more confident and expressive.")
c1,c2,c3=st.columns(3)
for col, label, title, desc in [
(c1,"EDUCATION","MBA — In Progress","Fortune Institute of International Business"),
(c2,"UNDERGRADUATE","Bachelor of Commerce","Lucknow University · 2025"),
(c3,"SCHOOL","Holy Cross School, Ballia","Completed 2022")]:
    with col: st.markdown(f'<div class="card"><div class="kicker">{label}</div><b>{title}</b><br>{desc}</div>',unsafe_allow_html=True)
st.markdown('<div class="card"><b>CAREER INTERESTS</b><br>Finance · Business Operations · Analytics</div>',unsafe_allow_html=True)

st.markdown("---")
heading("02","Experience","Learning by doing","Experience that strengthened my attention to detail, coordination and ownership.")
st.markdown("""<div class="card"><div class="kicker">ACCOUNT & OPERATIONS INTERN</div><h3>Shyama Shyam Service Centre</h3><span class="muted">Lucknow · Dec 2025 – May 2026</span><ul><li>Supported day-to-day operations, including billing, documentation, inventory coordination and record management.</li><li>Prepared operational records and reports and coordinated administrative processes.</li><li>Built practical skills in accuracy, organisation, analytical thinking and problem-solving.</li></ul></div>
<div class="card"><div class="kicker">ADDITIONAL EXPERIENCE</div><h3>Volunteer · Tutor · Pet Sitter</h3><ul><li>Supported community initiatives and event logistics for local programmes.</li><li>Helped students strengthen their academic understanding through tutoring.</li><li>Balanced multiple responsibilities, developing reliability and time management.</li></ul></div>""",unsafe_allow_html=True)

st.markdown("---")
heading("03","Selected Work","Projects & learning experiences","A selection of academic and applied work. Each project is organised around its purpose, process and outcome, in line with the FIIB portfolio framework.")
projects=[
("DATA ANALYTICS","Amazon Sales Data Analysis","Analysed an e-commerce sales dataset to explore pricing, discounts, ratings and category-level patterns, and applied multiple linear regression as part of a business analytics project.","Understand patterns in product ratings and pricing-related variables.","Data cleaning, exploratory analysis, visualisation and regression modelling.","Developed an analytical notebook and model comparison for the project.","Evidence: notebook/report link to be added."),
("COST & OPERATIONS","Sunil Bakery Cost Analysis","Worked with a bakery cost sheet and presentation to understand cost components and how operational cost information supports business decisions.","Understand and interpret the bakery's cost structure.","Reviewed the Excel cost sheet and connected the figures with the presentation.","Built a clearer understanding of cost analysis and managerial decision-making.","Evidence: Excel workbook and presentation link to be added."),
("REGULATORY COMPLIANCE","RBI Regulations & Financial Services","Explored regulatory compliance in a financial-services context, focusing on how organisations interpret applicable requirements, identify gaps and coordinate implementation.","Understand the practical role of regulatory compliance.","Reviewed RBI regulatory themes, including digital lending, card directions and data protection.","Developed a structured understanding of compliance topics for further research.","Evidence: presentation and meeting notes link to be added."),
("GLOBAL IMMERSION","Malaysia Global Immersion — Sustainability & Design Thinking","Participated in an international academic immersion at Sunway Business School, including classroom learning, cultural exposure and a team presentation on sustainability-related challenges.","Learn in an international academic and cultural environment.","Attended sessions and collaborated on a Clean Delhi presentation and sustainability/design-thinking work.","Gained exposure to cross-cultural teamwork and global perspectives.","Evidence: presentation, photographs and reflection link to be added.")]
for cat,name,desc,purpose,process,outcome,evidence in projects:
    with st.expander(f"{cat} | {name}",expanded=True):
        st.write(desc)
        a,b,c=st.columns(3)
        a.markdown("**PURPOSE**"); a.write(purpose)
        b.markdown("**PROCESS**"); b.write(process)
        c.markdown("**OUTCOME**"); c.write(outcome)
        st.caption(evidence)

st.markdown("---")
heading("04","Skills & Tools","What I bring to the table","Skills and tools are listed separately, and reflect the experience and learning shown in this portfolio.")
skills=["Financial Accounting","Data Analysis","Basic Taxation","Business Communication","Problem Solving","Decision Making","Time Management","Team Collaboration","Documentation","Operational Coordination","Attention to Detail"]
tools=["Microsoft Excel","Google Colab","Python (project use)","Canva","AI productivity tools","Google Cloud learning"]
a,b=st.columns(2)
with a:
    st.markdown("**Skills**")
    st.markdown("".join(f'<span class="pill">{x}</span>' for x in skills),unsafe_allow_html=True)
with b:
    st.markdown("**Tools & platforms**")
    st.markdown("".join(f'<span class="pill">{x}</span>' for x in tools),unsafe_allow_html=True)
st.caption("Tool proficiency is developing; project-specific evidence should be reviewed alongside each skill.")

st.markdown("---")
heading("05","Certifications","Learning beyond the classroom","Selected certificates and simulations. Open a certificate to view the uploaded document.")
certs=[
("EY Technology Risk Virtual Job Simulation","Forage · May 2026"),
("Deloitte Cyber Job Simulation","Forage · May 2026"),
("TCS iON Career Edge — Generative AI Essentials","TCS iON · June 2026"),
("Introduction to Soft Skills","TCS iON · May 2026"),
("AI Tools & ChatGPT Workshop","Be10X · May 2026"),
("Accounting Foundations: Managerial Accounting","LinkedIn Learning · December 2026"),
("McKinsey Forward Program","McKinsey & Company · Certificate link/document to be added."),
("Trust and Security with Google Cloud","Google Cloud · 2026 · Certificate link/document to be added."),
("Introduction to MS Excel","Microsoft & Simplilearn · 2026 · Certificate link/document to be added.")]
for name,issuer in certs:
    st.markdown(f'<div class="card"><b>{name}</b><br><span class="muted">{issuer}</span></div>',unsafe_allow_html=True)

st.markdown("---")
heading("06","Beyond Academics","Interests & highlights")
a,b=st.columns(2)
a.markdown('<div class="card"><h3>Creative interests</h3>Music, singing, drawing, dancing and content creation are important parts of my life. I have received recognition in singing and school-level painting competitions.</div>',unsafe_allow_html=True)
b.markdown('<div class="card"><h3>People & experiences</h3>I enjoy listening, spending time with people, exploring new places and learning from different perspectives. Volunteering and tutoring have helped me become more responsible and collaborative.</div>',unsafe_allow_html=True)

st.markdown("---")
heading("07","Contact","Let's connect.")
st.write("I'm open to learning opportunities, meaningful conversations and opportunities to contribute.")
st.markdown("**Email:** [eshanipandey29@gmail.com](mailto:eshanipandey29@gmail.com)  \n**Phone:** +91 85450 1285  \n**LinkedIn:** Add your LinkedIn profile URL here.")
st.markdown("---")
st.caption("© 2026 Eshani Pandey · E-Portfolio | Built around the FIIB E-Portfolio Development Framework")
