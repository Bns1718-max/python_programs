import streamlit as st
st.text("Hi I am Bharath")

st.title("Images in Columns Example")


col1, col2, col3 = st.columns(3)

with col1:
    st.text("a cat")
    st.image=('https://share.google/VvCJOGwQUvmNcsw1A')
with col2:
    st.text("Krishna")
    st.image('https://share.google/lwLkUZtsbPCHV56In')

with col3:
    st.image("https://share.google/PXWgYnDwNBvXCu5KG")
    st.text('naanu')