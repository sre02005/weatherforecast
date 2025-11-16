import streamlit as st
import plotly.express as px
from backend import get_data
st.title("weather forecast for the  next days")

place=st.text_input('place',placeholder='enter the place')
days=st.slider(label='forecast days',min_value=1,max_value=5)
option=st.selectbox('select the data to view',
              ('Temperature','Sky'))

st.subheader(f'{option} of {place} for the upcoming {days} days!!')


filtered_data=get_data(place,days,option)