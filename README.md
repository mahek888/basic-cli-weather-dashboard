# Basic Weather + AQI CLI Dashboard

A command-line Weather and Air Quality Dashboard built in Python using the OpenWeatherMap API.
This application fetches real-time weather and air quality data for cities around the world, stores recent searches locally using JSON, and handles errors gracefully.

---

## Features

* Current weather information:

  * Temperature
  * Feels-like temperature
  * Humidity
  * Wind speed
  * Weather condition

* Air Quality Index (AQI):

  * AQI values from 1–5
  * Human-readable AQI categories
  * Health advisories

* Search History:

  * Stores the last 5 searches in a JSON file
  * Displays the most recent search automatically when the app starts
  * Type `history` to view all saved searches

* Error Handling:

  * Invalid city names
  * Internet/network failures
  * API rate limits
  * Missing or incomplete API data

---

## Technologies Used

* Python3
* OpenWeatherMap API
* requests
* python-dotenv
* JSON

---

## Project Structure

```
cli-weather-app/
├── screenshots/
│   ├── ss1.png
│   ├── ss2.png
│   └── ss3.png
├── .env.example
├── .gitignore
├── README.md
└── main.py
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/mahek888/basic-cli-weather-dashboard
cd basic-cli-weather-dashboard
```

### 2. Install dependencies

```bash
pip install requests python-dotenv
```

### 3. Create your environment file

Create a `.env` file in the project directory.

Copy the contents of `.env.example`:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your OpenWeatherMap API key.

You can get a free API key from:
https://openweathermap.org/api

---

## Running the Application

```bash
python main.py
```

---

## Usage

### Search for a city

Example:

```
Enter city name: Mumbai
```

Output:

```
Weather in Mumbai:
 - Temperature: 30.75°C (Feels like 37.22°C)
 - Humidity: 71%
 - Wind: 23.51 km/h
 - Condition: Scattered clouds

Air Quality Index: 1 — Good
 - Advisory: Air quality is satisfactory. Enjoy normal outdoor activities.
```

---

### View Search History

Type:

```
history
```

The application will display the last 5 searches, including weather and AQI information.

---

## Screenshots

![Program Screenshot 1](screenshots/ss1.png)
![Program Screenshot 2](screenshots/ss2.png)
![Program Screenshot 3](screenshots/ss3.png)


---

