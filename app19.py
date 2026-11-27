import streamlit as st
st.caption("COLLEGE APLLICATION FORM:")
a=st.text_input("Enter your name:")
st.write(f"HI {a}.WELCOME TO OUR COLLEGE")
b=st.number_input("Enter your SSLC marks:")
st.number_input("Enter your PUC marks:")
st.text_input("Enter your caste:")
st.text_input("Enter your hobbies:")
c=st.button("Submit")
if c:
    st.write("YOU ARE SUCCESFULLY SUBMIT THE FORM")