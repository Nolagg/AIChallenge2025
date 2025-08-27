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

print("Creating load shifting plan visualizations...")

# 1. APPLIANCE SAVINGS POTENTIAL
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Appliance savings potential
appliances = ['Immersion\nHeater', 'EV Charger\n(if applicable)', 'Washing\nMachine', 
              'Dishwasher', 'Tumble\nDryer', 'Pool Pump\n(if applicable)', 
              'Storage\nHeaters', 'Electric\nShower']
annual_savings = [219, 292, 36.5, 43.8, 47.5, 219, 438, 76.7]
implementation_costs = [150, 800, 50, 50, 50, 100, 300, 0]
priorities = [1, 1, 2, 3, 4, 2, 5, 8]

# Create color map based on priority
colors = ['darkgreen' if p <= 2 else 'green' if p <= 4 else 'orange' if p <= 6 else 'red' 
          for p in priorities]

bars = axes[0,0].bar(appliances, annual_savings, color=colors, alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,0].set_title('Annual Savings Potential by Appliance', fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('Annual Savings (€)')
axes[0,0].tick_params(axis='x', rotation=45)
axes[0,0].grid(True, alpha=0.3)

# Add value labels on bars
for bar, value in zip(bars, annual_savings):
    height = bar.get_height()
    axes[0,0].text(bar.get_x() + bar.get_width()/2., height + 5,
                   f'€{value:.0f}', ha='center', va='bottom', fontweight='bold', fontsize=9)

# Add legend for priority colors
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor='darkgreen', label='High Priority (1-2)'),
                   Patch(facecolor='green', label='Medium Priority (3-4)'),
                   Patch(facecolor='orange', label='Low Priority (5-6)'),
                   Patch(facecolor='red', label='Behavioral Only (7-8)')]
axes[0,0].legend(handles=legend_elements, loc='upper right')

# Implementation cost vs savings scatter plot
axes[0,1].scatter(implementation_costs, annual_savings, s=[p*20 for p in priorities], 
                  c=colors, alpha=0.7, edgecolors='black', linewidth=1)

# Add labels for each point
for i, appliance in enumerate(appliances):
    axes[0,1].annotate(appliance.replace('\n', ' '), 
                      (implementation_costs[i], annual_savings[i]),
                      xytext=(5, 5), textcoords='offset points', fontsize=8)

axes[0,1].set_xlabel('Implementation Cost (€)')
axes[0,1].set_ylabel('Annual Savings (€)')
axes[0,1].set_title('Cost vs Savings Analysis\n(Bubble size = Priority)', fontsize=14, fontweight='bold')
axes[0,1].grid(True, alpha=0.3)

# Monthly savings progression
months = ['Month 1', 'Month 2', 'Month 3', 'Month 4', 'Month 5', 'Month 6+']
monthly_savings = [30, 60, 120, 160, 200, 240]
cumulative_investment = [100, 300, 600, 1000, 1500, 2000]

ax2 = axes[1,0]
ax3 = ax2.twinx()

bars = ax2.bar(months, monthly_savings, alpha=0.7, color='green', label='Monthly Savings')
line = ax3.plot(months, cumulative_investment, 'ro-', linewidth=3, markersize=8, 
                label='Cumulative Investment')

ax2.set_title('Implementation Timeline: Savings Growth', fontsize=14, fontweight='bold')
ax2.set_ylabel('Monthly Savings (€)', color='green')
ax3.set_ylabel('Cumulative Investment (€)', color='red')
ax2.tick_params(axis='x', rotation=45)
ax2.grid(True, alpha=0.3)

# Add payback period annotations
for i, (month, savings, investment) in enumerate(zip(months, monthly_savings, cumulative_investment)):
    if savings > 0:
        payback_months = investment / savings
        if payback_months <= 60:  # Only show reasonable payback periods
            ax2.text(i, savings + 10, f'{payback_months:.0f}m\npayback', 
                    ha='center', va='bottom', fontsize=9, fontweight='bold')

# Daily load shifting pattern comparison
hours = range(24)
current_pattern = [0.08, 0.08, 0.10, 0.12, 0.08, 0.06, 0.05, 0.04, 0.03, 0.03, 0.03, 0.04, 
                   0.06, 0.08, 0.12, 0.15, 0.14, 0.11, 0.18, 0.25, 0.48, 0.35, 0.20, 0.12]
solar_generation = [0, 0, 0, 0, 0, 0, 0.001, 0.005, 0.01, 0.02, 0.06, 0.10, 
                    0.13, 0.15, 0.149, 0.14, 0.11, 0.07, 0.03, 0.01, 0, 0, 0, 0]

# Optimized pattern with major appliances shifted
optimized_pattern = current_pattern.copy()
# Shift water heating (3 kWh over 2 hours) from evening to midday
optimized_pattern[13] += 0.15  # 1 PM
optimized_pattern[14] += 0.15  # 2 PM
optimized_pattern[20] -= 0.15  # 8 PM
optimized_pattern[21] -= 0.15  # 9 PM

# Shift washing machine/dishwasher from evening to midday
optimized_pattern[12] += 0.08  # 12 PM
optimized_pattern[15] += 0.08  # 3 PM
optimized_pattern[19] -= 0.08  # 7 PM
optimized_pattern[22] -= 0.08  # 10 PM

axes[1,1].plot(hours, current_pattern, 'r-', linewidth=2, label='Current Pattern', alpha=0.8)
axes[1,1].plot(hours, optimized_pattern, 'b--', linewidth=2, label='Optimized Pattern', alpha=0.8)
axes[1,1].plot(hours, solar_generation, 'g-', linewidth=2, label='Solar Generation', alpha=0.8)

axes[1,1].fill_between(hours, current_pattern, alpha=0.2, color='red')
axes[1,1].fill_between(hours, optimized_pattern, alpha=0.2, color='blue')
axes[1,1].fill_between(hours, solar_generation, alpha=0.2, color='green')

# Highlight optimal shifting window
optimal_hours = [12, 13, 14, 15]
for hour in optimal_hours:
    axes[1,1].axvspan(hour-0.4, hour+0.4, alpha=0.1, color='yellow')

axes[1,1].set_title('Daily Load Pattern: Current vs Optimized', fontsize=14, fontweight='bold')
axes[1,1].set_xlabel('Hour of Day')
axes[1,1].set_ylabel('Energy Consumption (kWh per 30-min)')
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3)
axes[1,1].set_xticks(range(0, 24, 2))

plt.tight_layout()
plt.savefig('/home/ubuntu/load_shifting_plan_overview.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. IMPLEMENTATION PHASES DETAILED VIEW
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Phase 1: Quick wins
phase1_appliances = ['Manual\nScheduling', 'Basic\nTimers', 'Pool Pump\nTimer']
phase1_costs = [0, 50, 50]
phase1_savings = [20, 15, 15]

bars = axes[0,0].bar(phase1_appliances, phase1_savings, color='lightgreen', alpha=0.7)
axes[0,0].set_title('Phase 1: Quick Wins (Weeks 1-2)\nTotal Investment: €100', fontsize=12, fontweight='bold')
axes[0,0].set_ylabel('Monthly Savings (€)')
axes[0,0].grid(True, alpha=0.3)

for bar, cost, savings in zip(bars, phase1_costs, phase1_savings):
    height = bar.get_height()
    axes[0,0].text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'€{savings}/m\n(€{cost} cost)', ha='center', va='bottom', fontsize=9, fontweight='bold')

# Phase 2: Smart plugs
phase2_appliances = ['Washing\nMachine', 'Dishwasher', 'Tumble\nDryer', 'Small\nAppliances']
phase2_costs = [15, 15, 15, 15]
phase2_savings = [8, 10, 10, 7]

bars = axes[0,1].bar(phase2_appliances, phase2_savings, color='green', alpha=0.7)
axes[0,1].set_title('Phase 2: Smart Plugs (Weeks 3-4)\nAdditional Investment: €60', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Monthly Savings (€)')
axes[0,1].grid(True, alpha=0.3)

for bar, cost, savings in zip(bars, phase2_costs, phase2_savings):
    height = bar.get_height()
    axes[0,1].text(bar.get_x() + bar.get_width()/2., height + 0.3,
                   f'€{savings}/m', ha='center', va='bottom', fontsize=9, fontweight='bold')

# Phase 3: Water heating optimization
water_heating_options = ['Basic Timer\n(€65)', 'Smart Controller\n(€199)', 'Premium System\n(€299)']
water_heating_savings = [15, 18, 20]
water_heating_features = ['Manual programming', 'App control + scheduling', 'AI optimization + weather']

bars = axes[1,0].bar(water_heating_options, water_heating_savings, 
                     color=['orange', 'blue', 'purple'], alpha=0.7)
axes[1,0].set_title('Phase 3: Water Heating Options (Month 2)', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Monthly Savings (€)')
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,0].grid(True, alpha=0.3)

for bar, savings, features in zip(bars, water_heating_savings, water_heating_features):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'€{savings}/m', ha='center', va='bottom', fontsize=9, fontweight='bold')

# ROI comparison by implementation phase
phases = ['Phase 1\n(Quick Wins)', 'Phase 2\n(Smart Plugs)', 'Phase 3\n(Water Heating)', 
          'Phase 4\n(Integration)', 'Phase 5\n(Advanced)']
cumulative_costs = [100, 160, 460, 860, 1360]
cumulative_monthly_savings = [50, 85, 140, 180, 240]
roi_percentages = [(savings * 12 / cost * 100) for cost, savings in zip(cumulative_costs, cumulative_monthly_savings)]

bars = axes[1,1].bar(phases, roi_percentages, color=['lightgreen', 'green', 'blue', 'purple', 'red'], alpha=0.7)
axes[1,1].set_title('Return on Investment by Phase', fontsize=12, fontweight='bold')
axes[1,1].set_ylabel('Annual ROI (%)')
axes[1,1].tick_params(axis='x', rotation=45)
axes[1,1].grid(True, alpha=0.3)

# Add ROI percentage labels
for bar, roi in zip(bars, roi_percentages):
    height = bar.get_height()
    axes[1,1].text(bar.get_x() + bar.get_width()/2., height + 5,
                   f'{roi:.0f}%', ha='center', va='bottom', fontsize=10, fontweight='bold')

# Add horizontal line at 20% ROI (good investment threshold)
axes[1,1].axhline(y=20, color='red', linestyle='--', alpha=0.7, label='20% ROI Threshold')
axes[1,1].legend()

plt.tight_layout()
plt.savefig('/home/ubuntu/implementation_phases_detail.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. SEASONAL OPTIMIZATION STRATEGY
fig, axes = plt.subplots(2, 1, figsize=(15, 10))

# Monthly optimization potential
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
winter_savings = [15, 18, 25, 30, 35, 40, 38, 32, 28, 22, 18, 16]  # Lower in winter
summer_peak = [25, 28, 35, 40, 45, 50, 48, 42, 38, 32, 28, 26]    # Higher potential in summer

axes[0].plot(months, winter_savings, 'b-o', linewidth=2, markersize=6, label='Conservative Estimate')
axes[0].plot(months, summer_peak, 'r-s', linewidth=2, markersize=6, label='Optimistic Potential')
axes[0].fill_between(months, winter_savings, summer_peak, alpha=0.2, color='green')

axes[0].set_title('Monthly Load Shifting Savings Potential', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Monthly Savings (€)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Add seasonal annotations
axes[0].annotate('Winter: Lower solar\ngeneration limits\noptimization potential', 
                xy=(1, 18), xytext=(3, 10),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5),
                fontsize=10, ha='center', color='blue', fontweight='bold')

axes[0].annotate('Summer: Peak\noptimization\nopportunity', 
                xy=(5, 50), xytext=(7, 55),
                arrowprops=dict(arrowstyle='->', color='red', lw=1.5),
                fontsize=10, ha='center', color='red', fontweight='bold')

# Cumulative savings over 5 years
years = range(1, 6)
annual_savings_progression = [1800, 2400, 2700, 2850, 2880]  # Realistic progression
cumulative_savings = np.cumsum(annual_savings_progression)
cumulative_investment = [500, 800, 1200, 1500, 1800]  # Gradual investment
net_benefit = cumulative_savings - cumulative_investment

bars1 = axes[1].bar([y-0.2 for y in years], cumulative_savings, 0.4, 
                    label='Cumulative Savings', color='green', alpha=0.7)
bars2 = axes[1].bar([y+0.2 for y in years], cumulative_investment, 0.4, 
                    label='Cumulative Investment', color='red', alpha=0.7)

# Plot net benefit line
line = axes[1].plot(years, net_benefit, 'bo-', linewidth=3, markersize=8, 
                   label='Net Benefit', color='blue')

axes[1].set_title('5-Year Financial Projection', fontsize=14, fontweight='bold')
axes[1].set_xlabel('Year')
axes[1].set_ylabel('Cumulative Amount (€)')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# Add value labels
for i, (savings, investment, benefit) in enumerate(zip(cumulative_savings, cumulative_investment, net_benefit)):
    axes[1].text(years[i], benefit + 200, f'€{benefit:,.0f}', 
                ha='center', va='bottom', fontsize=10, fontweight='bold', color='blue')

plt.tight_layout()
plt.savefig('/home/ubuntu/seasonal_and_longterm_strategy.png', dpi=300, bbox_inches='tight')
plt.close()

print("Load shifting plan visualizations created successfully!")
print("\nGenerated files:")
print("- load_shifting_plan_overview.png")
print("- implementation_phases_detail.png")
print("- seasonal_and_longterm_strategy.png")

