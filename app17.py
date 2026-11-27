import streamlit  as st
st.caption("COURSE FEEDBACK FORM")
a=st.text_input("Enter your name:")
st.write(f"HI {a}.WELCOME TO OUR FEEDBACK FORM.GIVE YOUR VALUABLE FEEDBACK")
b = st.selectbox(
    "Select your department",
    ['AI AND ML', 'ME', 'DS', 'CSE', 'EC', 'EEE']
)
st.write(f"HEY {a}.YOU ARE FROM {b}.")
c=st.slider("Overall course rating(1-10)",min_value=0,max_value=10,value=5)
v=st.button("Submit")
if v:
    st.write("YOU ARE SUBMITTED THE FORM")