
"""
Gas Tracker - Standalone Prediction
"""

import joblib
from datetime import timedelta, datetime
import os

MODEL_PATH = "../models/gas_tracker_kg_cook_model.joblib"
if not os.path.exists(MODEL_PATH):
    MODEL_PATH = "models/gas_tracker_kg_cook_model.joblib"

model = joblib.load(MODEL_PATH)

def predict_finish(gas_kg, daily_mins, sessions_per_day, date_filled=None):
    if date_filled is None:
        date_filled = datetime(2026,9,19).date()
    gas_div = gas_kg * 100 / daily_mins
    pred = model.predict([[gas_kg, daily_mins, sessions_per_day, gas_div]])[0]
    finish = date_filled + timedelta(days=int(round(pred)))
    return pred, finish

if __name__ == "__main__":
    # Test cases
    tests = [
        (1, 30, 2),
        (1, 60, 2),
        (1, 100, 2),
        (3, 30, 2),
        (6.5, 60, 3),
        (12, 30, 2),
    ]
    for kg, mins, sess in tests:
        days, finish = predict_finish(kg, mins, sess)
        print(f"{kg}kg, {mins} mins/day, {sess} sessions -> {days:.1f} days, finishes {finish}")
