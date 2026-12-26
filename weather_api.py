
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


def get_weather(city, country_code=None):

    city = city.strip()

    if not city:
        return None

    if not API_KEY:
        raise ValueError("Weather API key not found in .env file.")

    # Handle Indian city spelling variations
    city_names = {
        "bangalore": "Bengaluru",
        "banglore": "Bengaluru",
        "bengaluru": "Bengaluru"
    }

    if country_code:
        country_code = country_code.strip().upper()

    if country_code == "IN" or country_code is None:
        city = city_names.get(city.lower(), city)

    # Prepare location query
    query = city

    if country_code:
        query = f"{city},{country_code}"

    # WeatherAPI forecast endpoint
    weather_url = "https://api.weatherapi.com/v1/forecast.json"

    weather_params = {
        "key": API_KEY,
        "q": query,
        "days": 5,
        "aqi": "no",
        "alerts": "no"
    }

    response = requests.get(
        weather_url,
        params=weather_params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    location = data["location"]
    current = data["current"]
    forecast_data = data["forecast"]["forecastday"]

    # Current weather condition
    condition = current["condition"]["text"]

    icon = current["condition"]["icon"]

    if icon.startswith("//"):
        icon = "https:" + icon

    # Prepare 5-day forecast
    forecast = []

    for day in forecast_data:

        day_condition = day["day"]["condition"]

        day_icon = day_condition["icon"]

        if day_icon.startswith("//"):
            day_icon = "https:" + day_icon

        forecast.append({

            "date": day["date"],

            "max_temp": day["day"]["maxtemp_c"],

            "min_temp": day["day"]["mintemp_c"],

            "condition": day_condition["text"],

            "icon": day_icon

        })

    # Sunrise and sunset
    astro = forecast_data[0]["astro"]

    return {

        "city": location["name"],

        "country": location["country"],

        "country_code": country_code or "",

        "temperature": current["temp_c"],

        "humidity": current["humidity"],

        "wind_speed": current["wind_kph"],

        "pressure": current["pressure_mb"],

        "condition": condition,

        "icon": icon,

        "sunrise": astro["sunrise"],

        "sunset": astro["sunset"],

        "forecast": forecast

    }


# Test WeatherAPI
if __name__ == "__main__":

    result = get_weather("Tokyo", "JP")

    if result:

        print("\nCURRENT WEATHER")

        print("City:", result["city"])
        print("Country:", result["country"])
        print("Temperature:", result["temperature"], "°C")
        print("Condition:", result["condition"])
        print("Humidity:", result["humidity"], "%")
        print("Wind Speed:", result["wind_speed"], "km/h")
        print("Pressure:", result["pressure"], "hPa")
        print("Sunrise:", result["sunrise"])
        print("Sunset:", result["sunset"])

        print("\n5-DAY WEATHER FORECAST")

        for day in result["forecast"]:

            print("\nDate:", day["date"])
            print("Condition:", day["condition"])
            print("Maximum:", day["max_temp"], "°C")
            print("Minimum:", day["min_temp"], "°C")

    else:

        print("City not found.")
