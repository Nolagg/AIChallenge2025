import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

print("Analyzing the 4-6 Hour Problem in detail...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

print("="*70)
print("THE 4-6 HOUR PROBLEM: DETAILED ANALYSIS")
print("="*70)

# 1. IDENTIFY THE TIMING MISMATCH
print("\n1. TIMING MISMATCH ANALYSIS")
print("-" * 40)

# Calculate hourly averages
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': ['mean', 'std', 'max'],
    'generation_kwh': ['mean', 'std', 'max'],
    'net_energy_kwh': ['mean', 'std']
}).round(4)

hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'max_consumption',
                          'avg_generation', 'std_generation', 'max_generation',
                          'avg_net_energy', 'std_net_energy']

# Find peak hours
peak_generation_hour = hourly_patterns['avg_generation'].idxmax()
peak_consumption_hour = hourly_patterns['avg_consumption'].idxmax()
time_offset = abs(peak_consumption_hour - peak_generation_hour)

print(f"Peak Generation Hour: {peak_generation_hour}:00 ({hourly_patterns.loc[peak_generation_hour, 'avg_generation']:.4f} kWh)")
print(f"Peak Consumption Hour: {peak_consumption_hour}:00 ({hourly_patterns.loc[peak_consumption_hour, 'avg_consumption']:.4f} kWh)")
print(f"Time Offset: {time_offset} hours")

# Define the problem windows
generation_window = list(range(12, 17))  # 12 PM to 4 PM
consumption_window = list(range(18, 23))  # 6 PM to 10 PM

print(f"\nGeneration Window (12 PM - 4 PM):")
gen_window_total = hourly_patterns.loc[generation_window, 'avg_generation'].sum()
gen_window_consumption = hourly_patterns.loc[generation_window, 'avg_consumption'].sum()
gen_window_surplus = gen_window_total - gen_window_consumption

print(f"  Total generation: {gen_window_total:.4f} kWh")
print(f"  Consumption during generation: {gen_window_consumption:.4f} kWh")
print(f"  Surplus (exported): {gen_window_surplus:.4f} kWh")

print(f"\nConsumption Window (6 PM - 10 PM):")
cons_window_total = hourly_patterns.loc[consumption_window, 'avg_consumption'].sum()
cons_window_generation = hourly_patterns.loc[consumption_window, 'avg_generation'].sum()
cons_window_deficit = cons_window_total - cons_window_generation

print(f"  Total consumption: {cons_window_total:.4f} kWh")
print(f"  Generation during consumption: {cons_window_generation:.4f} kWh")
print(f"  Deficit (imported): {cons_window_deficit:.4f} kWh")

# 2. ECONOMIC IMPACT ANALYSIS
print("\n2. ECONOMIC IMPACT OF THE TIMING MISMATCH")
print("-" * 50)

import_rate = 0.25  # €0.25 per kWh
export_rate = 0.15  # €0.15 per kWh
rate_differential = import_rate - export_rate

# Calculate daily economic impact
daily_export_revenue = gen_window_surplus * export_rate
daily_import_cost = cons_window_deficit * import_rate
daily_mismatch_cost = daily_export_revenue + daily_import_cost

# Calculate what it would cost if perfectly aligned
perfect_alignment_cost = max(0, (cons_window_deficit - gen_window_surplus)) * import_rate
daily_mismatch_penalty = daily_mismatch_cost - perfect_alignment_cost

print(f"Current Situation (Misaligned):")
print(f"  Export revenue: €{daily_export_revenue:.4f}/day")
print(f"  Import cost: €{daily_import_cost:.4f}/day")
print(f"  Net daily cost: €{daily_mismatch_cost:.4f}/day")

print(f"\nPerfect Alignment Scenario:")
print(f"  Net daily cost: €{perfect_alignment_cost:.4f}/day")
print(f"  Daily penalty from mismatch: €{daily_mismatch_penalty:.4f}/day")
print(f"  Annual penalty: €{daily_mismatch_penalty * 365:.2f}/year")

# 3. SEASONAL VARIATION OF THE PROBLEM
print("\n3. SEASONAL VARIATION ANALYSIS")
print("-" * 40)

# Calculate monthly patterns
monthly_patterns = df.groupby([df['datetime'].dt.month, df['datetime'].dt.hour]).agg({
    'consumption_kwh': 'mean',
    'generation_kwh': 'mean'
}).round(4)

# Analyze the problem by season
seasons = {
    'Winter': [12, 1, 2],
    'Spring': [3, 4, 5], 
    'Summer': [6, 7, 8],
    'Autumn': [9, 10, 11]
}

seasonal_analysis = {}

for season, months in seasons.items():
    season_data = df[df['datetime'].dt.month.isin(months)]
    season_hourly = season_data.groupby('hour').agg({
        'consumption_kwh': 'mean',
        'generation_kwh': 'mean'
    }).round(4)
    
    # Calculate timing mismatch for this season
    season_peak_gen = season_hourly['generation_kwh'].idxmax()
    season_peak_cons = season_hourly['consumption_kwh'].idxmax()
    season_offset = abs(season_peak_cons - season_peak_gen)
    
    # Calculate economic impact
    season_gen_window = season_hourly.loc[generation_window, 'generation_kwh'].sum()
    season_cons_window = season_hourly.loc[consumption_window, 'consumption_kwh'].sum()
    season_gen_during_cons = season_hourly.loc[consumption_window, 'generation_kwh'].sum()
    season_cons_during_gen = season_hourly.loc[generation_window, 'consumption_kwh'].sum()
    
    season_surplus = season_gen_window - season_cons_during_gen
    season_deficit = season_cons_window - season_gen_during_cons
    
    season_daily_penalty = (season_surplus * export_rate + season_deficit * import_rate) - \
                          (max(0, season_deficit - season_surplus) * import_rate)
    
    seasonal_analysis[season] = {
        'peak_generation_hour': season_peak_gen,
        'peak_consumption_hour': season_peak_cons,
        'time_offset': season_offset,
        'daily_surplus': season_surplus,
        'daily_deficit': season_deficit,
        'daily_penalty': season_daily_penalty,
        'annual_penalty': season_daily_penalty * 365 / 4  # Approximate seasonal contribution
    }
    
    print(f"{season}:")
    print(f"  Peak generation: {season_peak_gen}:00")
    print(f"  Peak consumption: {season_peak_cons}:00") 
    print(f"  Time offset: {season_offset} hours")
    print(f"  Daily surplus: {season_surplus:.4f} kWh")
    print(f"  Daily deficit: {season_deficit:.4f} kWh")
    print(f"  Daily penalty: €{season_daily_penalty:.4f}")
    print(f"  Seasonal penalty: €{season_daily_penalty * 365 / 4:.2f}/year")
    print()

# 4. LOAD SHIFTING SOLUTION ANALYSIS
print("\n4. LOAD SHIFTING SOLUTION ANALYSIS")
print("-" * 45)

# Calculate potential for shifting loads from evening to midday
shiftable_evening_load = 0.3  # Assume 30% of evening consumption is shiftable
evening_consumption = hourly_patterns.loc[consumption_window, 'avg_consumption'].sum()
shiftable_amount = evening_consumption * shiftable_evening_load

# Calculate savings from shifting
current_evening_cost = evening_consumption * import_rate
shifted_evening_cost = (evening_consumption - shiftable_amount) * import_rate
midday_additional_consumption = shiftable_amount  # This would be self-consumed instead of exported
lost_export_revenue = min(shiftable_amount, gen_window_surplus) * export_rate

net_daily_savings = current_evening_cost - shifted_evening_cost - lost_export_revenue
annual_savings = net_daily_savings * 365

print(f"Load Shifting Analysis:")
print(f"  Evening consumption: {evening_consumption:.4f} kWh")
print(f"  Shiftable amount (30%): {shiftable_amount:.4f} kWh")
print(f"  Current evening cost: €{current_evening_cost:.4f}")
print(f"  Reduced evening cost: €{shifted_evening_cost:.4f}")
print(f"  Lost export revenue: €{lost_export_revenue:.4f}")
print(f"  Net daily savings: €{net_daily_savings:.4f}")
print(f"  Annual savings potential: €{annual_savings:.2f}")

# 5. BATTERY STORAGE ANALYSIS
print("\n5. BATTERY STORAGE ANALYSIS")
print("-" * 35)

# Calculate battery requirements to solve the timing problem
battery_capacity_needed = gen_window_surplus  # kWh needed to store surplus
battery_efficiency = 0.90
usable_stored_energy = battery_capacity_needed * battery_efficiency

# Calculate if stored energy can meet evening demand
evening_demand_coverage = min(usable_stored_energy, cons_window_deficit)
battery_utilization = evening_demand_coverage / battery_capacity_needed if battery_capacity_needed > 0 else 0

# Economic analysis
battery_cost_per_kwh = 750  # €/kWh
installation_cost = 1500
total_battery_cost = battery_capacity_needed * battery_cost_per_kwh + installation_cost

daily_battery_savings = evening_demand_coverage * rate_differential
annual_battery_savings = daily_battery_savings * 365
battery_payback = total_battery_cost / annual_battery_savings if annual_battery_savings > 0 else float('inf')

print(f"Battery Storage Requirements:")
print(f"  Required capacity: {battery_capacity_needed:.4f} kWh")
print(f"  Usable stored energy: {usable_stored_energy:.4f} kWh")
print(f"  Evening demand coverage: {evening_demand_coverage:.4f} kWh")
print(f"  Battery utilization: {battery_utilization:.1%}")
print(f"  Total battery cost: €{total_battery_cost:.0f}")
print(f"  Daily savings: €{daily_battery_savings:.4f}")
print(f"  Annual savings: €{annual_battery_savings:.2f}")
print(f"  Payback period: {battery_payback:.1f} years")

# 6. COMPARISON OF SOLUTIONS
print("\n6. SOLUTION COMPARISON")
print("-" * 30)

solutions = {
    'Do Nothing': {
        'investment': 0,
        'annual_savings': 0,
        'payback': float('inf')
    },
    'Load Shifting': {
        'investment': 2000,  # Estimated for comprehensive load shifting setup
        'annual_savings': annual_savings,
        'payback': 2000 / annual_savings if annual_savings > 0 else float('inf')
    },
    'Battery Storage': {
        'investment': total_battery_cost,
        'annual_savings': annual_battery_savings,
        'payback': battery_payback
    },
    'Combined Approach': {
        'investment': 2000 + total_battery_cost,
        'annual_savings': annual_savings + annual_battery_savings,
        'payback': (2000 + total_battery_cost) / (annual_savings + annual_battery_savings) if (annual_savings + annual_battery_savings) > 0 else float('inf')
    }
}

print("Solution Comparison:")
for solution, metrics in solutions.items():
    print(f"{solution}:")
    print(f"  Investment: €{metrics['investment']:,.0f}")
    print(f"  Annual savings: €{metrics['annual_savings']:.2f}")
    if metrics['payback'] == float('inf'):
        print(f"  Payback: Never")
    else:
        print(f"  Payback: {metrics['payback']:.1f} years")
    print()

# Save detailed analysis
print("Saving detailed analysis...")

# Create summary data
summary_data = {
    'timing_offset_hours': time_offset,
    'daily_surplus_kwh': gen_window_surplus,
    'daily_deficit_kwh': cons_window_deficit,
    'daily_mismatch_penalty_euros': daily_mismatch_penalty,
    'annual_mismatch_penalty_euros': daily_mismatch_penalty * 365,
    'load_shifting_annual_savings': annual_savings,
    'battery_storage_annual_savings': annual_battery_savings,
    'optimal_solution': 'Load Shifting' if annual_savings > annual_battery_savings else 'Battery Storage'
}

with open('/home/ubuntu/four_six_hour_problem_summary.txt', 'w') as f:
    f.write("4-6 HOUR PROBLEM ANALYSIS SUMMARY\n")
    f.write("=" * 40 + "\n\n")
    for key, value in summary_data.items():
        f.write(f"{key}: {value}\n")

print("Analysis complete! Summary saved to: four_six_hour_problem_summary.txt")

