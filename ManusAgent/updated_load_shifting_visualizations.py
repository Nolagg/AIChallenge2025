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

print("Creating updated visualizations with actual time-of-use rates...")

# Define actual rate structure
def get_electricity_rate(hour):
    """Return electricity rate in €/kWh based on time of day"""
    if 2 <= hour < 5:  # EV rate: 2am-5am
        return 0.0854
    elif 5 <= hour < 8:  # Night rate: 5am-8am
        return 0.2527
    elif 8 <= hour < 17:  # Day rate: 8am-5pm
        return 0.3351
    elif 17 <= hour < 19:  # Peak rate: 5pm-7pm
        return 0.4673
    elif 19 <= hour < 23:  # Day rate: 7pm-11pm
        return 0.3351
    else:  # Night rate: 11pm-2am
        return 0.2527

# 1. TIME-OF-USE RATE STRUCTURE AND OPTIMIZATION OPPORTUNITIES
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Electricity rates by hour
hours = range(24)
rates = [get_electricity_rate(hour) for hour in hours]
rate_colors = []
for hour in hours:
    if 2 <= hour < 5:
        rate_colors.append('green')  # EV rate
    elif 17 <= hour < 19:
        rate_colors.append('red')    # Peak rate
    elif 8 <= hour < 17 or 19 <= hour < 23:
        rate_colors.append('orange') # Day rate
    else:
        rate_colors.append('blue')   # Night rate

bars = axes[0,0].bar(hours, rates, color=rate_colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,0].set_title('Time-of-Use Electricity Rates', fontsize=14, fontweight='bold')
axes[0,0].set_xlabel('Hour of Day')
axes[0,0].set_ylabel('Rate (€/kWh)')
axes[0,0].grid(True, alpha=0.3)
axes[0,0].set_xticks(range(0, 24, 2))

# Add rate period labels
axes[0,0].text(3, 0.45, 'EV Rate\n8.54¢/kWh\n(2-5 AM)', ha='center', va='center', 
               bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8), fontweight='bold')
axes[0,0].text(18, 0.45, 'Peak Rate\n46.73¢/kWh\n(5-7 PM)', ha='center', va='center',
               bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.8), fontweight='bold')
axes[0,0].text(12, 0.45, 'Day Rate\n33.51¢/kWh', ha='center', va='center',
               bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8), fontweight='bold')

# Appliance savings potential with actual rates
appliances = ['Immersion\nHeater', 'EV Charging\n(if applicable)', 'Heat Pump\nWater Heater', 
              'Storage\nHeaters', 'Dishwasher', 'Tumble\nDryer', 'Washing\nMachine']
annual_savings = [669.09, 557.57, 501.82, 328.11, 98.43, 94.79, 82.03]
rate_differentials = [0.3819, 0.3819, 0.3819, 0.2497, 0.2497, 0.2497, 0.2497]

# Color by rate differential
colors = ['darkred' if x > 0.35 else 'red' if x > 0.3 else 'orange' if x > 0.2 else 'yellow' 
          for x in rate_differentials]

bars = axes[0,1].bar(appliances, annual_savings, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,1].set_title('Annual Savings Potential with Actual Rates', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('Annual Savings (€)')
axes[0,1].tick_params(axis='x', rotation=45)
axes[0,1].grid(True, alpha=0.3)

# Add value labels
for bar, value in zip(bars, annual_savings):
    height = bar.get_height()
    axes[0,1].text(bar.get_x() + bar.get_width()/2., height + 10,
                   f'€{value:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=9)

# Add legend for rate differentials
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor='darkred', label='Peak→EV (€0.38/kWh)'),
                   Patch(facecolor='orange', label='Day→EV (€0.25/kWh)')]
axes[0,1].legend(handles=legend_elements, loc='upper right')

# Pool pump alternatives comparison
alternatives = ['Storage\nHeaters', 'Heat Pump\nWater Heater', 'Workshop\nEquipment', 
                'Underfloor\nHeating', 'Dehumidifier']
alt_savings = [224.73, 364.56, 546.84, 224.73, 546.84]
alt_flexibility = ['Very High', 'High', 'Very High', 'High', 'Very High']
alt_colors = ['green' if x == 'Very High' else 'orange' for x in alt_flexibility]

bars = axes[1,0].bar(alternatives, alt_savings, color=alt_colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1,0].set_title('Pool Pump Alternatives\n(6 kWh daily profile)', fontsize=14, fontweight='bold')
axes[1,0].set_ylabel('Annual Savings Potential (€)')
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,0].grid(True, alpha=0.3)

# Add value labels
for bar, value in zip(bars, alt_savings):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 10,
                   f'€{value:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=9)

# Add flexibility legend
legend_elements = [Patch(facecolor='green', label='Very High Flexibility'),
                   Patch(facecolor='orange', label='High Flexibility')]
axes[1,0].legend(handles=legend_elements, loc='upper right')

# Rate arbitrage opportunities
time_periods = ['EV Rate\n(2-5 AM)', 'Night Rate\n(11PM-2AM,\n5-8AM)', 'Day Rate\n(8AM-5PM,\n7-11PM)', 'Peak Rate\n(5-7 PM)']
period_rates = [0.0854, 0.2527, 0.3351, 0.4673]
arbitrage_vs_ev = [0, 0.1673, 0.2497, 0.3819]

bars1 = axes[1,1].bar([x-0.2 for x in range(len(time_periods))], period_rates, 0.4, 
                      label='Actual Rate', color=['green', 'blue', 'orange', 'red'], alpha=0.7)
bars2 = axes[1,1].bar([x+0.2 for x in range(len(time_periods))], arbitrage_vs_ev, 0.4, 
                      label='Savings vs EV Rate', color='purple', alpha=0.7)

axes[1,1].set_title('Rate Arbitrage Opportunities', fontsize=14, fontweight='bold')
axes[1,1].set_ylabel('Rate (€/kWh)')
axes[1,1].set_xticks(range(len(time_periods)))
axes[1,1].set_xticklabels(time_periods)
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3)

# Add percentage savings labels
for i, (rate, arbitrage) in enumerate(zip(period_rates, arbitrage_vs_ev)):
    if arbitrage > 0:
        savings_percent = (arbitrage / rate) * 100
        axes[1,1].text(i+0.2, arbitrage + 0.01, f'{savings_percent:.0f}%\nsavings', 
                      ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/updated_rate_analysis_overview.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. OPTIMAL SCHEDULING STRATEGY
fig, axes = plt.subplots(2, 1, figsize=(15, 10))

# Current vs optimized daily cost profile
hours = range(24)
current_consumption = [0.08, 0.08, 0.10, 0.12, 0.08, 0.06, 0.05, 0.04, 0.03, 0.03, 0.03, 0.04, 
                      0.06, 0.08, 0.12, 0.15, 0.14, 0.11, 0.18, 0.25, 0.48, 0.35, 0.20, 0.12]

# Optimized consumption (major loads shifted to EV rate hours)
optimized_consumption = current_consumption.copy()
# Shift immersion heater (6 kWh over 2 hours) from 6-8 PM to 2-4 AM
optimized_consumption[2] += 0.15  # 2 AM
optimized_consumption[3] += 0.15  # 3 AM
optimized_consumption[18] -= 0.15  # 6 PM
optimized_consumption[19] -= 0.15  # 7 PM

# Shift other appliances from evening to EV rate hours
optimized_consumption[4] += 0.08  # 4 AM (washing machine, dishwasher, dryer)
optimized_consumption[20] -= 0.04  # 8 PM
optimized_consumption[21] -= 0.04  # 9 PM

# Calculate hourly costs
current_costs = [cons * get_electricity_rate(hour) for hour, cons in enumerate(current_consumption)]
optimized_costs = [cons * get_electricity_rate(hour) for hour, cons in enumerate(optimized_consumption)]

# Plot consumption patterns
axes[0].plot(hours, current_consumption, 'r-', linewidth=3, label='Current Pattern', alpha=0.8)
axes[0].plot(hours, optimized_consumption, 'g--', linewidth=3, label='Optimized Pattern', alpha=0.8)

# Highlight rate periods
ev_hours = [2, 3, 4]
peak_hours = [17, 18]
for hour in ev_hours:
    axes[0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='green')
for hour in peak_hours:
    axes[0].axvspan(hour-0.4, hour+0.4, alpha=0.2, color='red')

axes[0].set_title('Daily Load Pattern: Current vs Optimized', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Hour of Day')
axes[0].set_ylabel('Energy Consumption (kWh per 30-min)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)
axes[0].set_xticks(range(0, 24, 2))

# Add annotations
axes[0].annotate('EV Rate Window\n(2-5 AM)\n8.54¢/kWh', xy=(3, 0.25), xytext=(6, 0.4),
                arrowprops=dict(arrowstyle='->', color='green', lw=2),
                fontsize=11, ha='center', color='green', fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8))

axes[0].annotate('Peak Rate Window\n(5-7 PM)\n46.73¢/kWh', xy=(18, 0.18), xytext=(15, 0.35),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=11, ha='center', color='red', fontweight='bold',
                bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.8))

# Plot hourly costs
axes[1].bar([x-0.2 for x in hours], current_costs, 0.4, label='Current Costs', 
           color='red', alpha=0.7)
axes[1].bar([x+0.2 for x in hours], optimized_costs, 0.4, label='Optimized Costs', 
           color='green', alpha=0.7)

axes[1].set_title('Hourly Electricity Costs: Current vs Optimized', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Hour of Day')
axes[1].set_ylabel('Hourly Cost (€)')
axes[1].legend()
axes[1].grid(True, alpha=0.3)
axes[1].set_xticks(range(0, 24, 2))

# Calculate and display total daily savings
current_daily_cost = sum(current_costs)
optimized_daily_cost = sum(optimized_costs)
daily_savings = current_daily_cost - optimized_daily_cost
annual_savings = daily_savings * 365

axes[1].text(0.02, 0.98, f'Daily Savings: €{daily_savings:.3f}\nAnnual Savings: €{annual_savings:.0f}', 
            transform=axes[1].transAxes, fontsize=12, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8), fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/optimal_scheduling_strategy.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. IMPLEMENTATION TIMELINE WITH ACTUAL SAVINGS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Phase implementation with updated savings
phases = ['Phase 1\n(Manual +\nSmart Plugs)', 'Phase 2\n(Water\nHeating)', 'Phase 3\n(Smart Home\nIntegration)', 
          'Phase 4\n(EV Charging)', 'Phase 5\n(Advanced\nSystems)']
cumulative_savings = [275, 944, 1044, 1602, 1702]  # Updated with actual rates
cumulative_investment = [170, 469, 688, 1587, 1986]

bars = axes[0,0].bar(phases, cumulative_savings, color=['lightgreen', 'green', 'blue', 'purple', 'red'], 
                     alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,0].set_title('Cumulative Annual Savings by Phase\n(Updated with Actual Rates)', 
                    fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('Annual Savings (€)')
axes[0,0].tick_params(axis='x', rotation=45)
axes[0,0].grid(True, alpha=0.3)

# Add value labels
for bar, value in zip(bars, cumulative_savings):
    height = bar.get_height()
    axes[0,0].text(bar.get_x() + bar.get_width()/2., height + 20,
                   f'€{value}', ha='center', va='bottom', fontweight='bold', fontsize=10)

# ROI by phase
roi_percentages = [(savings / investment * 100) for savings, investment in zip(cumulative_savings, cumulative_investment)]

bars = axes[0,1].bar(phases, roi_percentages, color=['lightgreen', 'green', 'blue', 'purple', 'red'], 
                     alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,1].set_title('Return on Investment by Phase', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('Annual ROI (%)')
axes[0,1].tick_params(axis='x', rotation=45)
axes[0,1].grid(True, alpha=0.3)

# Add ROI labels
for bar, roi in zip(bars, roi_percentages):
    height = bar.get_height()
    axes[0,1].text(bar.get_x() + bar.get_width()/2., height + 5,
                   f'{roi:.0f}%', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Add 20% ROI threshold line
axes[0,1].axhline(y=20, color='red', linestyle='--', alpha=0.7, label='20% ROI Threshold')
axes[0,1].legend()

# Monthly progression
months = ['Month 1', 'Month 2', 'Month 3', 'Month 4', 'Month 5', 'Month 6+']
monthly_savings = [46, 79, 87, 134, 142, 142]  # Updated monthly progression

bars = axes[1,0].bar(months, monthly_savings, color='green', alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1,0].set_title('Monthly Savings Progression\n(Updated with Actual Rates)', 
                    fontsize=14, fontweight='bold')
axes[1,0].set_ylabel('Monthly Savings (€)')
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,0].grid(True, alpha=0.3)

# Add value labels
for bar, value in zip(bars, monthly_savings):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 2,
                   f'€{value}', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Rate differential impact
rate_scenarios = ['Peak→EV\n(81.7% savings)', 'Day→EV\n(74.5% savings)', 'Peak→Day\n(28.3% savings)', 
                  'Day→Night\n(24.6% savings)']
scenario_differentials = [0.3819, 0.2497, 0.1322, 0.0824]
scenario_colors = ['darkred', 'red', 'orange', 'yellow']

bars = axes[1,1].bar(rate_scenarios, scenario_differentials, color=scenario_colors, 
                     alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1,1].set_title('Rate Differential Opportunities', fontsize=14, fontweight='bold')
axes[1,1].set_ylabel('Rate Differential (€/kWh)')
axes[1,1].tick_params(axis='x', rotation=45)
axes[1,1].grid(True, alpha=0.3)

# Add differential labels
for bar, value in zip(bars, scenario_differentials):
    height = bar.get_height()
    axes[1,1].text(bar.get_x() + bar.get_width()/2., height + 0.005,
                   f'€{value:.3f}', ha='center', va='bottom', fontweight='bold', fontsize=10)

plt.tight_layout()
plt.savefig('/home/ubuntu/updated_implementation_timeline.png', dpi=300, bbox_inches='tight')
plt.close()

print("Updated visualizations created successfully!")
print("\nGenerated files:")
print("- updated_rate_analysis_overview.png")
print("- optimal_scheduling_strategy.png")
print("- updated_implementation_timeline.png")

