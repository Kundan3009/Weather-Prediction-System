
import os
import time
import requests
import joblib
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from flask import Flask, render_template, request
from weather_api import get_weather


app = Flask(__name__)

# Load ML model
model = joblib.load("models/weather_model.pkl")

# Weather cache: 10 minutes
weather_cache = {}
CACHE_DURATION = 600


def get_cached_weather(city, country_code=None):

    cache_key = (
        city.strip().lower(),
        (country_code or "").strip().upper()
    )

    current_time = time.monotonic()

    # Return cached data if available
    if cache_key in weather_cache:

        cached_data, saved_time = weather_cache[cache_key]

        if current_time - saved_time < CACHE_DURATION:
            print("Weather Cache: Using saved data")
            return cached_data

    # Fetch fresh weather
    print("Weather Cache: Fetching fresh data")

    weather_data = get_weather(city, country_code)

    if weather_data is not None:

        weather_cache[cache_key] = (
            weather_data,
            current_time
        )

    return weather_data


# Generate 5-day temperature graph
def create_temperature_graph(forecast):

    dates = [day["date"] for day in forecast]
    max_temp = [day["max_temp"] for day in forecast]
    min_temp = [day["min_temp"] for day in forecast]

    plt.figure(figsize=(10, 5))

    plt.plot(
        dates,
        max_temp,
        marker="o",
        linewidth=2,
        label="Maximum Temperature"
    )

    plt.plot(
        dates,
        min_temp,
        marker="o",
        linewidth=2,
        label="Minimum Temperature"
    )

    plt.title("5-Day Temperature Forecast")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")

    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.5)

    plt.xticks(rotation=30)
    plt.tight_layout()

    graph_path = os.path.join(
        app.static_folder,
        "temperature_chart.png"
    )

    plt.savefig(graph_path, dpi=120)
    plt.close()


# Home page
@app.route("/")
def home():

    return render_template("index.html")


# Weather route
@app.route("/weather", methods=["POST"])
def weather():

    city = request.form.get("city", "").strip()

    country_code = request.form.get(
        "country_code", ""
    ).strip()

    if not city:

        return render_template(
            "index.html",
            error="Please enter a city name.",
            selected_country=country_code
        )

    try:

        weather_data = get_cached_weather(
            city,
            country_code if country_code else None
        )

        if weather_data is None:

            return render_template(
                "index.html",
                error="City not found. Please try another city.",
                selected_country=country_code
            )

        create_temperature_graph(
            weather_data["forecast"]
        )

        return render_template(
            "index.html",
            weather=weather_data,
            chart_version=int(time.time()),
            selected_country=country_code
        )

    except requests.HTTPError as e:

        print("Weather HTTP Error:", e)

        if e.response is not None and e.response.status_code == 429:

            error_message = (
                "Weather service is temporarily busy. "
                "Please try again later."
            )

        else:

            error_message = (
                "Weather service is unavailable. Please try again later."
            )

        return render_template(
            "index.html",
            error=error_message,
            selected_country=country_code
        )

    except requests.RequestException as e:

        print("Weather API Error:", e)

        return render_template(
            "index.html",
            error="Unable to connect to weather service.",
            selected_country=country_code
        )

    except Exception as e:

        print("Error:", e)

        return render_template(
            "index.html",
            error="Something went wrong. Please try again.",
            selected_country=country_code
        )


# ML Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:

        humidity = float(request.form["humidity"])
        wind_speed = float(request.form["wind_speed"])
        pressure = float(request.form["pressure"])

        input_data = pd.DataFrame(
            [[humidity, wind_speed, pressure]],
            columns=[
                "humidity",
                "wind_speed",
                "pressure"
            ]
        )

        prediction = model.predict(input_data)[0]

        return render_template(
            "result.html",
            prediction=round(prediction, 2)
        )

    except Exception as e:

        print("Prediction Error:", e)

        return render_template(
            "index.html",
            error="Unable to predict temperature. Check your inputs."
        )


# Run Flask application
if __name__ == "__main__":

    app.run(debug=True)
