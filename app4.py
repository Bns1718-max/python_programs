import streamlit as st
st.title("MY PROFILE")
st.text_input(
    "Enter your name:"
)
st.number_input(
    "Enter your age:"
)
st.selectbox(
    "Choose your branch:",
    ["CSE","AI AND ML","DATA SCIENCE"]
)
java=st.checkbox("YOU KNOW JAVA:")
python=st.checkbox("YOU KNOW PYTHON:")
if(python):
    st.title("YOU KNOW PYTHON VERY WELL")
if java:
    st.title("YOU KNOW JAVA VERY WELL")