import requests
import os

def get_weather(city: str):
    api_key = os.getenv("WEATHER_API_KEY")
    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if response.status_code != 200:
            return f"Sorry, I could not find weather for '{city}'. Please try again."

        weather_desc = data["weather"][0]["description"].title()
        temp = data["main"]["temp"]

        return f"🌤 Weather in {city}:\n- {weather_desc}\n- Temperature: {temp}°C"

    except Exception:
        return "Sorry, I couldn't retrieve weather information. Please try again later."
