# weather.py
import os
import requests
from dotenv import load_dotenv   # optional, loads .env if present

load_dotenv()  # safe: if .env exists it sets env variables

API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise SystemExit("ERROR: Set OPENWEATHER_API_KEY (env var or .env).")

BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {"q": city_name, "appid": API_KEY, "units": "metric"}
    try:
        resp = requests.get(BASE_URL, params=params, timeout=10)
    except requests.RequestException as e:
        return {"error": f"Network error: {e}"}

    # Prefer checking HTTP status, then JSON message
    if resp.status_code != 200:
        try:
            msg = resp.json().get("message", resp.text)
        except ValueError:
            msg = resp.text
        return {"error": f"API error ({resp.status_code}): {msg}"}

    try:
        data = resp.json()
        main = data["main"]
        weather = data["weather"][0]
        return {
            "city": data.get("name", city_name),
            "temperature": main.get("temp"),
            "humidity": main.get("humidity"),
            "description": weather.get("description").title(),
            "raw": data
        }
    except (ValueError, KeyError) as e:
        return {"error": f"Invalid response format: {e}"}

if __name__ == "__main__":
    city = input("Enter city name: ").strip()
    if not city:
        print("Please enter a city name.")
    else:
        result = get_weather(city)
        if "error" in result:
            print("Error:", result["error"])
        else:
            print(f"City: {result['city']}")
            print(f"Temperature: {result['temperature']}°C")
            print(f"Humidity: {result['humidity']}%")
            print(f"Weather: {result['description']}")
