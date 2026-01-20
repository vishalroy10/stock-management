# Stock Market Prediction App

## Objective
The objective of this project is to predict future stock prices using
Machine Learning (Linear Regression) based on historical stock market data.
The project follows a complete pipeline including data collection,
data preprocessing, model training, prediction, and visualization.

---

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- yFinance
- Joblib
- Streamlit

---

## Features
- Automatic download of historical stock data
- Data cleaning and preprocessing
- Machine Learning model training using Linear Regression
- Prediction of future stock prices (next 30 days)
- Graph visualization of actual vs predicted prices
- Prediction graph saved as an image in the `output/` folder
- Trained model saved as a `.pkl` file
- Simple web interface using Streamlit

---

## Project Structure

Stock_Market_Prediction/
├── app/
│ └── app.py # Streamlit web app
├── data/
│ ├── raw/ # Raw stock data
│ └── processed/ # Cleaned data
├── models/
│ └── linear_regression.pkl # Trained ML model
├── notebooks/
│ └── exploration.ipynb # Data analysis notebook
├── output/
│ └── stock_prediction.png # Saved prediction graph
├── src/
│ ├── data_collection.py # Download stock data
│ ├── data_preprocessing.py # Data cleaning
│ ├── train_model.py # Model training
│ ├── predict.py # Future prediction
│ ├── visualize.py # Graph generation & saving
│ └── main.py # Main pipeline runner
├── requirements.txt
└── README.md


---

## How to Run the Project

### Step 1: Install Dependencies
```bash
- pip install -r requirements.txt
