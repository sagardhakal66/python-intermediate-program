import requests
import json
from datetime import datetime
import os

CITIES = {
    "Kathmandu": {"lat": 27.7172, "lon": 85.3240},
    "Pokhara": {"lat": 28.2096, "lon": 83.9856},
    "Lalitpur": {"lat": 27.6640, "lon": 85.3188}
}
OUTPUT_FILE = "nepal_weather_history.json"

WEATHER_DESC = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Drizzle: Light",
    53: "Drizzle: Moderate",
    55: "Drizzle: Dense",
    61: "Rain: Slight",
    63: "Rain: Moderate",
    65: "Rain: Heavy",
    80: "Rain showers: Slight",
    81: "Rain showers: Moderate",
    82: "Rain showers: Violent",
    95: "Thunderstorm"
}

def fetch_weather(city, lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if "current_weather" not in data:
            return {"city": city, "error": "Weather data not found"}

        weather = data["current_weather"]
        temp = weather["temperature"]
        wind_speed = weather["windspeed"]
        wind_dir = weather["winddirection"]
        condition = WEATHER_DESC.get(weather["weathercode"], "Unknown")

        return {
            "city": city,
            "temperature": temp,
            "wind_speed": wind_speed,
            "wind_direction": wind_dir,
            "condition": condition,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except requests.exceptions.RequestException as e:
        return {"city": city, "error": str(e)}

def display_dashboard(cities_dict):
    weather_data = []
    for city, coords in cities_dict.items():
        weather = fetch_weather(city, coords["lat"], coords["lon"])
        weather_data.append(weather)
        if "error" in weather:
            print(f"{weather['city']}: Error - {weather['error']}")
        else:
            print(f"{weather['city']}:")
            print(f"  Temperature: {weather['temperature']}°C")
            print(f"  Wind: {weather['wind_speed']} km/h, Direction: {weather['wind_direction']}°")
            print(f"  Condition: {weather['condition']}")
    return weather_data

def save_to_json_append(data, filename):
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                existing_data = json.load(file)
        except:
            existing_data = []
    else:
        existing_data = []

    existing_data.extend(data)

    try:
        with open(filename, "w") as file:
            json.dump(existing_data, file, indent=4)
        print(f"Weather report appended to {filename}")
    except Exception as e:
        print(f"Error saving to JSON: {e}")

if __name__ == "__main__":
    reports = display_dashboard(CITIES)
    save_to_json_append(reports, OUTPUT_FILE)