import streamlit as st
def main_image():
    st.title("Main page😎")
    st.sidebar.title("Side main😉")
def page_number2():
    st.title("Page number2🙄")
    st.sidebar.title("Side bar 2😙")
def page_number3():
    st.title("Page number3😢")
    st.sidebar.title("Bharath ")
page_names={'Main page':main_image,'page_number2':page_number2,'page_number3':page_number3}
selected_page=st.sidebar.selectbox("Select a page:",page_names.keys())
page_names[selected_page]()

