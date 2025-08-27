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

print("Creating visualizations for the 4-6 Hour Problem...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# Calculate hourly patterns
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': ['mean', 'std', 'max'],
    'generation_kwh': ['mean', 'std', 'max'],
    'net_energy_kwh': ['mean', 'std']
}).round(4)

hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'max_consumption',
                          'avg_generation', 'std_generation', 'max_generation',
                          'avg_net_energy', 'std_net_energy']

# 1. MAIN TIMING MISMATCH VISUALIZATION
fig, axes = plt.subplots(3, 1, figsize=(15, 12))

hours = range(24)
import_rate = 0.25
export_rate = 0.15

# Plot 1: Generation vs Consumption patterns
axes[0].plot(hours, hourly_patterns['avg_consumption'], 'r-', linewidth=3, marker='o', 
             markersize=6, label='Average Consumption', alpha=0.8)
axes[0].plot(hours, hourly_patterns['avg_generation'], 'g-', linewidth=3, marker='s', 
             markersize=6, label='Average Generation', alpha=0.8)

# Fill areas to show the mismatch
axes[0].fill_between(hours, hourly_patterns['avg_consumption'], alpha=0.3, color='red', label='Consumption Area')
axes[0].fill_between(hours, hourly_patterns['avg_generation'], alpha=0.3, color='green', label='Generation Area')

# Highlight the problem windows
generation_window = list(range(12, 17))  # 12 PM to 4 PM
evening_consumption = list(range(18, 23))  # 6 PM to 10 PM

for hour in generation_window:
    axes[0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='green')
for hour in evening_consumption:
    axes[0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='red')

# Add annotations
axes[0].annotate('Peak Generation\n(12-4 PM)', xy=(14, 0.12), xytext=(14, 0.25),
                arrowprops=dict(arrowstyle='->', color='green', lw=2),
                fontsize=12, ha='center', color='green', fontweight='bold')

axes[0].annotate('Peak Consumption\n(6-10 PM)', xy=(20, 0.24), xytext=(20, 0.35),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=12, ha='center', color='red', fontweight='bold')

axes[0].set_title('The 4-6 Hour Problem: Generation vs Consumption Timing Mismatch', 
                 fontsize=14, fontweight='bold')
axes[0].set_xlabel('Hour of Day')
axes[0].set_ylabel('Energy (kWh per 30-min interval)')
axes[0].legend(loc='upper left')
axes[0].grid(True, alpha=0.3)
axes[0].set_xticks(range(0, 24, 2))

# Plot 2: Net Energy Flow (positive = import needed, negative = export available)
net_energy = hourly_patterns['avg_net_energy']
colors = ['green' if x < 0 else 'red' for x in net_energy]

bars = axes[1].bar(hours, net_energy, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1].axhline(y=0, color='black', linestyle='-', linewidth=2)

# Add value labels on significant bars
for i, (hour, value) in enumerate(zip(hours, net_energy)):
    if abs(value) > 0.05:  # Only label significant values
        axes[1].text(hour, value + (0.01 if value > 0 else -0.01), f'{value:.3f}', 
                    ha='center', va='bottom' if value > 0 else 'top', fontsize=9, fontweight='bold')

axes[1].set_title('Net Energy Flow by Hour (Red = Import Needed, Green = Export Available)', 
                 fontsize=14, fontweight='bold')
axes[1].set_xlabel('Hour of Day')
axes[1].set_ylabel('Net Energy (kWh per 30-min interval)')
axes[1].grid(True, alpha=0.3)
axes[1].set_xticks(range(0, 24, 2))

# Plot 3: Economic Impact - Cost per hour
hourly_cost = []
for hour in hours:
    consumption = hourly_patterns.loc[hour, 'avg_consumption']
    generation = hourly_patterns.loc[hour, 'avg_generation']
    net = consumption - generation
    
    if net > 0:  # Net consumption - pay import rate
        cost = net * import_rate
    else:  # Net generation - receive export rate
        cost = net * export_rate  # This will be negative (revenue)
    
    hourly_cost.append(cost)

cost_colors = ['green' if x < 0 else 'red' for x in hourly_cost]
bars = axes[2].bar(hours, hourly_cost, color=cost_colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[2].axhline(y=0, color='black', linestyle='-', linewidth=2)

# Calculate and show the economic impact
total_daily_cost = sum([max(0, cost) for cost in hourly_cost])
total_daily_revenue = sum([min(0, cost) for cost in hourly_cost])
net_daily_cost = total_daily_cost + total_daily_revenue

axes[2].text(0.02, 0.98, f'Daily Cost: €{total_daily_cost:.4f}\nDaily Revenue: €{abs(total_daily_revenue):.4f}\nNet Daily Cost: €{net_daily_cost:.4f}', 
            transform=axes[2].transAxes, fontsize=11, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

axes[2].set_title('Economic Impact by Hour (Red = Cost, Green = Revenue)', 
                 fontsize=14, fontweight='bold')
axes[2].set_xlabel('Hour of Day')
axes[2].set_ylabel('Cost/Revenue (€ per 30-min interval)')
axes[2].grid(True, alpha=0.3)
axes[2].set_xticks(range(0, 24, 2))

plt.tight_layout()
plt.savefig('/home/ubuntu/timing_mismatch_problem.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. SEASONAL VARIATION OF THE PROBLEM
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

seasons = {
    'Winter (Dec-Feb)': [12, 1, 2],
    'Spring (Mar-May)': [3, 4, 5], 
    'Summer (Jun-Aug)': [6, 7, 8],
    'Autumn (Sep-Nov)': [9, 10, 11]
}

season_colors = ['blue', 'green', 'red', 'orange']

for i, (season_name, months) in enumerate(seasons.items()):
    ax = axes[i//2, i%2]
    
    # Filter data for this season
    season_data = df[df['datetime'].dt.month.isin(months)]
    season_hourly = season_data.groupby('hour').agg({
        'consumption_kwh': 'mean',
        'generation_kwh': 'mean'
    }).round(4)
    
    # Plot consumption and generation
    ax.plot(hours, season_hourly['consumption_kwh'], 'r-', linewidth=2, marker='o', 
            markersize=4, label='Consumption', alpha=0.8)
    ax.plot(hours, season_hourly['generation_kwh'], 'g-', linewidth=2, marker='s', 
            markersize=4, label='Generation', alpha=0.8)
    
    # Fill areas
    ax.fill_between(hours, season_hourly['consumption_kwh'], alpha=0.2, color='red')
    ax.fill_between(hours, season_hourly['generation_kwh'], alpha=0.2, color='green')
    
    # Highlight peak hours
    peak_gen_hour = season_hourly['generation_kwh'].idxmax()
    peak_cons_hour = season_hourly['consumption_kwh'].idxmax()
    
    ax.axvline(x=peak_gen_hour, color='green', linestyle='--', alpha=0.7, linewidth=2)
    ax.axvline(x=peak_cons_hour, color='red', linestyle='--', alpha=0.7, linewidth=2)
    
    # Calculate timing offset
    if peak_cons_hour > peak_gen_hour:
        offset = peak_cons_hour - peak_gen_hour
    else:
        offset = (24 - peak_gen_hour) + peak_cons_hour
    
    ax.set_title(f'{season_name}\nPeak Gen: {peak_gen_hour}:00, Peak Cons: {peak_cons_hour}:00\nOffset: {offset} hours', 
                fontsize=12, fontweight='bold')
    ax.set_xlabel('Hour of Day')
    ax.set_ylabel('Energy (kWh per 30-min)')
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_xticks(range(0, 24, 4))

plt.tight_layout()
plt.savefig('/home/ubuntu/seasonal_timing_patterns.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. SOLUTION COMPARISON VISUALIZATION
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Original vs Load-Shifted Pattern
sample_day_consumption = [0.08, 0.08, 0.10, 0.12, 0.08, 0.06, 0.05, 0.04, 0.03, 0.03, 0.03, 0.04, 
                         0.06, 0.08, 0.12, 0.15, 0.14, 0.11, 0.18, 0.25, 0.48, 0.35, 0.20, 0.12]
sample_day_generation = [0, 0, 0, 0, 0, 0, 0.001, 0.005, 0.01, 0.02, 0.06, 0.10, 
                        0.13, 0.15, 0.149, 0.14, 0.11, 0.07, 0.03, 0.01, 0, 0, 0, 0]

# Original pattern
axes[0,0].plot(hours, sample_day_consumption, 'r-', linewidth=2, label='Original Consumption')
axes[0,0].plot(hours, sample_day_generation, 'g-', linewidth=2, label='Generation')
axes[0,0].fill_between(hours, sample_day_consumption, alpha=0.3, color='red')
axes[0,0].fill_between(hours, sample_day_generation, alpha=0.3, color='green')

# Highlight the mismatch
mismatch_hours = [18, 19, 20, 21, 22]
for hour in mismatch_hours:
    axes[0,0].axvspan(hour-0.4, hour+0.4, alpha=0.3, color='yellow')

axes[0,0].set_title('Original Pattern: Peak Mismatch', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Hour of Day')
axes[0,0].set_ylabel('Energy (kWh per 30-min)')
axes[0,0].legend()
axes[0,0].grid(True, alpha=0.3)

# Load-shifted pattern
optimized_consumption = sample_day_consumption.copy()
# Shift some evening consumption to midday
shift_amount = 0.15
optimized_consumption[20] -= shift_amount  # Reduce evening peak
optimized_consumption[21] -= shift_amount
optimized_consumption[13] += shift_amount/2  # Add to midday
optimized_consumption[14] += shift_amount/2

axes[0,1].plot(hours, optimized_consumption, 'r--', linewidth=2, label='Optimized Consumption')
axes[0,1].plot(hours, sample_day_generation, 'g-', linewidth=2, label='Generation')
axes[0,1].fill_between(hours, optimized_consumption, alpha=0.3, color='red')
axes[0,1].fill_between(hours, sample_day_generation, alpha=0.3, color='green')

# Highlight improved alignment
alignment_hours = [12, 13, 14, 15]
for hour in alignment_hours:
    axes[0,1].axvspan(hour-0.4, hour+0.4, alpha=0.3, color='lightgreen')

axes[0,1].set_title('Load-Shifted Pattern: Better Alignment', fontsize=12, fontweight='bold')
axes[0,1].set_xlabel('Hour of Day')
axes[0,1].set_ylabel('Energy (kWh per 30-min)')
axes[0,1].legend()
axes[0,1].grid(True, alpha=0.3)

# Economic comparison
scenarios = ['Current\nMismatch', 'Load\nShifting', 'Battery\nStorage', 'Perfect\nAlignment']
daily_costs = [0.132, 0.116, 0.117, 0.066]  # Example costs
colors = ['red', 'orange', 'blue', 'green']

bars = axes[1,0].bar(scenarios, daily_costs, color=colors, alpha=0.7)
axes[1,0].set_title('Daily Energy Cost Comparison', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Daily Cost (€)')
axes[1,0].grid(True, alpha=0.3)

# Add value labels
for bar, cost in zip(bars, daily_costs):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 0.002,
                   f'€{cost:.3f}', ha='center', va='bottom', fontweight='bold')

# Annual savings potential
annual_savings = [(0.132 - cost) * 365 for cost in daily_costs[1:]]
solution_names = ['Load Shifting', 'Battery Storage', 'Perfect Alignment']

bars = axes[1,1].bar(solution_names, annual_savings, color=['orange', 'blue', 'green'], alpha=0.7)
axes[1,1].set_title('Annual Savings Potential', fontsize=12, fontweight='bold')
axes[1,1].set_ylabel('Annual Savings (€)')
axes[1,1].grid(True, alpha=0.3)

# Add value labels
for bar, savings in zip(bars, annual_savings):
    height = bar.get_height()
    axes[1,1].text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'€{savings:.0f}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/solution_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

print("Timing mismatch visualizations created successfully!")
print("\nGenerated files:")
print("- timing_mismatch_problem.png")
print("- seasonal_timing_patterns.png")
print("- solution_comparison.png")

