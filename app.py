import os
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
CORS(app)

# Correct path to your CSV
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "historical_data.csv")

# Load historical data
df = pd.read_csv(csv_path)
df.columns = df.columns.str.strip()  # Ensure no trailing spaces

# Make sure CSV has required columns
required_cols = {"GPA", "Attendance", "Risk"}
if not required_cols.issubset(df.columns):
    raise ValueError(f"CSV must contain columns: {required_cols}")

X = df[["GPA", "Attendance"]]
y = df["Risk"]

# Train a simple linear regression model
model = LinearRegression()
model.fit(X, y)

@app.route("/predict-risk", methods=["POST"])
def predict_risk():
    try:
        data = request.json
        gpa = float(data.get("gpa", 0))
        attendance = float(data.get("attendance", 0))
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid input"}), 400

    # Make prediction
    prediction = model.predict(np.array([[gpa, attendance]]))[0]

    # Clip between 0 and 100
    prediction = max(0, min(100, prediction))

    return jsonify({"predictedRisk": round(prediction, 2)})

if __name__ == "__main__":
    app.run(debug=True)
