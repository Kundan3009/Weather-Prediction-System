
# WEATHER PREDICTION SYSTEM
## BCA Data Science Project Report

---

# 1. TITLE PAGE

**PROJECT TITLE**

WEATHER PREDICTION SYSTEM

A Project Report Submitted in Partial Fulfilment of the Requirements for the Degree of Bachelor of Computer Applications (BCA).

**Submitted By:**

Name: Kundan Lakhani

Course: Bachelor of Computer Applications

College: St. Anthony's College

Academic Year: 2026–2027

**Project Guide:**

Name: ______________________

---

# 2. CERTIFICATE

This is to certify that the project entitled "Weather Prediction System" has been successfully developed and submitted by Kundan Lakhani, a student of Bachelor of Computer Applications.

This project is submitted as part of the academic requirements for the BCA programme.

Project Guide Signature: ______________

Head of Department: __________________

Date: _______________________________

College Seal: _________________________

---

# 3. DECLARATION

I hereby declare that the project entitled "Weather Prediction System" is my original academic work developed as part of my Bachelor of Computer Applications programme.

The project has been developed using Python, Flask, HTML, CSS, APIs and Machine Learning concepts.

I have completed this project under the guidance of my project supervisor.

Student Name: Kundan Lakhani

Signature: __________________

Date: ______________________

---

# 4. ACKNOWLEDGEMENT

I would like to express my sincere gratitude to my college and project guide for their support and guidance during the development of this project.

I would also like to thank my teachers and friends for their valuable suggestions.

Finally, I thank my family for their encouragement and support throughout the project.

---

# 5. ABSTRACT

The Weather Prediction System is a web-based Data Science project developed using Python and Machine Learning.

The main purpose of this project is to provide current weather information and a five-day weather forecast for cities around the world.

The system uses the Open-Meteo API to collect weather information such as temperature, humidity, wind speed, atmospheric pressure, sunrise and sunset.

It also uses a Random Forest Regressor Machine Learning algorithm to predict temperature based on humidity, wind speed and atmospheric pressure.

The application is developed using Flask, HTML and CSS. Matplotlib is used to display weather forecast information through graphs.

This project demonstrates the practical application of web development, API integration, data visualization and Machine Learning.

---

# 6. INTRODUCTION

Weather information is important in our daily lives. People use weather information for travel, agriculture, education and other activities.

The Weather Prediction System is designed to provide weather information through a simple web application.

Users can enter a city name and select a country to view weather information.

The application also provides a five-day forecast and a temperature prediction using Machine Learning.

The system combines web technologies and Data Science concepts in one application.

---

# 7. PROBLEM STATEMENT

People need updated weather information to plan their daily activities.

Searching for weather information from different sources can be inconvenient.

The objective of this project is to develop a simple web-based application that displays weather information and demonstrates temperature prediction using Machine Learning.

---

# 8. OBJECTIVES

The main objectives are:

1. To develop a web-based weather application.
2. To provide worldwide city search functionality.
3. To display current weather information.
4. To provide a five-day weather forecast.
5. To display temperature information through graphs.
6. To show sunrise and sunset timings.
7. To implement a Machine Learning model for temperature prediction.
8. To understand API integration using Python.
9. To create a user-friendly dashboard.

---

# 9. HARDWARE AND SOFTWARE REQUIREMENTS

## Hardware Requirements

- Computer or Laptop
- Minimum 4 GB RAM
- Internet Connection
- Keyboard and Mouse

## Software Requirements

- Operating System: macOS / Windows
- Programming Language: Python
- Code Editor: Visual Studio Code
- Frontend: HTML and CSS
- Backend: Flask
- Machine Learning: Scikit-learn
- Data Processing: Pandas and NumPy
- Data Visualization: Matplotlib
- API: Open-Meteo
- Browser: Google Chrome

---

# 10. SYSTEM ARCHITECTURE

The system follows a simple web application architecture.

## Working Flow

1. User opens the web application.
2. User enters a city name.
3. User selects a country.
4. Flask receives the user input.
5. The Weather API fetches weather information.
6. The application processes the received data.
7. The dashboard displays current weather and forecast.
8. Matplotlib generates a temperature graph.
9. The user can enter weather parameters for ML prediction.
10. The Random Forest model predicts temperature.
11. The result is displayed on the web page.

## Architecture Flow

User
  |
  v
HTML and CSS Interface
  |
  v
Flask Application
  |
  +----------------------+
  |                      |
  v                      v
Weather API          ML Model
  |                      |
  v                      v
Weather Data       Temperature Prediction
  |                      |
  v                      v
Dashboard             Result Page
  |
  v
Temperature Graph

---

# 11. METHODOLOGY

The project is developed using the following steps.

## Step 1: Data Collection

Weather information is collected using the Open-Meteo API.

The API provides information such as:

- Temperature
- Humidity
- Wind Speed
- Atmospheric Pressure
- Weather Condition
- Sunrise and Sunset
- Daily Forecast

## Step 2: Data Processing

Pandas is used to handle and process the weather dataset.

The input features are prepared for Machine Learning.

## Step 3: Model Training

A Random Forest Regressor algorithm is used.

The model is trained using a sample weather dataset.

Input Features:
- Humidity
- Wind Speed
- Pressure

Target Variable:
- Temperature

## Step 4: Model Prediction

The trained model receives the input values and predicts temperature.

## Step 5: Web Application Development

Flask is used to connect the frontend and backend.

HTML and CSS are used to create the dashboard.

## Step 6: Data Visualization

Matplotlib is used to generate a five-day temperature graph.

---

# 12. IMPLEMENTATION

The project contains the following main files.

## app.py

This file manages the Flask application and its routes.

It handles city searches, weather information and Machine Learning predictions.

## weather_api.py

This file connects the application with the Open-Meteo API.

It retrieves current weather information and the five-day forecast.

## model.py

This file trains the Random Forest Regressor model using the sample weather dataset.

The trained model is saved using Joblib.

## index.html

This file provides the main weather dashboard.

## result.html

This file displays the Machine Learning prediction result.

## style.css

This file controls the design, layout, colours and responsiveness of the application.

## weather.csv

This file contains the sample dataset used for Machine Learning training.

---

# 13. RESULTS AND OUTPUT

The Weather Prediction System successfully demonstrates the following features:

1. Worldwide city search.
2. Country selection.
3. Current weather information.
4. Temperature and humidity display.
5. Wind speed and atmospheric pressure.
6. Sunrise and sunset timings.
7. Five-day weather forecast.
8. Temperature graph.
9. Dynamic dashboard background.
10. Machine Learning temperature prediction.

The Machine Learning prediction page displays the predicted temperature and model information.

The project has been tested with different city and country selections.

**Note:** The ML model uses a small synthetic demonstration dataset. Its predictions should not be treated as accurate real-world weather forecasts.

## Screenshots

Insert your actual project screenshots here:

- Screenshot 1: Main Dashboard
- Screenshot 2: Country Selection
- Screenshot 3: Five-Day Forecast
- Screenshot 4: Temperature Graph
- Screenshot 5: ML Prediction Result

---

# 14. LIMITATIONS

1. The Machine Learning model uses a small sample dataset.
2. Prediction accuracy is limited by the training data.
3. Internet connectivity is required to fetch live weather information.
4. Weather information depends on the availability of the external API.
5. The system is designed mainly as an academic demonstration project.

---

# 15. FUTURE ENHANCEMENTS

The project can be improved in the future by adding:

1. A larger real-world weather dataset.
2. More advanced Machine Learning algorithms.
3. Weather alerts and notifications.
4. Interactive weather maps.
5. User login and registration.
6. Historical weather analysis.
7. More detailed weather visualizations.
8. Mobile application support.

---

# 16. CONCLUSION

The Weather Prediction System demonstrates the use of Python, Flask, APIs, Data Science and Machine Learning.

The project provides current weather information and a five-day weather forecast for different cities.

It also demonstrates temperature prediction using the Random Forest Regressor algorithm.

Through this project, I gained practical knowledge of Python programming, API integration, web development, data visualization and Machine Learning.

Overall, this project helped me understand how Data Science concepts can be applied to develop a real-world style web application.

---

# 17. REFERENCES

1. Python Documentation - https://docs.python.org/
2. Flask Documentation - https://flask.palletsprojects.com/
3. Open-Meteo API - https://open-meteo.com/
4. Pandas Documentation - https://pandas.pydata.org/docs/
5. Scikit-learn Documentation - https://scikit-learn.org/
6. Matplotlib Documentation - https://matplotlib.org/
7. HTML Documentation - https://developer.mozilla.org/
