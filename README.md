
# Weather Prediction System

## 1. Introduction

The Weather Prediction System is a web-based Data Science project developed using Python, Flask and Machine Learning.

It provides current weather information and a five-day weather forecast for cities around the world.

It also uses a Machine Learning model to predict temperature based on humidity, wind speed and atmospheric pressure.

## 2. Objectives

- To display current weather information.
- To provide a five-day weather forecast.
- To support worldwide city searches.
- To display weather information using charts.
- To predict temperature using Machine Learning.
- To develop a user-friendly weather dashboard.

## 3. Technologies Used

- Python
- Flask
- HTML
- CSS
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Open-Meteo Weather API

## 4. Main Features

1. Worldwide City Search
2. Country Selection
3. Live Weather Information
4. Temperature Display
5. Humidity Information
6. Wind Speed
7. Atmospheric Pressure
8. Sunrise and Sunset
9. Five-Day Weather Forecast
10. Temperature Graph
11. Dynamic Background
12. ML Temperature Prediction

## 5. Machine Learning Algorithm

Algorithm: Random Forest Regressor

Input Features:
- Humidity
- Wind Speed
- Pressure

Target:
- Temperature

The model is trained using a sample weather dataset.

## 6. Project Structure

Weather_Prediction_System/
│
├── app.py
├── model.py
├── weather_api.py
├── requirements.txt
│
├── data/
│   └── weather.csv
│
├── models/
│   └── weather_model.pkl
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    ├── style.css
    └── temperature_chart.png

## 7. How to Run the Project

1. Open the project in VS Code.
2. Activate the virtual environment.
3. Install the required packages.
4. Run the model training file if needed.
5. Start the Flask application.

Command:

python app.py

Open the browser and visit:

http://127.0.0.1:5000/

## 8. Conclusion

The Weather Prediction System demonstrates the practical use of Python, web development, APIs, data visualization and Machine Learning.

It provides weather information through an interactive dashboard and demonstrates temperature prediction using a Random Forest model.

Note: The demonstration ML model uses a small synthetic dataset and is not intended for accurate real-world forecasting.
