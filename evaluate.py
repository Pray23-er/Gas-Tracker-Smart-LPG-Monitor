
"""
Gas Tracker - Evaluation
"""

import pandas as pd
import joblib
from sklearn.metrics import mean_absolute_error, r2_score
import os

MODEL_PATH = "../models/gas_tracker_kg_cook_model.joblib"
DATA_PATH = "../data/GAS_Tracker_Session_3000_CLEANED.csv"

if not os.path.exists(MODEL_PATH):
    MODEL_PATH = "models/gas_tracker_kg_cook_model.joblib"
if not os.path.exists(DATA_PATH):
    DATA_PATH = "data/GAS_Tracker_Session_3000_CLEANED.csv"

model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATA_PATH)

X = df[['gas_filled_kg', 'avg_daily_mins_target', 'sessions_per_day', 'gas_div_daily']]
y = df['duration_days']

pred = model.predict(X)

print(f"MAE: {mean_absolute_error(y, pred):.2f}")
print(f"R2: {r2_score(y, pred):.4f}")

# Test specific cases from requirements
test_cases = [
    (1, 15, 2, "10-20 mins should be 14-15 days"),
    (1, 30, 2, "30 mins should be 11-13 days"),
    (1, 60, 2, "60 mins should be 6-7 days"),
    (1, 100, 2, "100 mins should be max 2 days"),
    (1, 150, 2, "150 mins should be ~1.2 days"),
]

print("\n=== REQUIREMENT TESTS ===")
for kg, mins, sess, desc in test_cases:
    gas_div = kg*100/mins
    p = model.predict([[kg, mins, sess, gas_div]])[0]
    print(f"{desc}: {kg}kg {mins}min -> {p:.2f} days")
