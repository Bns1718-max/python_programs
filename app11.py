import streamlit as st
st.caption('toggle')
on=st.toggle("Activate feature")
if on:
    st.write("feature is activated")
st.caption('SelectBox')
option=st.selectbox(
    'how would you like to contact:',
    ('Email','Phone number','Office code'))
st.write('Please you will contact me via:',option)

st.caption("text_Input")
title=st.text_input("Enter your fvrt movie name:")
st.write("Your fvrt movie is:",title)

st.caption('Number_input')
a=st.number_input("Enter your fvrt number:")
st.write("You are fvrt number is:",a)

