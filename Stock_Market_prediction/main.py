from src.data_collection import fetch_stock_data
from src.data_preprocessing import preprocess_data
from src.train_model import train_model
from src.predict import predict_future
from src.visualize import plot_prediction

# Step 1: Fetch data
file_path = fetch_stock_data()

# Step 2: Preprocess data
cleaned_file = preprocess_data(file_path)

# Step 3: Train model
train_model(cleaned_file)

# Step 4: Predict future prices
predict_future()

# Step 5: Plot graph
plot_prediction()
