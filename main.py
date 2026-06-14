# imports
from dotenv import load_dotenv
import os
import requests
load_dotenv()
api_key = os.getenv("OPENWEATHER_API_KEY")


print('''
      ===============================
========= Weather & AQI Dashboard =========
      ===============================
      ''')

city = input("Enter city name: ")

def get_weather(city_name, api_key):
    
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    # query parameters
    query_params = {
        "q": city_name,
        "appid": api_key,
        "units": "metric"  # for Celcius
    }
    
    try:
        # GET request
        response = requests.get(base_url, params=query_params)
        
        # if request was successful (code 200)
        if response.status_code == 200:
            weather_data = response.json()
            
            # Parse localized weather attributes
            city = weather_data["name"]
            temp = weather_data["main"]["temp"]
            feels_like = weather_data["main"]["feels_like"]
            condition = weather_data["weather"][0]["description"]
            humidity = weather_data["main"]["humidity"]
            windspeed = weather_data["wind"]["speed"]*3.6 # for km/h
            latitude = weather_data["coord"]["lat"]
            longitude = weather_data["coord"]["lon"]
            
            print(f"Weather in {city}:")
            print(f" - Temperature: {temp}°C (Feels like {feels_like}°C)")
            print(f" - Humidity: {humidity}%")
            print(f" - Wind: {windspeed:.2f} km/h")
            print(f" - Condition: {condition.capitalize()}")
            # print(f" - Latitude: {latitude}")
            # print(f" - Longitude: {longitude}")

            return latitude, longitude

        else:
            print(f"Error: Unable to fetch data. Status Code {response.status_code}")
            print(response.json().get("message", "Unknown error instance."))
            
    except Exception as e:
        print(f"An error occurred: {e}")

def get_aqi(latitude, longitude, api_key):

    base_url = "https://api.openweathermap.org/data/2.5/air_pollution"

    query_params = {
        "lat": latitude,
        "lon": longitude,
        "appid": api_key
    }

    try:
        # GET request
        response = requests.get(base_url, params=query_params)
        
        # if request was successful (code 200)
        if response.status_code == 200:
            aqi_data = response.json()
            aqi = aqi_data["list"][0]["main"]["aqi"]

            if aqi == 1:
                note = "Good"
                advisory = "Air quality is satisfactory. Enjoy normal outdoor activities."
            elif aqi == 2:
                note = "Fair"
                advisory = "Air quality is acceptable. Most people can continue normal activities."
            elif aqi == 3:
                note = "Moderate"
                advisory = "Sensitive individuals should reduce prolonged outdoor activity."
            elif aqi == 4:
                note = "Poor"
                advisory = "Limit prolonged outdoor exertion and consider staying indoors."
            elif aqi == 5:
                note = "Very Poor"
                advisory = "Avoid outdoor activity if possible. Follow local health guidance."
            else:
                note = "Unknown"
                advisory = "No advisory available."

            print(f"Air Quality Index: {aqi} — {note}")
            print(f" - Advisory: {advisory}")

        else:
            print(f"Error: Unable to fetch data. Status Code {response.status_code}")
            print(response.json().get("message", "Unknown error instance."))
            
    except Exception as e:
        print(f"An error occurred: {e}")


coords = get_weather(city, api_key)

if coords:
    latitude, longitude = coords
    get_aqi(latitude, longitude, api_key)