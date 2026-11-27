import streamlit as st
st.header("STUDENT STUDY PERFORMANCE:")
n=st.text_input("Enter your name:")
st.text_input("Enter your USN:")
a=st.number_input("Enter marks for subject 1:")
b=st.number_input("Enter marks for subjecty 2:")
c=st.number_input("Enter marks for subject 3:")
d=st.number_input("Enter marjks for subject 4:")
e=st.number_input("Enter marks for subject 5:")
percentage=(a+b+c+d+e)/500*100
if percentage>=90:
    st.write(f"Hi {n}.You got Highest score with 'A+' Grade.")
elif percentage>=80:
    st.write(f"Hi {n}. You got first class marks with 'A' Grade.")
elif percentage>=60:
    st.write(f"Hi {n}.You got second class marks with 'B' Grade.")
elif percentage>=35:
    st.write(f"Hi {n}.Yougot just passing marks with 'C' Grade.")
else:
    st.write(f"Hi {a}.You are failed in this exam.Please try again Dude.'NEVER GIVE Up'.")
