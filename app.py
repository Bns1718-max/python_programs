
import streamlit as st
from pathlib import Path

# PAGE CONFIGURATION
st.set_page_config(
    page_title="BMW | Ultimate Driving Experience",
    page_icon="🏎️",
    layout="wide"
)

# ASSET PATHS
ASSETS = Path(__file__).parent / "assets"
BMW_IMAGE = ASSETS / "bmw.jpg"
BMW_VIDEO = ASSETS / "bmw.mp4"

# PREMIUM CSS DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #080b12;
    color: white;
}

[data-testid="stSidebar"] {
    background-color: #101722;
}

.main-title {
    font-size: 58px;
    font-weight: 900;
    text-align: center;
    color: white;
    letter-spacing: 5px;
}

.subtitle {
    text-align: center;
    color: #b5c0ce;
    font-size: 19px;
    letter-spacing: 2px;
}

.blue-line {
    width: 100px;
    height: 4px;
    background: #1674d1;
    margin: 20px auto;
    border-radius: 5px;
}

.section-title {
    font-size: 32px;
    font-weight: bold;
    color: white;
}

.info-card {
    background: linear-gradient(145deg, #172335, #0d1420);
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #263c57;
    text-align: center;
    min-height: 145px;
}

.info-card h2 {
    color: #3b9cff;
}

.info-card p {
    color: #cbd5e1;
}

.stButton button {
    background: #1476d4;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
    padding: 12px 25px;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("🏎️ BMW EXPERIENCE")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "EXPLORE",
    ["Home", "BMW Video", "Specifications", "About BMW"]
)

st.sidebar.markdown("---")
st.sidebar.caption("THE ULTIMATE DRIVING MACHINE")

# HOME PAGE
if page == "Home":

    st.markdown(
        '<div class="main-title">BMW</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">THE ULTIMATE DRIVING EXPERIENCE</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="blue-line"></div>',
        unsafe_allow_html=True
    )

    # HERO IMAGE
    if BMW_IMAGE.exists():
        st.image(
            str(BMW_IMAGE),
            use_container_width=True
        )
    else:
        st.warning(
            "Add your BMW image as assets/bmw.jpg"
        )

    st.markdown(
        "<h2 style='text-align:center;'>"
        "DESIGNED TO MOVE YOU.</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; color:#aab7c8;'>"
        "Experience the perfect combination of luxury, "
        "performance, innovation and design."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    # FEATURE CARDS
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h2>🏁 PERFORMANCE</h2>
            <p>Powerful engineering and dynamic driving.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h2>💎 LUXURY</h2>
            <p>Premium comfort and sophisticated interiors.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <h2>⚡ INNOVATION</h2>
            <p>Advanced technology and modern design.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if st.button("🎬 Watch BMW Experience"):
        st.session_state["page"] = "BMW Video"
        st.rerun()

# BMW VIDEO PAGE
elif page == "BMW Video":

    st.markdown(
        '<div class="main-title">BMW IN MOTION</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">30 SECONDS OF PURE DRIVING EXCITEMENT</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="blue-line"></div>',
        unsafe_allow_html=True
    )

    if BMW_VIDEO.exists():
        st.video(
            str(BMW_VIDEO),
            autoplay=False,
            loop=False
        )

        st.success("Enjoy the BMW driving experience!")

    else:
        st.warning(
            "Please add a 30-second BMW video at "
            "assets/bmw.mp4"
        )

    st.markdown("""
    ### Experience the thrill.

    Every curve, every acceleration and every detail
    reflects the spirit of performance.
    """)

# SPECIFICATIONS PAGE
elif page == "Specifications":

    st.title("🏎️ BMW Performance")

    st.write("Explore the features of a BMW model.")

    st.info(
        "Specifications vary by model, engine and model year."
    )

    specs = {
        "Category": [
            "Engine",
            "Transmission",
            "Drivetrain",
            "Technology",
            "Interior"
        ],
        "Features": [
            "Model dependent",
            "Automatic / Manual",
            "RWD / AWD",
            "Advanced driver assistance",
            "Premium materials"
        ]
    }

    import pandas as pd

    st.dataframe(
        pd.DataFrame(specs),
        use_container_width=True,
        hide_index=True
    )

# ABOUT PAGE
elif page == "About BMW":

    st.title("About BMW")

    st.write("""
    BMW is a German automobile manufacturer known
    for luxury vehicles, performance engineering
    and innovative automotive technology.

    This website is a personal demonstration project
    built using Python and Streamlit.
    """)

    st.markdown(
        "### Sheer Driving Pleasure. 🏁"
    )

# FOOTER
st.markdown("---")

st.markdown(
    "<p style='text-align:center; color:#7d8da2;'>"
    "BMW EXPERIENCE | Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)

st.caption(
    "Independent demonstration project. "
    "Not affiliated with or endorsed by BMW."
)
