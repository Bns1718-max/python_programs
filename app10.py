import streamlit as st
st.markdown('#Data Elements')
st.text('Displaying metric')
st.metric(label='Temperature',value='35.8',delta='2.5')
st.metric(label='Temperature',value='34.5',delta='-4.5')
col1,col2,col3=st.columns(3)
col1.metric('Temperature','30.5','2.5')
col2.metric('wind speed','9kmph','-8%')
col3.metric('humidity','86%','4%')
if st.button('Monish'):
    st.write('Hi Monish')
else:
    st.write('Good bye Monish')
st.caption('Checkbox')
agree=st.checkbox('I agree')
if agree:
    st.write('😁'*20)