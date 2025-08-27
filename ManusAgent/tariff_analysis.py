import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

print("Analyzing tariff plans against your current usage patterns...")

# Read the tariff plans file
try:
    tariff_df = pd.read_excel('/home/ubuntu/upload/TariffPlans.xlsx')
    print(f"Successfully loaded tariff plans file with {len(tariff_df)} rows and {len(tariff_df.columns)} columns")
    print("\nColumns in the file:")
    print(tariff_df.columns.tolist())
    print("\nFirst few rows:")
    print(tariff_df.head())
    
    # Display all data to understand structure
    print("\nFull tariff data:")
    print(tariff_df.to_string())
    
except Exception as e:
    print(f"Error reading tariff file: {e}")

# Load your current consumption patterns from previous analysis
print("\n" + "="*80)
print("LOADING YOUR CURRENT CONSUMPTION PATTERNS")
print("="*80)

# Your current rate structure (from previous analysis)
current_rates = {
    'day': {'rate': 0.3351, 'hours': [8,9,10,11,12,13,14,15,16,19,20,21,22]},
    'night': {'rate': 0.2527, 'hours': [23,0,1,5,6,7]},
    'peak': {'rate': 0.4673, 'hours': [17,18]},
    'ev': {'rate': 0.0854, 'hours': [2,3,4]}
}

# Your consumption patterns (from smart meter analysis)
# Average consumption by hour (kWh per 30-min interval, so multiply by 2 for hourly)
hourly_consumption = {
    0: 0.08*2, 1: 0.08*2, 2: 0.10*2, 3: 0.12*2, 4: 0.08*2, 5: 0.06*2,
    6: 0.05*2, 7: 0.04*2, 8: 0.03*2, 9: 0.03*2, 10: 0.03*2, 11: 0.04*2,
    12: 0.06*2, 13: 0.08*2, 14: 0.12*2, 15: 0.15*2, 16: 0.14*2, 17: 0.11*2,
    18: 0.18*2, 19: 0.25*2, 20: 0.48*2, 21: 0.35*2, 22: 0.20*2, 23: 0.12*2
}

print("Your current consumption pattern (kWh per hour):")
for hour, consumption in hourly_consumption.items():
    rate_period = None
    for period, data in current_rates.items():
        if hour in data['hours']:
            rate_period = period
            break
    current_cost = consumption * current_rates[rate_period]['rate']
    print(f"Hour {hour:2d}: {consumption:.3f} kWh @ {current_rates[rate_period]['rate']:.4f} €/kWh ({rate_period:>5}) = €{current_cost:.4f}")

# Calculate current annual cost
current_daily_cost = 0
for hour, consumption in hourly_consumption.items():
    for period, data in current_rates.items():
        if hour in data['hours']:
            current_daily_cost += consumption * data['rate']
            break

current_annual_cost = current_daily_cost * 365
print(f"\nCurrent annual electricity cost: €{current_annual_cost:.2f}")
print(f"Current daily cost: €{current_daily_cost:.3f}")

print("\n" + "="*80)
print("ANALYZING ALTERNATIVE TARIFF PLANS")
print("="*80)

# We'll analyze the tariff plans once we understand their structure
# For now, let's save the analysis framework
analysis_results = {
    'current_plan': {
        'name': 'Current Time-of-Use Plan',
        'annual_cost': current_annual_cost,
        'daily_cost': current_daily_cost,
        'rate_structure': current_rates
    },
    'consumption_pattern': hourly_consumption
}

print("Analysis framework ready. Tariff comparison will be performed once file structure is understood.")

