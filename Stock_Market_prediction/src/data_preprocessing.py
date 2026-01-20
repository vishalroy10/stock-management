import pandas as pd
import os

def preprocess_data(input_file):
    # Read CSV
    data = pd.read_csv(input_file)

    print("📌 Columns before processing:", data.columns)

    # Handle yfinance CSV properly
    # If Date is index-like (first unnamed column), rename it
    if 'Date' not in data.columns:
        data.rename(columns={data.columns[0]: 'Date'}, inplace=True)

    # Now safely select columns
    data = data[['Date', 'Close']]
    data.dropna(inplace=True)

    os.makedirs("data/processed", exist_ok=True)
    output_file = "data/processed/cleaned_data.csv"
    data.to_csv(output_file, index=False)

    print("✅ Data cleaned and saved to:", output_file)
    return output_file


if __name__ == "__main__":
    preprocess_data("data/raw/AAPL_stock_data.csv")
