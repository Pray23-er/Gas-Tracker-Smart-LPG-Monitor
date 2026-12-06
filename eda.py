
"""
Gas Tracker - EDA Script
Collection: 26 Aug - 19 Sep 2026
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_PATH = "../data/Gas-Tracker-3000-HOUSES-FINAL-EXPANDED-2026.xlsx"
if not os.path.exists(DATA_PATH):
    DATA_PATH = "data/Gas-Tracker-3000-HOUSES-FINAL-EXPANDED-2026.xlsx"

print(f"Loading {DATA_PATH}")
df = pd.read_excel(DATA_PATH, sheet_name="Household")

print("\n=== HEAD ===")
print(df.head())

print("\n=== INFO ===")
print(df.info())

print("\n=== DESCRIBE ===")
print(df.describe())

print("\n=== KG DISTRIBUTION ===")
print(df['gas_filled_kg'].value_counts().sort_index())

print("\n=== VALIDATION OF REAL-LIFE LOGIC (1kg) ===")
for mins in [15,20,30,60,100,120,150]:
    sub = df[(df['gas_filled_kg']==1) & (df['avg_daily_mins_target']==mins)]
    if not sub.empty:
        print(f"1kg {mins} mins/day -> {sub['duration_days'].mean():.2f} days (n={len(sub)})")

# Plots
os.makedirs("../plots", exist_ok=True)
os.makedirs("plots", exist_ok=True)

plt.figure(figsize=(10,5))
sns.countplot(data=df, x='gas_filled_kg', palette='Greens')
plt.title('Gas Kg Distribution (Emphasis on 1,2,3,5,6,12)')
plt.savefig('plots/kg_distribution.png', dpi=150, bbox_inches='tight')
plt.savefig('../plots/kg_distribution.png', dpi=150, bbox_inches='tight')
plt.close()

plt.figure(figsize=(10,5))
sns.boxplot(data=df, x='gas_filled_kg', y='duration_days', palette='Greens')
plt.title('Duration vs Kg')
plt.savefig('plots/duration_vs_kg.png', dpi=150, bbox_inches='tight')
plt.savefig('../plots/duration_vs_kg.png', dpi=150, bbox_inches='tight')
plt.close()

plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='avg_daily_mins_target', y='duration_days', hue='gas_filled_kg', palette='Greens', alpha=0.5)
plt.title('Daily Mins vs Duration (Slider Effect)')
plt.savefig('plots/daily_vs_duration.png', dpi=150, bbox_inches='tight')
plt.savefig('../plots/daily_vs_duration.png', dpi=150, bbox_inches='tight')
plt.close()

print("\nEDA plots saved to plots/ folder")
