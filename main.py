# imports
from dotenv import load_dotenv
import os
import requests
import json
load_dotenv()

api_key = os.getenv("OPENWEATHER_API_KEY")


def load_history():
    try:
        with open("history.json", "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []

history = load_history()

if history:
    last = history[-1]

    print("\n===== Last Search =====\n")

    if last["success"]:
        print(f"✓ {last['city']}")
        print(
            f"Temperature: {last['temperature']}°C "
            f"(Feels like {last['feels_like']}°C)"
        )
        print(f"Humidity: {last['humidity']}%")
        print(f"Wind Speed: {last['wind_speed']:.2f} km/h")
        print(f"Condition: {last['condition']}")
        print(f"Air Quality Index: {last['aqi']} — {last['aqi_note']}")
        print(f"Advisory: {last['advisory']}")

    else:
        print(f"✗ {last['city']}")
        print(f"Error: {last['error']}")

    print("\n========================\n")

def save_history(history):
    with open('history.json', 'w') as file:
        json.dump(history, file, indent=4)


print('''
      ===============================
========= Weather & AQI Dashboard =========
      ===============================''')

print('''   
        Type a city name to search.
        Type 'history' to view your search history! (Upto last 5 searches)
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

            print("")
            print(f"Weather in {city}:")
            print(f" - Temperature: {temp}°C (Feels like {feels_like}°C)")
            print(f" - Humidity: {humidity}%")
            print(f" - Wind: {windspeed:.2f} km/h")
            print(f" - Condition: {condition.capitalize()}")
            # print(f" - Latitude: {latitude}")
            # print(f" - Longitude: {longitude}")

            return latitude, longitude, temp, feels_like, condition, humidity, windspeed, city

        else:
            if response.status_code == 404:
                print("Error: City not found. Please check the spelling and try again.")
                return "INVALID_CITY"
            elif response.status_code == 429:
                print("Error: API rate limit reached. Please try again later.")
                return None
            else:
                print(f"Error: Unable to fetch weather data (Status {response.status_code}).")
                return None
            
    except KeyError:
        print("Error: Incomplete data received from the weather service.")
        return None

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to OpenWeather. Please check your internet connection and try again.")
        return None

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
            if response.status_code == 429:
                print("Error: AQI API rate limit reached. Please try again later.")
            else:
                print("Error: Unable to fetch AQI data.")
            return None
    
    except KeyError:
        print("Error: Incomplete AQI data received.")
        return None

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to the AQI service.")
        return None

    return aqi, note, advisory

# ==================================================
if (city.lower() == "history"):
    history = load_history()

    print("\n===== Search History =====\n")

    if not history:
        print("No search history found.")

    else:
        for entry in history:
            if entry["success"]:
                print(f"✓ {entry['city']}")
                print(
                    f"Temperature: {entry['temperature']}°C "
                    f"(Feels like {entry['feels_like']}°C)"
                )
                print(f"Humidity: {entry['humidity']}%")
                print(f"Wind Speed: {entry['wind_speed']:.2f} km/h")
                print(f"Condition: {entry['condition']}")
                print(f"Air Quality Index: {entry['aqi']} — {entry['aqi_note']}")
                print(f"Advisory: {entry['advisory']}")

            else:
                print(f"✗ {entry['city']}")
                print(f"Error: {entry['error']}")

            print()

else:
    coords = get_weather(city, api_key)

    if coords == "INVALID_CITY":
        history = load_history()
        history.append({
            "city": city,
            "success": False,
            "error": "Invalid city name"
        })
        history = history[-5:]
        save_history(history)

    elif coords:
        latitude, longitude, temp, feels_like, condition, humidity, windspeed, city_name = coords
        
        aqi_data = get_aqi(latitude, longitude, api_key)

        if aqi_data:
            aqi, note, advisory = aqi_data
        else:
            print("Search could not be completed because AQI data was unavailable.")

        history = load_history()
        history.append({
            "city": city_name,
            "success": True,
            "temperature": temp,
            "feels_like": feels_like,
            "humidity": humidity,
            "wind_speed": windspeed,
            "condition": condition.capitalize(),
            "aqi": aqi,
            "aqi_note": note,
            "advisory": advisory
        })
        history=history[-5:]
        save_history(history)
