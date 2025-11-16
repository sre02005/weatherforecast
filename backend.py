import requests
api_key='2cf2d169e104be346ddfa5e7c37c03dc'
#watch day-30 or udemy for better understanding

def get_data(place,forcast_days=None,kind=None):
    url = f'http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={api_key}'
    response=requests.get(url)
    data=response.json()
    filtered_data=data['list']
    #len(filtered_data)=40, cause in a day 8 observation is made, atmost it provides 5 days which is 40 observation

    number_of_vlues=8*forcast_days
    #8 observations=1 day, 8* days
    filtered_data=filtered_data[:number_of_vlues]
    if kind=='Temperature':
        filtered_data=[observation['main']['temp'] for observation in filtered_data]
        #for each observation take temp from it
    if kind=='Sky':
        filtered_data=[observation['weather'][0]['main'] for observation in filtered_data]
        #for each observation take weather from it
    return filtered_data
if __name__=='__main__':
    print(get_data('Bengaluru',2,'Temperature'))