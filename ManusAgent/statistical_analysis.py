import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("Loading processed smart meter data...")
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

print("="*60)
print("STATISTICAL ANALYSIS AND PATTERN IDENTIFICATION")
print("="*60)

# 1. DAILY AGGREGATIONS
print("\n1. DAILY ENERGY TOTALS")
print("-" * 30)

daily_stats = df.groupby('date').agg({
    'consumption_kwh': ['sum', 'mean', 'max'],
    'generation_kwh': ['sum', 'mean', 'max'],
    'net_energy_kwh': ['sum', 'mean']
}).round(3)

daily_stats.columns = ['daily_consumption', 'avg_consumption_per_interval', 'max_consumption_interval',
                      'daily_generation', 'avg_generation_per_interval', 'max_generation_interval',
                      'daily_net_energy', 'avg_net_energy_per_interval']

print(f"Daily consumption statistics (kWh):")
print(daily_stats['daily_consumption'].describe())

print(f"\nDaily generation statistics (kWh):")
print(daily_stats['daily_generation'].describe())

print(f"\nDaily net energy statistics (kWh):")
print(daily_stats['daily_net_energy'].describe())

# Days with net generation (negative net energy)
net_generation_days = (daily_stats['daily_net_energy'] < 0).sum()
total_days = len(daily_stats)
print(f"\nDays with net generation: {net_generation_days} out of {total_days} ({net_generation_days/total_days*100:.1f}%)")

# 2. HOURLY PATTERNS
print("\n2. HOURLY USAGE PATTERNS")
print("-" * 30)

hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': ['mean', 'std'],
    'generation_kwh': ['mean', 'std'],
    'net_energy_kwh': 'mean'
}).round(4)

hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'avg_generation', 'std_generation', 'avg_net_energy']

print("Average consumption by hour:")
for hour in range(24):
    consumption = hourly_patterns.loc[hour, 'avg_consumption']
    print(f"Hour {hour:2d}: {consumption:.4f} kWh")

print(f"\nPeak consumption hour: {hourly_patterns['avg_consumption'].idxmax()} ({hourly_patterns['avg_consumption'].max():.4f} kWh)")
print(f"Lowest consumption hour: {hourly_patterns['avg_consumption'].idxmin()} ({hourly_patterns['avg_consumption'].min():.4f} kWh)")

print(f"\nPeak generation hour: {hourly_patterns['avg_generation'].idxmax()} ({hourly_patterns['avg_generation'].max():.4f} kWh)")

# 3. DAY OF WEEK PATTERNS
print("\n3. DAY OF WEEK PATTERNS")
print("-" * 30)

day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
weekly_patterns = df.groupby('day_of_week').agg({
    'consumption_kwh': 'mean',
    'generation_kwh': 'mean',
    'net_energy_kwh': 'mean'
}).round(4)

weekly_patterns.index = day_names

print("Average energy by day of week:")
print(weekly_patterns)

# 4. MONTHLY AND SEASONAL PATTERNS
print("\n4. MONTHLY AND SEASONAL PATTERNS")
print("-" * 30)

monthly_stats = df.groupby(['year', 'month']).agg({
    'consumption_kwh': 'sum',
    'generation_kwh': 'sum',
    'net_energy_kwh': 'sum'
}).round(2)

print("Monthly totals (kWh):")
print(monthly_stats.head(12))

# Seasonal analysis
season_map = {12: 'Winter', 1: 'Winter', 2: 'Winter',
              3: 'Spring', 4: 'Spring', 5: 'Spring',
              6: 'Summer', 7: 'Summer', 8: 'Summer',
              9: 'Autumn', 10: 'Autumn', 11: 'Autumn'}

df['season'] = df['month'].map(season_map)

seasonal_stats = df.groupby('season').agg({
    'consumption_kwh': ['mean', 'sum'],
    'generation_kwh': ['mean', 'sum'],
    'net_energy_kwh': ['mean', 'sum']
}).round(3)

print(f"\nSeasonal patterns:")
print(seasonal_stats)

# 5. MICROGENERATION EFFICIENCY ANALYSIS
print("\n5. MICROGENERATION EFFICIENCY ANALYSIS")
print("-" * 30)

# Generation during daylight hours (6 AM to 8 PM)
daylight_hours = df[(df['hour'] >= 6) & (df['hour'] <= 20)]
generation_efficiency = daylight_hours.groupby('hour')['generation_kwh'].agg(['mean', 'max', 'count']).round(4)

print("Generation efficiency by hour (daylight hours):")
print(generation_efficiency)

# Days with significant generation (>1 kWh per day)
significant_generation_days = daily_stats[daily_stats['daily_generation'] > 1.0]
print(f"\nDays with >1 kWh generation: {len(significant_generation_days)} ({len(significant_generation_days)/total_days*100:.1f}%)")

# 6. ENERGY BALANCE ANALYSIS
print("\n6. ENERGY BALANCE ANALYSIS")
print("-" * 30)

total_consumption = df['consumption_kwh'].sum()
total_generation = df['generation_kwh'].sum()
net_total = total_consumption - total_generation

print(f"Total consumption over 2 years: {total_consumption:.2f} kWh")
print(f"Total generation over 2 years: {total_generation:.2f} kWh")
print(f"Net energy consumption: {net_total:.2f} kWh")
print(f"Self-sufficiency ratio: {(total_generation/total_consumption)*100:.1f}%")

# Monthly self-sufficiency
monthly_self_sufficiency = (monthly_stats['generation_kwh'] / monthly_stats['consumption_kwh'] * 100).round(1)
print(f"\nMonthly self-sufficiency ratios (%):")
print(monthly_self_sufficiency.head(12))

# 7. PEAK DEMAND ANALYSIS
print("\n7. PEAK DEMAND ANALYSIS")
print("-" * 30)

# Find top 10 highest consumption intervals
top_consumption = df.nlargest(10, 'consumption_kwh')[['datetime', 'consumption_kwh', 'hour', 'day_of_week']]
print("Top 10 highest consumption intervals:")
print(top_consumption)

# Find intervals with highest generation
top_generation = df.nlargest(10, 'generation_kwh')[['datetime', 'generation_kwh', 'hour', 'day_of_week']]
print(f"\nTop 10 highest generation intervals:")
print(top_generation)

# Save analysis results
print("\nSaving analysis results...")

# Save aggregated data
daily_stats.to_csv('/home/ubuntu/daily_energy_stats.csv')
hourly_patterns.to_csv('/home/ubuntu/hourly_patterns.csv')
weekly_patterns.to_csv('/home/ubuntu/weekly_patterns.csv')
monthly_stats.to_csv('/home/ubuntu/monthly_stats.csv')
seasonal_stats.to_csv('/home/ubuntu/seasonal_stats.csv')

print("Analysis complete! Results saved to CSV files.")

# 8. COST IMPLICATIONS (assuming Irish electricity rates)
print("\n8. ESTIMATED COST IMPLICATIONS")
print("-" * 30)

# Typical Irish electricity rates (approximate)
import_rate = 0.25  # €0.25 per kWh
export_rate = 0.15  # €0.15 per kWh (feed-in tariff)

cost_without_solar = total_consumption * import_rate
revenue_from_export = total_generation * export_rate
actual_cost = (total_consumption - total_generation) * import_rate

savings = cost_without_solar - actual_cost + revenue_from_export

print(f"Estimated costs (2-year period):")
print(f"Cost without solar: €{cost_without_solar:.2f}")
print(f"Revenue from exports: €{revenue_from_export:.2f}")
print(f"Actual net cost: €{actual_cost:.2f}")
print(f"Total savings: €{savings:.2f}")
print(f"Annual savings: €{savings/2:.2f}")

print("\nStatistical analysis complete!")

