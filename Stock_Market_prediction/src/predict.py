import pandas as pd
import numpy as np
import joblib

def predict_future(days=30):
    # Load trained model
    model = joblib.load("models/linear_regression.pkl")

    # Load cleaned data
    data = pd.read_csv("data/processed/cleaned_data.csv")

    #  FIX: Remove non-numeric rows (like 'AAPL')
    data = data[pd.to_numeric(data['Close'], errors='coerce').notnull()]
    data['Close'] = data['Close'].astype(float)

    # Take last N days data
    last_prices = data[['Close']].values[-days:]

    # Predict future prices
    predictions = model.predict(last_prices)

    print("Future Stock Price Predictions:")
    for i, price in enumerate(predictions, 1):
        print(f"Day {i}: ₹{round(price, 2)}")

if __name__ == "__main__":
    predict_future()
