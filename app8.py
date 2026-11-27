import streamlit as st
import pandas as pd
st.markdown('Welcome to CITNC')

st.title("Bridge to the future")
st.text("Congratulations your choosing a best college in Bengaluru")
st.header("Hello CITNC Students")
st.subheader("Any enqueries about our college")
st.text('This is citnc')
st.caption('Wlcome to the wonderful campus')
#st.markdown("#HEY HI BHARATH")  #markdown for formatting the text
#st.markdown('##Bharath say HI to CITNC') 
#st.text("DIsplay my information")  #display something
#st.code('x=56')
#st.latex()  #displaying the math functions
st.divider()
st.write('DEPARTMENTS IN OUR COLLEGE:')
df = pd.DataFrame({
    'col1': [1, 2, 3, 4,5],
    'col2': ['AI AND ML', 'CSE', 'MECHANICAL', 'ECE', 'EEE']
})
st.write("Displaying the courses in our college",df)