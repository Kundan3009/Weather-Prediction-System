
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

import joblib
import os


def train_weather_model():

    # Load weather dataset
    data = pd.read_csv("data/weather.csv")

    # Select input features
    X = data[["humidity", "wind_speed", "pressure"]]

    # Select target variable
    y = data["temperature"]

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Create Machine Learning model
    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    # Train model
    model.fit(X_train, y_train)

    # Make predictions
    predictions = model.predict(X_test)

    # Evaluate model
    print("Model Training Completed!")
    print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))
    print("R2 Score:", r2_score(y_test, predictions))

    # Save trained model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/weather_model.pkl")

    print("Model saved successfully!")


if __name__ == "__main__":
    train_weather_model()
