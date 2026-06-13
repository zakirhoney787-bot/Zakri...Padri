import requests as req

def weather_get(city):
    API_KEY = "a4bf2473046de583863067f72fcff353"
    response=req.get('https://api.openweathermap.org/data/2.5/weather',params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
})  
    data=response.json()
    # print(data)
    if response.status_code!=200:
        print("Your request does not proceed!")

    else:
        print('City : ' ,data['name'])
        print('Temprature : ', data['main']['temp'])
        print('Condition : ', data['weather'][0]['description'])
        if q:=input('do you wanna know about windspeed and Humidity :\n')!='no':
            print("Humidity : ", data['main']['humidity'])
            print("Wind speed : ", data['wind']['speed'])
        

while True:
    city1=input('Enter your city name here :\n')
    weather_get(city1)

    ask=input('Do you want to continue buddy ?\n')
    if ask!='yes':
        break


# print(response.url)/de)
# print(response.text[:200])
# print(response.json())
# 
# print(data['name'])
# print(data['main']['temp'])
# print(data['main']['humidity'])
# print(data['weather'][0]['main'])
# print(data['weather'][0]['description'])