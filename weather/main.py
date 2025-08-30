import requests

city_name = input('Enter City Name : ')
api_key = 'b46b6c4a1311958457b6a41ac751d03c'
url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}'

json_data = requests.get(url)
data = json_data.json()

if data['cod'] == 200:
    # main
    main = data['main']

    temp = main['temp']
    c_temp = temp - 273.15
    round_c_temp = round(c_temp, 3)
    print(f'temp : {round_c_temp} c°')

    pressure = main['pressure']
    print(f'pressure : {pressure} hpa')

    humidity = main['humidity']
    print(f'humidity : {humidity}%')

    # weather
    weather = data['weather'][0]

    description = weather['description']
    print(f'weather is {description}')

elif data['cod'] == '404':
    print('city not found')
