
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

    try:

        weather_data = get_weather(
            city,
            country_code if country_code else None
        )

        if weather_data is None:

            return render_template(
                "index.html",
                error="City not found. Please try another city.",
                selected_country=country_code
            )

        # Generate temperature graph
        create_temperature_graph(
            weather_data["forecast"]
        )

        return render_template(
            "index.html",
            weather=weather_data,
            chart_version=int(time.time()),
            selected_country=country_code
        )

    except requests.RequestException as e:

        print("Weather API Error:", e)

        return render_template(
            "index.html",
            error="Unable to fetch weather. Please try again.",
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
