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
        "units": "metric"  # Celcius
    }
    
    try:
        # Execute the GET request
        response = requests.get(base_url, params=query_params)
        
        # Verify if the request was successful (HTTP Status 200)
        if response.status_code == 200:
            weather_data = response.json()
            
            # Parse localized weather attributes
            city = weather_data["name"]
            temp = weather_data["main"]["temp"]
            condition = weather_data["weather"][0]["description"]
            humidity = weather_data["main"]["humidity"]
            windspeed = weather_data["wind"]["speed"]*3.6 # for km / h
            latitude = weather_data["coord"]["lat"]
            longitude = weather_data["coord"]["lon"]
            
            print(f"Weather in {city}:")
            print(f" - Temperature: {temp}°C")
            print(f" - Humidity: {humidity}%")
            print(f" - Wind: {windspeed:.2f} km/h")
            print(f" - Condition: {condition.capitalize()}")
            print(f" - Latitude: {latitude}")
            print(f" - Longitude: {longitude}")

        else:
            print(f"Error: Unable to fetch data. Status Code {response.status_code}")
            print(response.json().get("message", "Unknown error instance."))
            
    except Exception as e:
        print(f"An error occurred: {e}")

get_weather(city, api_key)