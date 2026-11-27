import streamlit as st
a=st.text_input("Enter your college name:")
if a:
    st.write("YOU BELONGS TO:",a)

b=st.text_input("Enter your name:")
if b:
    st.write("YOUR NAME IS:",b)
else:
    st.write("PLEASE ENTER YOUR NAME.")
c=st.number_input("Enter your cell number:")
if (c>10):
    st.write("Invalid number.Please enter a valid numer.")
else:
    st.write("YOUR CONTACTING NUMBER IS :",c)