import pandas as pd
import matplotlib.pyplot as plt
import joblib
import os

def plot_prediction():
    # Load cleaned data
    data = pd.read_csv("data/processed/cleaned_data.csv")

    # Remove non-numeric values (safety)
    data = data[pd.to_numeric(data['Close'], errors='coerce').notnull()]
    data['Close'] = data['Close'].astype(float)

    # Load trained model
    model = joblib.load("models/linear_regression.pkl")

    future_days = 30
    future_data = data[['Close']].values[-future_days:]
    predictions = model.predict(future_data)

    # Create output folder if not exists
    os.makedirs("output", exist_ok=True)

    # Plot graph
    plt.figure(figsize=(10, 5))
    plt.plot(data['Close'], label="Actual Price", color="blue")
    plt.plot(
        range(len(data) - future_days, len(data)),
        predictions,
        label="Predicted Price",
        linestyle="dashed",
        color="red"
    )

    plt.title("Stock Price Prediction")
    plt.xlabel("Days")
    plt.ylabel("Price")
    plt.legend()

    # 🔥 IMPORTANT LINE: SAVE GRAPH AS IMAGE
    plt.savefig("output/stock_prediction.png")

    # Show graph also
    plt.show()

    print("✅ Graph saved successfully at: output/stock_prediction.png")


if __name__ == "__main__":
    plot_prediction()
