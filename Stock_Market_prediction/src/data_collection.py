import yfinance as yf
import os

def fetch_stock_data(symbol="RELIANCE.NS", start="2001-11-12", end="2026-01-06"):
    data = yf.download(symbol, start=start, end=end)

    os.makedirs("data/raw", exist_ok=True)
    file_path = f"data/raw/{symbol}_stock_data.csv"
    data.to_csv(file_path)

    print(" Data downloaded and saved to:", file_path)
    return file_path


if __name__ == "__main__":
    fetch_stock_data()
