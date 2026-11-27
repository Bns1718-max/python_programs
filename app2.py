
import streamlit as st
import pandas as pd

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="BMW Experience",
    page_icon="🏎️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background-color: #07111f;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #101e31;
}

h1, h2, h3 {
    color: #4da6ff;
}

p, label {
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #142943;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #28527a;
}

.stButton button {
    background-color: #1677d2;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🏎️ BMW EXPERIENCE")
st.sidebar.write("Welcome to the BMW dashboard")

page = st.sidebar.radio(
    "Navigate",
    ["Home", "BMW Video", "Models", "Specifications", "About"]
)

# ---------------- HOME PAGE ----------------
if page == "Home":

    st.title("🏁 THE ULTIMATE BMW EXPERIENCE")
    st.subheader("Sheer Driving Pleasure")

    st.image(
        "https://images.unsplash.com/photo-1555215695-3004980ad54e",
        use_container_width=True
    )

    st.markdown("## Welcome to BMW")

    st.write(
        "Discover the performance, luxury, innovation "
        "and design of BMW automobiles."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Brand", "BMW")
    col2.metric("Founded", "1916")
    col3.metric("Headquarters", "Germany")

    st.markdown("---")
    st.subheader("Explore BMW")

    st.write(
        "Use the menu on the left to explore BMW videos, "
        "models and specifications."
    )


# ---------------- BMW VIDEO PAGE ----------------
elif page == "BMW Video":

    st.title("🎬 BMW IN MOTION")
    st.subheader("Experience the thrill of BMW driving!")

    st.markdown("### Watch your BMW Shorts video")

    st.components.v1.iframe(
        "https://www.youtube.com/embed/6_GIItfLQ9k",
        height=600,
        scrolling=False
    )

    st.success("Enjoy the BMW experience! 🏎️")


# ---------------- MODELS PAGE ----------------
elif page == "Models":

    st.title("🚘 EXPLORE BMW MODELS")

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            "https://images.unsplash.com/photo-1555215695-3004980ad54e",
            use_container_width=True
        )
        st.subheader("BMW 3 Series")
        st.write("A sporty sedan with premium comfort and performance.")

    with col2:
        st.image(
            "https://images.unsplash.com/photo-1556189250-72ba954cfc2b",
            use_container_width=True
        )
        st.subheader("BMW Luxury Range")
        st.write("Experience luxury, technology and elegant design.")

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:
        st.image(
            "https://images.unsplash.com/photo-1617531653332-bd46c24f2068",
            use_container_width=True
        )
        st.subheader("BMW Sports Design")
        st.write("Dynamic styling and thrilling road presence.")

    with col4:
        st.image(
            "https://images.unsplash.com/photo-1617814076367-b759c7d7e738",
            use_container_width=True
        )
        st.subheader("BMW Performance")
        st.write("Designed for an exciting driving experience.")


# ---------------- SPECIFICATIONS PAGE ----------------
elif page == "Specifications":

    st.title("⚙️ BMW SPECIFICATIONS")

    model = st.selectbox(
        "Choose a BMW model",
        ["BMW 3 Series", "BMW 5 Series", "BMW X5", "BMW M4"]
    )

    specifications = {
        "BMW 3 Series": {
            "Category": "Luxury Sedan",
            "Fuel Type": "Petrol / Diesel / Hybrid (varies by version)",
            "Drive": "Rear-wheel / All-wheel (varies by version)",
            "Focus": "Comfort and sporty performance"
        },
        "BMW 5 Series": {
            "Category": "Executive Sedan",
            "Fuel Type": "Petrol / Diesel / Hybrid (varies by version)",
            "Drive": "Rear-wheel / All-wheel (varies by version)",
            "Focus": "Luxury and technology"
        },
        "BMW X5": {
            "Category": "Luxury SUV",
            "Fuel Type": "Petrol / Diesel / Hybrid (varies by version)",
            "Drive": "All-wheel (varies by version)",
            "Focus": "Space and performance"
        },
        "BMW M4": {
            "Category": "Performance Coupe",
            "Fuel Type": "Petrol",
            "Drive": "Rear-wheel / All-wheel (varies by version)",
            "Focus": "High-performance driving"
        }
    }

    details = specifications[model]

    st.subheader(model)

    for key, value in details.items():
        st.write(f"**{key}:** {value}")

    st.info(
        "Specifications vary by model year, market and engine version. "
        "Check BMW's official website for exact details."
    )


# ---------------- ABOUT PAGE ----------------
elif page == "About":

    st.title("ℹ️ ABOUT BMW")

    st.image(
        "https://images.unsplash.com/photo-1552519507-da3b142c6e3d",
        use_container_width=True
    )

    st.subheader("Bayerische Motoren Werke")

    st.write("""
    BMW is a German luxury automobile and motorcycle manufacturer.

    The brand is known for:
    - Premium vehicle design
    - Driving performance
    - Innovative technology
    - Luxury and comfort
    - Engineering excellence
    """)

    st.markdown("---")

    st.write("**BMW – Sheer Driving Pleasure.**")
    st.caption("BMW Experience Dashboard | Created with Python and Streamlit")
