import streamlit as st
st.caption("STUDENT MARKS PERFORMANCE:")
a=st.text_input("Enter your name:")
st.write(f"HI {a}.")
b=st.number_input("Enter your java marks:")
c=st.number_input("Enter your python marks:")
d=st.number_input("Enter your c marks:")
e=(b+c+d)/300*100
if e>=90:
    st.write(f"Congratulations you got {e} marks.")
    st.caption("DISTINCTION")
elif e>=80:
    st.write(f"Congratulations you got {e} marks.")
    st.caption("FIRST CLASS")
elif e>=60:
    st.write(f"Congratulations you got {e} marks.")
    st.caption("Second class")
else:
    st.write("TRY ONE MORE TIME")
    st.header("NEVER GIVE UP")
