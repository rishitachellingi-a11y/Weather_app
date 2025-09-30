import requests
import streamlit as st
from dotenv import load_dotenv
import os
from datetime import datetime, timedelta

# --------------------------
# Load API Key from .env
# --------------------------
load_dotenv()  # Make sure .env file exists
API_KEY = os.getenv("API_KEY")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

if not API_KEY:
    st.error("API key not found! Please add it to a .env file as API_KEY")
    st.stop()  # Stop execution if no key

# --------------------------
# Streamlit CSS for background
# --------------------------
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(to right, #74ebd5, #ACB6E5);
        font-family: 'Arial';
    }
    .stApp {
        background: linear-gradient(to bottom, #89f7fe, #66a6ff);
        border-radius: 15px;
        padding: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------
# UI
# --------------------------
st.title("🌍 Weather App")
st.write("Check real-time weather conditions 🌦️")

city = st.text_input("🏙️ Enter city name:")

# --------------------------
# Fetch & Display Weather
# --------------------------
if city:
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url, timeout=10).json()
    except requests.RequestException as e:
        st.error(f"Network error: {e}")
        st.stop()

    if response.get("cod") == 200:
        main = response.get("main", {})
        weather_list = response.get("weather", [{}])
        weather = weather_list[0] if weather_list else {}
        wind = response.get("wind", {})

        # Extract data safely
        temp = main.get("temp", "N/A")
        humidity = main.get("humidity", "N/A")
        description = weather.get("description", "N/A").title()
        condition = weather.get("main", "N/A")
        wind_speed = wind.get("speed", "N/A")

        # Map condition to emoji
        icons = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Drizzle": "🌦️",
            "Thunderstorm": "⛈️",
            "Snow": "❄️",
            "Mist": "🌫️"
        }
        icon = icons.get(condition, "🌍")

        # Display metrics
        st.subheader(f"Weather in {city.title()} {icon}")
        st.metric("🌡️ Temperature", f"{temp} °C")
        st.metric("💧 Humidity", f"{humidity} %")
        st.metric("💨 Wind Speed", f"{wind_speed} m/s")
        st.write(f"☁️ Condition: {description}")

        # Optional: sunrise/sunset in local time
        sys_info = response.get("sys", {})
        timezone_offset = response.get("timezone", 0)
        sunrise = sys_info.get("sunrise")
        sunset = sys_info.get("sunset")
        if sunrise and sunset:
            sunrise_time = datetime.utcfromtimestamp(sunrise) + timedelta(seconds=timezone_offset)
            sunset_time = datetime.utcfromtimestamp(sunset) + timedelta(seconds=timezone_offset)
            st.write(f"🌅 Sunrise: {sunrise_time.strftime('%H:%M:%S')}")
            st.write(f"🌇 Sunset: {sunset_time.strftime('%H:%M:%S')}")

    else:
        st.error(f"Error: {response.get('message', 'City not found!')}")
