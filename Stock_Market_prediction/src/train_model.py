import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib
import os

def train_model(data_file):
    print("Training started...")

    # Load data
    data = pd.read_csv(data_file)
    print("Data loaded")

    #  Fix non-numeric Close values
    data = data[pd.to_numeric(data['Close'], errors='coerce').notnull()]
    data['Close'] = data['Close'].astype(float)

    # Create prediction column
    data['Prediction'] = data['Close'].shift(-30)
    data.dropna(inplace=True)

    X = data[['Close']].values
    y = data['Prediction'].values

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)

    accuracy = model.score(X_test, y_test)
    print("Accuracy:", round(accuracy * 100, 2), "%")

    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/linear_regression.pkl")

    print("Model saved in models/linear_regression.pkl")
