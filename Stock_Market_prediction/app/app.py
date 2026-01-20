import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.title("Stock Market Prediction App")

model = joblib.load("models/linear_regression.pkl")
data = pd.read_csv("data/processed/cleaned_data.csv")

days = st.slider("Predict next N days", 1, 60, 30)

last_prices = np.array(data[['Close']])[-days:]
predictions = model.predict(last_prices)

st.subheader("Predicted Prices")
st.write(predictions)

st.line_chart(predictions)
