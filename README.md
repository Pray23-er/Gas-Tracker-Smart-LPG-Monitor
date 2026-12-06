# Gas Tracker App - Smart LPG Lifespan Predictor

**Collection Window:** 26 Aug - 19 Sep 2026  
**Houses:** 3000 (hoc- names: hoc-mush, hoc-taiwo...)  
**Kg Sizes:** 1, 2, 3, 4.5, 5, 6.5, 8, 12 kg (Emphasis on 1,2,3,5,6,12)  
**Model:** RandomForest, 4 features, MAE 2.1 days, R2 0.985



## Project Structure

```
Gas Tracker App/
├── app.py                          # Streamlit app (Green layout, no chart)
├── requirements.txt                # Dependencies
├── data/
│   ├── Gas-Tracker-3000-HOUSES-FINAL-EXPANDED-2026.xlsx  # Full 4 sheets
│   └── GAS_Tracker_Session_3000_CLEANED.csv              # Clean CSV
├── models/
│   ├── gas_tracker_kg_cook_model.joblib
│   └── gas_predictor_model.joblib
├── src/
│   ├── train.py                    # Train model
│   ├── eda.py                      # EDA + plots
│   ├── evaluate.py                 # Evaluate + requirement tests
│   ├── predict.py                  # Standalone prediction
│   └── utils.py                    # Helper functions
└── README.md
```

## How to Run

```bash
# 1. Install
pip install -r requirements.txt

# 2. Train (optional, model already included)
python src/train.py

# 3. EDA
python src/eda.py

# 4. Run App
streamlit run app.py
```

## Streamlit App Features

- **Inputs (4):** Gas Kg, Date Filled (26 Aug - 19 Sep 2026), Avg Daily Mins (10-150)
- **Price Logic:** Amount Paid ÷ Price per Kg = kg (shown in convert-box)
- **No Histogram/Bar Chart** - Right panel shows How It Works
- **Green Professional Theme** - Standard for gas/LPG projects
- **Gauge:** Days remaining + Finish date

## Test the Slider

Set 1kg, then slide Daily Mins:

