
"""
Gas Tracker - Utilities
"""

import pandas as pd
from datetime import datetime, timedelta

def kg_from_price(amount, price_per_kg):
    """Convert amount paid to kg: amount / price_per_kg"""
    return amount / price_per_kg

def duration_logic_1kg(daily_mins):
    """Real-life logic for 1kg"""
    if daily_mins <= 20:
        return 14.5
    elif daily_mins <= 30:
        return 12.0
    elif daily_mins <= 60:
        return 12 - (daily_mins - 30)*(5.5/30)
    elif daily_mins <= 100:
        return 6.5 - (daily_mins - 60)*(4.5/40)
    else:
        return 2.0 - (daily_mins - 100)*(0.8/50)

def generate_finish_date(date_filled, duration_days):
    return date_filled + timedelta(days=int(round(duration_days)))
