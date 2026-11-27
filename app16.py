import streamlit as st
st.caption("STUDENT PROFILE DISPLAY")
a=st.text_input("PLEASE ENTER YOUR NAME:")
b=st.number_input("PLEASE ENTER YOUR CURRENT AGE:")
st.title("ONLINE APPLICATION")
st.header(a,"YOU ARE A AI AND ML STUDENT")
st.subheader(f"YOU ARE {b} YEARS OLD")
st.write("HI",a)
st.write(f"YOU ARE {b} YEARS OLD.")