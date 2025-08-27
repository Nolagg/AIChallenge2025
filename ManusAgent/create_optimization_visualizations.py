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

print("Creating optimization strategy visualizations...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# 1. LOAD SHIFTING OPPORTUNITY VISUALIZATION
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Hourly generation vs consumption patterns
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': 'mean',
    'generation_kwh': 'mean',
    'net_energy_kwh': 'mean'
}).round(4)

hours = range(24)
axes[0,0].bar(hours, hourly_patterns['consumption_kwh'], alpha=0.7, color='red', label='Average Consumption')
axes[0,0].bar(hours, hourly_patterns['generation_kwh'], alpha=0.7, color='green', label='Average Generation')
axes[0,0].set_title('Hourly Energy Patterns - Load Shifting Opportunities', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Hour of Day')
axes[0,0].set_ylabel('Energy (kWh per 30-min interval)')
axes[0,0].legend()
axes[0,0].grid(True, alpha=0.3)

# Highlight optimal shifting windows
peak_gen_hours = [13, 14, 15, 16]  # 1-4 PM
peak_cons_hours = [2, 3, 4, 20, 21, 22]  # Early morning and evening

for hour in peak_gen_hours:
    axes[0,0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='green', label='Optimal TO hours' if hour == 13 else "")
for hour in peak_cons_hours:
    axes[0,0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='red', label='Optimal FROM hours' if hour == 2 else "")

# Net energy by hour showing arbitrage opportunities
axes[0,1].bar(hours, hourly_patterns['net_energy_kwh'], 
              color=['green' if x < 0 else 'red' for x in hourly_patterns['net_energy_kwh']], alpha=0.7)
axes[0,1].axhline(y=0, color='black', linestyle='-', alpha=0.5)
axes[0,1].set_title('Net Energy by Hour (Negative = Excess Generation)', fontsize=12, fontweight='bold')
axes[0,1].set_xlabel('Hour of Day')
axes[0,1].set_ylabel('Net Energy (kWh per 30-min interval)')
axes[0,1].grid(True, alpha=0.3)

# Load shifting appliance analysis
appliances = ['Washing\nMachine', 'Dishwasher', 'Water\nHeater', 'EV\nCharging', 'Tumble\nDryer', 'Pool\nPump']
annual_savings = [16.38, 17.47, 76.65, 43.68, 18.20, 25.55]
flexibility = ['High', 'High', 'Medium', 'High', 'Medium', 'High']

colors = ['green' if f == 'High' else 'orange' for f in flexibility]
bars = axes[1,0].bar(appliances, annual_savings, color=colors, alpha=0.7)
axes[1,0].set_title('Load Shifting Savings Potential by Appliance', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Annual Savings (€)')
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,0].grid(True, alpha=0.3)

# Add value labels on bars
for bar, value in zip(bars, annual_savings):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 1,
                   f'€{value:.0f}', ha='center', va='bottom', fontweight='bold')

# Implementation timeline and ROI
phases = ['Phase 1\nBasic\n(0-3m)', 'Phase 2\nAdvanced\n(3-6m)', 'Phase 3\nBattery\n(6-12m)', 'Phase 4\nFull Opt\n(12-18m)']
investments = [500, 1500, 3900, 2000]
annual_savings_phases = [118.76, 178.14, 0, 197.93]
cumulative_cost = np.cumsum(investments)
cumulative_savings = [118.76, 178.14, 178.14, 376.07]

ax2 = axes[1,1]
ax3 = ax2.twinx()

bars1 = ax2.bar(phases, cumulative_cost, alpha=0.7, color='red', label='Cumulative Investment')
line1 = ax3.plot(phases, cumulative_savings, 'go-', linewidth=3, markersize=8, label='Annual Savings')

ax2.set_title('Implementation Timeline: Investment vs Savings', fontsize=12, fontweight='bold')
ax2.set_ylabel('Cumulative Investment (€)', color='red')
ax3.set_ylabel('Annual Savings (€/year)', color='green')
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, alpha=0.3)

# Add payback period annotations
payback_periods = [4.2, 11.2, 33.1, 21.0]
for i, (phase, payback) in enumerate(zip(phases, payback_periods)):
    if payback < 50:  # Only show reasonable payback periods
        ax2.text(i, cumulative_cost[i] + 200, f'{payback:.1f}y\npayback', 
                ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/load_shifting_analysis.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. DETAILED IMPLEMENTATION STRATEGY
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Daily load shifting potential
sample_day_consumption = [0.21, 0.60, 1.01, 0.77, 0.30, 0.24, 0.18, 0.15, 0.12, 0.10, 0.08, 0.06, 
                         0.03, 0.08, 0.12, 0.15, 0.14, 0.11, 0.06, 0.18, 0.48, 0.24, 0.24, 0.21]
sample_day_generation = [0, 0, 0, 0, 0, 0, 0.0005, 0.001, 0.0014, 0.0019, 0.006, 0.028, 
                        0.078, 0.124, 0.149, 0.141, 0.114, 0.069, 0.028, 0.007, 0, 0, 0, 0]

# Original pattern
axes[0,0].plot(hours, sample_day_consumption, 'r-', linewidth=2, label='Original Consumption')
axes[0,0].plot(hours, sample_day_generation, 'g-', linewidth=2, label='Generation')
axes[0,0].fill_between(hours, sample_day_consumption, alpha=0.3, color='red')
axes[0,0].fill_between(hours, sample_day_generation, alpha=0.3, color='green')
axes[0,0].set_title('Original Daily Pattern', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Hour of Day')
axes[0,0].set_ylabel('Energy (kWh per 30-min)')
axes[0,0].legend()
axes[0,0].grid(True, alpha=0.3)

# Optimized pattern with load shifting
optimized_consumption = sample_day_consumption.copy()
# Shift some evening consumption to midday
optimized_consumption[20] *= 0.7  # Reduce evening peak
optimized_consumption[21] *= 0.7
optimized_consumption[22] *= 0.8
optimized_consumption[13] += 0.15  # Add to midday
optimized_consumption[14] += 0.15
optimized_consumption[15] += 0.10

axes[0,1].plot(hours, optimized_consumption, 'r--', linewidth=2, label='Optimized Consumption')
axes[0,1].plot(hours, sample_day_generation, 'g-', linewidth=2, label='Generation')
axes[0,1].fill_between(hours, optimized_consumption, alpha=0.3, color='red')
axes[0,1].fill_between(hours, sample_day_generation, alpha=0.3, color='green')
axes[0,1].set_title('Optimized Pattern (Load Shifted)', fontsize=12, fontweight='bold')
axes[0,1].set_xlabel('Hour of Day')
axes[0,1].set_ylabel('Energy (kWh per 30-min)')
axes[0,1].legend()
axes[0,1].grid(True, alpha=0.3)

# Cost comparison
original_net = [c - g for c, g in zip(sample_day_consumption, sample_day_generation)]
optimized_net = [c - g for c, g in zip(optimized_consumption, sample_day_generation)]

import_rate = 0.25
export_rate = 0.15

original_cost = sum([max(0, net) * import_rate - min(0, net) * export_rate for net in original_net])
optimized_cost = sum([max(0, net) * import_rate - min(0, net) * export_rate for net in optimized_net])
daily_savings = original_cost - optimized_cost

axes[1,0].bar(['Original', 'Optimized'], [original_cost, optimized_cost], 
              color=['red', 'green'], alpha=0.7)
axes[1,0].set_title(f'Daily Cost Comparison\nSavings: €{daily_savings:.3f}/day', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Daily Energy Cost (€)')
axes[1,0].grid(True, alpha=0.3)

# Add cost values on bars
axes[1,0].text(0, original_cost + 0.01, f'€{original_cost:.3f}', ha='center', va='bottom', fontweight='bold')
axes[1,0].text(1, optimized_cost + 0.01, f'€{optimized_cost:.3f}', ha='center', va='bottom', fontweight='bold')

# Technology implementation priorities
technologies = ['Smart Plugs\n& Timers', 'Smart Water\nHeater Control', 'EV Charging\nScheduler', 
                'Smart Home\nHub', 'Energy\nMonitoring', 'Advanced\nAutomation']
costs = [200, 300, 800, 400, 500, 1000]
impact_scores = [7, 9, 8, 6, 5, 4]  # Impact score out of 10

# Create scatter plot with cost vs impact
scatter = axes[1,1].scatter(costs, impact_scores, s=[c/5 for c in costs], alpha=0.7, c=impact_scores, cmap='RdYlGn')
axes[1,1].set_xlabel('Implementation Cost (€)')
axes[1,1].set_ylabel('Impact Score (1-10)')
axes[1,1].set_title('Technology Implementation Priority Matrix', fontsize=12, fontweight='bold')
axes[1,1].grid(True, alpha=0.3)

# Add labels for each technology
for i, tech in enumerate(technologies):
    axes[1,1].annotate(tech, (costs[i], impact_scores[i]), xytext=(5, 5), 
                      textcoords='offset points', fontsize=9, ha='left')

plt.tight_layout()
plt.savefig('/home/ubuntu/implementation_strategy.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. MONTHLY OPTIMIZATION POTENTIAL
fig, axes = plt.subplots(2, 1, figsize=(15, 10))

# Monthly load shifting potential
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
monthly_potential = [12, 14, 16, 18, 22, 25, 24, 20, 18, 16, 14, 12]  # €/month potential
monthly_baseline = [8, 10, 12, 14, 18, 20, 19, 16, 14, 12, 10, 8]  # Realistic achievement

axes[0].bar(months, monthly_potential, alpha=0.7, color='lightblue', label='Maximum Potential')
axes[0].bar(months, monthly_baseline, alpha=0.9, color='darkblue', label='Realistic Target')
axes[0].set_title('Monthly Load Shifting Savings Potential', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Monthly Savings (€)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Cumulative savings over time
cumulative_realistic = np.cumsum(monthly_baseline)
cumulative_potential = np.cumsum(monthly_potential)

axes[1].plot(months, cumulative_realistic, 'o-', linewidth=3, markersize=8, color='darkblue', label='Realistic Cumulative')
axes[1].plot(months, cumulative_potential, 's--', linewidth=2, markersize=6, color='lightblue', label='Maximum Potential')
axes[1].fill_between(months, cumulative_realistic, alpha=0.3, color='darkblue')
axes[1].set_title('Cumulative Annual Savings Progression', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Cumulative Savings (€)')
axes[1].set_xlabel('Month')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# Add final values
axes[1].text(11, cumulative_realistic[-1] + 5, f'€{cumulative_realistic[-1]:.0f}', 
            ha='center', va='bottom', fontweight='bold', color='darkblue')
axes[1].text(11, cumulative_potential[-1] + 5, f'€{cumulative_potential[-1]:.0f}', 
            ha='center', va='bottom', fontweight='bold', color='lightblue')

plt.tight_layout()
plt.savefig('/home/ubuntu/monthly_optimization_potential.png', dpi=300, bbox_inches='tight')
plt.close()

print("Optimization visualizations created successfully!")
print("\nGenerated files:")
print("- load_shifting_analysis.png")
print("- implementation_strategy.png") 
print("- monthly_optimization_potential.png")

