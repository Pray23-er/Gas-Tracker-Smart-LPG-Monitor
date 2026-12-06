
"""
Gas Tracker - Model Training Script
Collection: 26 Aug - 19 Sep 2026
Real-life logic: 1kg 30m=12d, 60m=6.5d, 100m=2d max
"""

import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score, mean_squared_error
import os

# Load data
DATA_PATH = "../data/GAS_Tracker_Session_3000_CLEANED.csv"
if not os.path.exists(DATA_PATH):
    DATA_PATH = "data/GAS_Tracker_Session_3000_CLEANED.csv"
if not os.path.exists(DATA_PATH):
    DATA_PATH = "../data/Gas-Tracker-3000-HOUSES-FINAL-EXPANDED-2026.xlsx"

print(f"Loading data from {DATA_PATH}")

if DATA_PATH.endswith(".xlsx"):
    df = pd.read_excel(DATA_PATH, sheet_name="Household")
else:
    df = pd.read_csv(DATA_PATH)

print(f"Dataset shape: {df.shape}")
print(df['gas_filled_kg'].value_counts().sort_index())

# Features - 4 inputs as per requirement
# gas_kg, avg_daily_mins, sessions_per_day, gas_div_daily
X = df[['gas_filled_kg', 'avg_daily_mins_target', 'sessions_per_day', 'gas_div_daily']]
y = df['duration_days']

print(f"\nFeatures: {list(X.columns)}")
print(f"Target: duration_days")

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train
print("\nTraining RandomForest...")
model = RandomForestRegressor(n_estimators=200, max_depth=15, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# Evaluate
pred = model.predict(X_test)
mae = mean_absolute_error(y_test, pred)
r2 = r2_score(y_test, pred)
rmse = mean_squared_error(y_test, pred, squared=False)

print(f"\n=== Model Performance ===")
print(f"MAE: {mae:.2f} days")
print(f"RMSE: {rmse:.2f} days")
print(f"R2: {r2:.4f}")

# Save
os.makedirs("../models", exist_ok=True)
os.makedirs("models", exist_ok=True)

joblib.dump(model, "../models/gas_tracker_kg_cook_model.joblib")
joblib.dump(model, "models/gas_tracker_kg_cook_model.joblib")
joblib.dump(model, "../models/gas_predictor_model.joblib")

print("\nModel saved to models/gas_tracker_kg_cook_model.joblib")
print("\nFeature Importance:")
for feat, imp in zip(X.columns, model.feature_importances_):
    print(f"  {feat}: {imp:.3f}")
