import tkinter as tk
from tkinter.font import Font

import requests

# ==================== Settings ==================== #

color = '#d9d9d9'
window = tk.Tk()
window.geometry('251x270')
window.resizable(False, False)
window.configure(bg=color)

# ================= API Settings ================== #

api_key = 'b46b6c4a1311958457b6a41ac751d03c'

# ================= Variable ================== #

Error = tk.StringVar()
Temp = tk.StringVar()
Pressure = tk.StringVar()
Humidity = tk.StringVar()
Weather = tk.StringVar()

# ================= Functions ================== #


def send():
    city_name = CityEntry.get()
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}'
    json_data = requests.get(url)
    data = json_data.json()
    cod = data['cod']

    if cod == 200:
        Error.set('')
        # main
        main = data['main']

        temp = main['temp']
        c_temp = temp - 273.15
        round_c_temp = round(c_temp, 3)
        Temp.set(f'Temp : {round_c_temp} c°')

        pressure = main['pressure']
        Pressure.set(f'Pressure : {pressure} hpa')

        humidity = main['humidity']
        Humidity.set(f'humidity : {humidity}%')

        # weather
        weather = data['weather'][0]

        description = weather['description']
        Weather.set(f'Weather is {description}')

    elif cod == '404':
        Temp.set('')
        Pressure.set('')
        Humidity.set('')
        Weather.set('')
        Error.set('City Not Found !')
        ErrorLable.pack(pady=115)


# ==================== Widgets ==================== #

CityLable = tk.Label(window, text='Pleas Enter City Name : ', bg=color, font=Font(size=10))
CityLable.place(x=10, y=10)

CityEntry = tk.Entry(window, width=36, border='1px solid black')
CityEntry.place(x=14, y=40)

CityButton = tk.Button(window, width=30, text='Send', command=send)
CityButton.place(x=14, y=73)

ErrorLable = tk.Label(window, textvariable=Error, font=Font(size=10), bg=color)

tempLable = tk.Label(window, textvariable=Temp, font=Font(size=13), bg=color)
tempLable.place(x=20, y=115)

pressureLable = tk.Label(window, textvariable=Pressure, font=Font(size=13), bg=color)
pressureLable.place(x=20, y=145)

humidityLable = tk.Label(window, textvariable=Humidity, font=Font(size=13), bg=color)
humidityLable.place(x=20, y=175)

weatherLable = tk.Label(window, textvariable=Weather, font=Font(size=13), bg=color)
weatherLable.place(x=20, y=205)

# ====================== Open ====================== #

window.mainloop()
