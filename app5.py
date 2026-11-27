import streamlit as st
from pathlib import Path

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Bharath NS | Portfolio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: #090909;
    color: #F5F5F5;
}

section[data-testid="stSidebar"] {
    background: #141414;
    border-right: 1px solid #A88A48;
}

h1, h2, h3 {
    color: #D6AD55 !important;
}

p, li, label {
    color: #E5E5E5;
}

.gold-text {
    color: #D6AD55;
    font-weight: bold;
}

.hero {
    padding: 45px 30px;
    background: linear-gradient(135deg, #171717, #292010);
    border: 1px solid #A88A48;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 5px;
}

.hero p {
    font-size: 18px;
    color: #D6AD55;
}

.project-card {
    background: #171717;
    border: 1px solid #8C7139;
    padding: 22px;
    border-radius: 14px;
    margin-bottom: 18px;
    min-height: 160px;
}

.project-card h3 {
    color: #D6AD55;
}

a {
    color: #D6AD55 !important;
}

div.stButton > button {
    background: #D6AD55;
    color: #090909;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #F0D58E;
    color: black;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        "<h2 style='text-align:center;'>BHARATH NS</h2>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "About Me",
            "Skills",
            "Projects",
            "Education",
            "Contact"
        ]
    )

    st.markdown("---")

    st.markdown(
        "<p style='text-align:center;color:#D6AD55;'>"
        "Aspiring AI/ML Engineer"
        "</p>",
        unsafe_allow_html=True
    )


# ---------------- HOME PAGE ----------------

if page == "Home":

    col1, col2 = st.columns([1.5, 1])

    with col1:

        st.markdown("""
        <div class="hero">

        <p>WELCOME TO MY PORTFOLIO</p>

        <h1>Hi, I'm Bharath NS</h1>

        <h3>Aspiring AI/ML Engineer</h3>

        <p>
        Passionate about Python, Artificial Intelligence,
        Machine Learning and building innovative solutions.
        </p>

        </div>
        """, unsafe_allow_html=True)

        st.markdown("### Turning Ideas Into Intelligent Solutions")

        st.write(
            "I am an engineering student who loves learning "
            "new technologies, solving problems and creating "
            "projects that make a difference."
        )

    with col2:

        photo_path = Path("assets/profile.jpg")

        if photo_path.exists():
            st.image(str(photo_path), width=300)
        else:
            st.info("Add your profile.jpg inside the assets folder.")

    st.markdown("---")

    st.markdown("### Explore My Portfolio")

    c1, c2, c3 = st.columns(3)

    c1.metric("Projects", "04")
    c2.metric("Programming Languages", "03")
    c3.metric("Career Focus", "AI/ML")

    st.markdown(
        "<h3 style='text-align:center;'>"
        "Let's Build Something Amazing ✦"
        "</h3>",
        unsafe_allow_html=True
    )


# ---------------- ABOUT PAGE ----------------

elif page == "About Me":

    st.title("About Me")

    st.write("""
    Hello! I am Bharath NS, currently pursuing a
    Bachelor of Engineering in Artificial Intelligence
    and Machine Learning at Cambridge Institute of
    Technology, North Campus.

    I am passionate about technology, programming,
    Artificial Intelligence and Machine Learning.

    I enjoy exploring modern AI tools and developing
    innovative solutions. I consider myself a quick
    learner who is always ready to learn new skills.
    """)

    st.markdown("### My Career Goal")

    st.write("""
    My goal is to become an AI/ML Engineer and work
    with leading technology companies where I can
    contribute to real-world technological innovations.
    """)

    st.markdown("### Personal Strengths")

    st.write("""
    - Quick learner
    - Problem-solving mindset
    - Leadership skills
    - Continuous learning
    - Team collaboration
    """)


# ---------------- SKILLS PAGE ----------------

elif page == "Skills":

    st.title("My Technical Skills")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Programming Languages")

        st.write("🐍 Python")
        st.progress(0.65)

        st.write("☕ Java")
        st.progress(0.50)

        st.write("💻 C")
        st.progress(0.60)

    with col2:

        st.markdown("### AI & Technology")

        st.write("Machine Learning")
        st.progress(0.45)

        st.write("Generative AI")
        st.progress(0.70)

        st.write("Deep Learning")
        st.progress(0.35)

    st.markdown("---")

    st.markdown("### Tools & Technologies")

    st.write("""
    - VS Code
    - Git and GitHub
    - Streamlit
    - Google AI Studio
    - ChatGPT
    - Gemini
    """)

    st.caption(
        "Skill bars are initial self-assessment placeholders. "
        "Update them to reflect your actual proficiency."
    )


# ---------------- PROJECTS PAGE ----------------

elif page == "Projects":

    st.title("My Projects")

    st.write(
        "Here are four projects I am developing "
        "or showcasing as part of my technical journey."
    )

    projects = [
        (
            "01",
            "Landslide Risk Prediction",
            "An AI/ML project focused on predicting "
            "landslide risk using relevant environmental data.",
            "Python | Machine Learning"
        ),
        (
            "02",
            "Smart Patient Intake Care",
            "An intelligent patient intake system "
            "designed to simplify healthcare information collection.",
            "Python | AI | LLM | PostgreSQL"
        ),
        (
            "03",
            "Smart Helmet for Rider Safety",
            "A smart safety concept designed to improve "
            "rider safety using technology.",
            "IoT | Sensors | Programming"
        ),
        (
            "04",
            "Smart Local Tourism Portal",
            "A web platform to promote Karnataka tourism, "
            "local guides, homestays and cultural businesses.",
            "Python | Web Development"
        )
    ]

    for number, name, description, technology in projects:

        st.markdown(f"""
        <div class="project-card">

        <p class="gold-text">PROJECT {number}</p>

        <h3>{name}</h3>

        <p>{description}</p>

        <p style="color:#D6AD55;">
        {technology}
        </p>

        </div>
        """, unsafe_allow_html=True)


# ---------------- EDUCATION PAGE ----------------

elif page == "Education":

    st.title("Education")

    st.markdown("### Bachelor of Engineering")

    st.write("Artificial Intelligence and Machine Learning")

    st.write(
        "Cambridge Institute of Technology, North Campus"
    )

    st.markdown("---")

    st.markdown("### Academic Background")

    st.write("SSLC: 92%")
    st.write("PUC: 93%")
    st.write("2nd Semester SGPA: 9.7")

    st.caption(
        "Academic details are based on previously shared information."
    )


# ---------------- CONTACT PAGE ----------------

elif page == "Contact":

    st.title("Let's Connect!")

    st.write(
        "Have an idea, opportunity or project in mind? "
        "Feel free to connect with me."
    )

    st.markdown("### Contact Information")

    st.markdown(
        "📧 [Email Me](mailto:bharathnsnirvani@gmail.com)"
    )

    st.markdown(
        "💻 [GitHub Profile](https://github.com/bharathns17-ctrl)"
    )

    st.markdown(
        "🔗 [LinkedIn Profile]"
        "(https://www.linkedin.com/in/bharath-n-s-36847a442/)"
    )

    st.markdown("---")

    st.markdown("### Thank You For Visiting!")

    st.write("Looking forward to connecting with you.")

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#D6AD55;'>"
    "© 2026 Bharath NS | Designed with Python & Streamlit ✦"
    "</p>",
    unsafe_allow_html=True
)