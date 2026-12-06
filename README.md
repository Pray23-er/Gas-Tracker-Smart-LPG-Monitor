# Gas Tracker App - Smart LPG Lifespan Predictor

**Collection Window:** 26 Aug - 19 Sep 2026  
**Houses:** 3000 (hoc- names: hoc-mush, hoc-taiwo...)  
**Kg Sizes:** 1, 2, 3, 4.5, 5, 6.5, 8, 12 kg (Emphasis on 1,2,3,5,6,12)  
**Model:** RandomForest, 4 features, MAE 2.1 days, R2 0.985

## Real-Life Cooking Logic (Fixed)

For 1kg base:
- 10-20 mins/day → 14-15 days
- 30 mins/day → 11-13 days
- 60 mins/day → 6-7 days
- 100-120 mins/day → max 2 days
- 150 mins/day → ~1.2 days

Larger kg scales linearly: 3kg lasts ~3x longer than 1kg for same daily mins.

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

- **Inputs (4):** Gas Kg, Date Filled (26 Aug - 19 Sep 2026), Avg Daily Mins (10-150), Sessions Per Day (1-4)
- **Price Logic:** Amount Paid ÷ Price per Kg = kg (shown in convert-box)
- **No Histogram/Bar Chart** - Right panel shows How It Works
- **Green Professional Theme** - Standard for gas/LPG projects
- **Gauge:** Days remaining + Finish date

## Test the Slider

Set 1kg, then slide Daily Mins:
- 30 → 12 days
- 60 → 6.5 days
- 100 → 2 days (drops sharply as required)
