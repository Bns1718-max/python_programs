
import streamlit as st

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ BMI Calculator")
st.caption("Calculate your Body Mass Index")

a = st.number_input(
    "Enter your weight (kg):",
    min_value=0.0,
    value=0.0
)

b = st.number_input(
    "Enter your height (cm):",
    min_value=0.0,
    value=0.0
)

if st.button("Calculate BMI"):

    if a <= 0 or b <= 0:
        st.error("Please enter valid weight and height.")

    else:
        c = a / (b / 100) ** 2

        st.success(f"Your BMI is: {c:.2f}")

        if c < 18.5:
            st.warning("Underweight")

        elif c < 25:
            st.success("Normal weight")

        elif c < 30:
            st.warning("Overweight")

        else:
            st.error("Obesity range")

        st.caption(
            "BMI is a screening measure, not a diagnosis."
        )
