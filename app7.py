
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="CIT North Campus | College Website",
    page_icon="🎓",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #f4f7fb;
}
.hero {
    background: linear-gradient(120deg, #102a56, #1769aa);
    padding: 55px 30px;
    border-radius: 18px;
    color: white;
    text-align: center;
}
.hero h1 {
    font-size: 42px;
    color: white;
}
.hero p {
    font-size: 18px;
    color: #e4efff;
}
.card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.07);
    margin-bottom: 15px;
}
.footer {
    text-align: center;
    padding: 20px;
    color: #64748b;
}
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🎓 CIT North Campus")
st.sidebar.caption("College Information Portal")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "About Us",
        "Departments",
        "Facilities",
        "Admissions",
        "Student Corner",
        "Contact Us"
    ]
)

# HOME PAGE
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CIT North Campus</h1>
        <p>Learn • Innovate • Lead</p>
        <p>Building Knowledge, Skills and Future Leaders</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.title("Explore Our College")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>🎓 Quality Education</h3>
        <p>Focus on academic excellence and practical learning.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>💻 Innovation</h3>
        <p>Encouraging technology, research and creativity.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
        <h3>🚀 Career Growth</h3>
        <p>Developing skills for professional opportunities.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Why Choose Our College?")
    st.write("""
    - Student-focused learning environment
    - Technical and practical education
    - Innovation and project development
    - Workshops and extracurricular activities
    """)

# ABOUT PAGE
elif page == "About Us":

    st.title("About Our College")

    st.write("""
    Cambridge Institute of Technology North Campus is the college
    featured in this student-developed website project.

    This portal is designed to provide students and visitors with
    information about academics, departments, facilities and activities.
    """)

    st.subheader("Our Vision")
    st.write("To encourage learning, innovation and responsible leadership.")

    st.subheader("Our Mission")
    st.write("""
    - Provide quality education.
    - Encourage research and innovation.
    - Develop technical and professional skills.
    - Support overall student development.
    """)

# DEPARTMENTS PAGE
elif page == "Departments":

    st.title("Academic Departments")

    departments = {
        "Department": [
            "Computer Science and Engineering",
            "Artificial Intelligence and Machine Learning",
            "Electronics and Communication Engineering",
            "Information Science and Engineering",
            "Mechanical Engineering",
            "Civil Engineering"
        ],
        "Focus Area": [
            "Programming and Software",
            "AI, ML and Data Science",
            "Electronics and Communication",
            "Information Technology",
            "Design and Manufacturing",
            "Construction and Infrastructure"
        ]
    }

    df = pd.DataFrame(departments)

    st.dataframe(df, use_container_width=True, hide_index=True)

    selected = st.selectbox(
        "Explore a department",
        departments["Department"]
    )

    st.success(f"You selected: {selected}")

# FACILITIES PAGE
elif page == "Facilities":

    st.title("Campus Facilities")

    facilities = [
        ("📚 Library", "Learning resources and academic references."),
        ("💻 Computer Labs", "Practical programming and technical learning."),
        ("🔬 Laboratories", "Hands-on experiments and innovation."),
        ("🏏 Sports", "Physical activities and student development."),
        ("📶 Internet", "Digital learning and online resources."),
        ("🏢 Classrooms", "Academic learning spaces.")
    ]

    for name, description in facilities:
        st.markdown(f"""
        <div class="card">
        <h3>{name}</h3>
        <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

# ADMISSIONS PAGE
elif page == "Admissions":

    st.title("Admission Enquiry")

    st.write("Fill in the form  to submit an admission enquiry.")

    with st.form("admission_form"):

        name = st.text_input("Student Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")

        course = st.selectbox(
            "Select Course",
            [
                "CSE",
                "AI and Machine Learning",
                "ECE",
                "ISE",
                "Mechanical Engineering",
                "Civil Engineering"
            ]
        )

        submitted = st.form_submit_button("Submit Enquiry")

        if submitted:
            if name.strip() and email.strip() and phone.strip():
                st.success("Enquiry submitted successfully!")
                st.write("Student:", name)
                st.write("Course:", course)
                st.info("Demo form: connect a database or backend to permanently save enquiries.")
            else:
                st.error("Please fill in all the fields.")

# STUDENT CORNER
elif page == "Student Corner":

    st.title("Student Corner")

    st.subheader("Student Activities")

    st.markdown("""
    - Technical Workshops
    - Hackathons
    - Coding Competitions
    - Cultural Events
    - Sports Activities
    - Student Projects
    """)

    st.subheader("Student Project Showcase")

    project = st.text_input("Enter your project name")

    if st.button("Show Project"):
        if project.strip():
            st.success(f"Project: {project}")
        else:
            st.warning("Enter a project name first.")

# CONTACT PAGE
elif page == "Contact Us":

    st.title("Contact Us")

    st.write("Have a question? Send us an enquiry.")

    with st.form("contact_form"):

        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message")

        submit = st.form_submit_button("Send Message")

        if submit:
            if name.strip() and email.strip() and message.strip():
                st.success("Your message has been submitted!")
                st.info("Demo only: connect an email service or database to receive messages.")
            else:
                st.error("Please complete all fields.")

# FOOTER
st.divider()

st.markdown("""
<div class="footer">
    <h4>CIT North Campus</h4>
    <p>College Website Project | Developed using Python and Streamlit</p>
    <p>Learning • Innovation • Excellence</p>
</div>
""", unsafe_allow_html=True)
