
import requests


def get_weather(city, country_code=None):

    city = city.strip().lower().rstrip(" .")

    if not city:
        return None

    # Convert country code to uppercase
    if country_code:
        country_code = country_code.strip().upper()

    # Handle Indian city spelling variations
    city_names = {
        "bangalore": "Bengaluru",
        "banglore": "Bengaluru",
        "bengaluru": "Bengaluru"
    }

    # Apply Indian spelling correction only for India
    if country_code == "IN" or country_code is None:
        city = city_names.get(city, city)

    # Worldwide city search
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"

    geo_params = {
        "name": city,
        "count": 10,
        "language": "en",
        "format": "json"
    }

    if country_code:
        geo_params["countryCode"] = country_code

    geo_response = requests.get(
        geo_url,
        params=geo_params,
        timeout=15
    )

    geo_response.raise_for_status()

    geo_data = geo_response.json()
    results = geo_data.get("results", [])

    if not results:
        return None

    # Select matching city
    place = results[0]

    latitude = place["latitude"]
    longitude = place["longitude"]

    # Get current weather and 5-day forecast
    weather_url = "https://api.open-meteo.com/v1/forecast"

    weather_params = {
        "latitude": latitude,
        "longitude": longitude,

        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "wind_speed_10m,"
            "surface_pressure,"
            "weather_code"
        ),

        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "weather_code,"
            "sunrise,"
            "sunset"
        ),

        "forecast_days": 5,
        "timezone": "auto"
    }

    weather_response = requests.get(
        weather_url,
        params=weather_params,
        timeout=15
    )

    weather_response.raise_for_status()

    weather_data = weather_response.json()

    current = weather_data["current"]
    daily = weather_data["daily"]

    # Weather descriptions
    def get_weather_description(code):

        if code == 0:
            return "Clear Sky"

        elif code in [1, 2, 3]:
            return "Partly Cloudy"

        elif code in [45, 48]:
            return "Foggy"

        elif code in [51, 53, 55, 56, 57]:
            return "Drizzle"

        elif code in [61, 63, 65, 66, 67]:
            return "Rain"

        elif code in [71, 73, 75, 77]:
            return "Snow"

        elif code in [80, 81, 82]:
            return "Rain Showers"

        elif code in [85, 86]:
            return "Snow Showers"

        elif code in [95, 96, 99]:
            return "Thunderstorm"

        else:
            return "Unknown"

    # Weather icons
    def get_weather_icon(code):

        if code == 0:
            return "☀️"

        elif code in [1, 2, 3]:
            return "⛅"

        elif code in [45, 48]:
            return "🌫️"

        elif code in [51, 53, 55, 56, 57]:
            return "🌦️"

        elif code in [61, 63, 65, 66, 67]:
            return "🌧️"

        elif code in [71, 73, 75, 77]:
            return "❄️"

        elif code in [80, 81, 82]:
            return "🌦️"

        elif code in [85, 86]:
            return "🌨️"

        elif code in [95, 96, 99]:
            return "⛈️"

        else:
            return "🌤️"

    # Prepare 5-day forecast
    forecast = []

    for i in range(len(daily["time"])):

        code = daily["weather_code"][i]

        forecast.append({

            "date": daily["time"][i],

            "max_temp": daily["temperature_2m_max"][i],

            "min_temp": daily["temperature_2m_min"][i],

            "condition": get_weather_description(code),

            "icon": get_weather_icon(code)

        })

    # Current weather code
    current_code = current["weather_code"]

    # Return weather information
    return {

        "city": place["name"],

        "country": place.get("country", "Unknown"),

        "country_code": place.get("country_code", ""),

        "temperature": current["temperature_2m"],

        "humidity": current["relative_humidity_2m"],

        "wind_speed": current["wind_speed_10m"],

        "pressure": current["surface_pressure"],

        "condition": get_weather_description(current_code),

        "icon": get_weather_icon(current_code),

        "sunrise": daily["sunrise"][0],

        "sunset": daily["sunset"][0],

        "forecast": forecast

    }


# Test the Weather API
if __name__ == "__main__":

    result = get_weather("Tokyo", "JP")

    if result:

        print("\nCURRENT WEATHER")

        print("City:", result["city"])

        print("Country:", result["country"])

        print("Country Code:", result["country_code"])

        print("Temperature:", result["temperature"], "°C")

        print("Condition:", result["condition"])

        print("Weather Icon:", result["icon"])

        print("Humidity:", result["humidity"], "%")

        print("Wind Speed:", result["wind_speed"], "km/h")

        print("Pressure:", result["pressure"], "hPa")

        print("Sunrise:", result["sunrise"])

        print("Sunset:", result["sunset"])

        print("\n5-DAY WEATHER FORECAST")

        for day in result["forecast"]:

            print("\nDate:", day["date"])

            print("Icon:", day["icon"])

            print("Condition:", day["condition"])

            print("Maximum:", day["max_temp"], "°C")

            print("Minimum:", day["min_temp"], "°C")

    else:

        print("City not found.")
