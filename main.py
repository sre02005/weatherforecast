import streamlit as st
import plotly.express as px
from backend import get_data
st.title("weather forecast for the  next days")

place=st.text_input('place',placeholder='enter the place')
days=st.slider(label='forecast days',min_value=1,max_value=5)
option=st.selectbox('select the data to view',
              ('Temperature','Sky'))

st.subheader(f'{option} of {place} for the upcoming {days} days!!')

if place:
    filtered_data = get_data(place, days)
    if filtered_data==0:
        st.subheader('there  is  no such cities')
    else:
        if option == 'Temperature':
            temperature = [observation['main']['temp']/10 for observation in filtered_data]

            # for each observation take temp from it
            dates=[observation['dt_txt'] for observation in filtered_data]

            figure=px.scatter(x=dates,y=temperature,labels={'x':'dates','y':'temperature'})
            st.plotly_chart(figure)
        if option == 'Sky':
            sky_conditions= [observation['weather'][0]['main'] for observation in filtered_data]
            # for each observation take weather from it
            img_data={'Clouds':'images/cloud.png',
                      'Rain':'images/rain.png',
                      'Clear':'images/clear.png'}
            raw_dates = [observation['dt_txt'] for observation in filtered_data]

            images=[img_data[condition] for condition in sky_conditions]
            st.image(images,width=100)





