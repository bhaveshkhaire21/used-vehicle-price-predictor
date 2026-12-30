from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import pandas as pd

app = Flask(__name__)
CORS(app)

# -------------------- 1. LOAD MODELS --------------------
try:
    with open("car_price_model.pkl", "rb") as f:
        car_model = pickle.load(f)
    print("Car model loaded successfully!")
except Exception as e:
    print(f"Error loading car model: {e}")

try:
    with open("bike_price_model.pkl", "rb") as f:
        bike_model = pickle.load(f)
    print("Bike model loaded successfully!")
except Exception as e:
    print(f"Error loading bike model: {e}")

# -------------------- 2. CAR PRICE API --------------------
@app.route("/predict_car", methods=["POST"]) #translation and processing
def predict_car():
    try:
        data = request.json
        df = pd.DataFrame([data], columns=["Brand", "Year", "Mileage", "Fuel_Type", "Engine_CC"])
        price = car_model.predict(df)[0]
        return jsonify({"price": round(float(price), 2)})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# -------------------- 3. BIKE PRICE API --------------------
@app.route("/predict_bike", methods=["POST"])
def predict_bike():
    try:
        data = request.json
        df_input = pd.DataFrame([data], columns=["brand", "year", "mileage", "engine", "fuel"])
        price = bike_model.predict(df_input)[0]
        return jsonify({"price": round(float(price), 2)})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# -------------------- 4. SERVER START --------------------
if __name__ == "__main__":
    # Optional: test predictions before starting server
    test_car = {
        "Brand": "Maruti",
        "Year": 2022,
        "Mileage": 22.3,
        "Fuel_Type": "Petrol",
        "Engine_CC": 1197
    }

    test_bike = {
        "brand": "Honda",
        "year": 2016,
        "mileage": 8323,
        "engine": 150,
        "fuel": "Petrol"
    }

    test_car_df = pd.DataFrame([test_car], columns=["Brand", "Year", "Mileage", "Fuel_Type", "Engine_CC"])
    test_bike_df = pd.DataFrame([test_bike], columns=["brand", "year", "mileage", "engine", "fuel"])

    print("Test Car Prediction:", car_model.predict(test_car_df)[0])
    print("Test Bike Prediction:", bike_model.predict(test_bike_df)[0])

    app.run(debug=True)
