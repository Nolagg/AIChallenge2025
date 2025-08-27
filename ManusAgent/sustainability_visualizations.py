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

print("Creating sustainability benefits visualizations...")

# 1. CARBON FOOTPRINT REDUCTION BY APPLIANCE
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Carbon reduction by appliance
appliances = ['Immersion\nHeater', 'EV Charging\n(if applicable)', 'Pool Pump\n(if applicable)', 
              'Dishwasher', 'Washing\nMachine']
co2_reductions = [352.6, 388.4, 275.9, 70.5, 43.4]  # kg CO2/year
colors = ['darkgreen', 'green', 'forestgreen', 'lightgreen', 'lime']

bars = axes[0,0].bar(appliances, co2_reductions, color=colors, alpha=0.8, edgecolor='black', linewidth=0.5)
axes[0,0].set_title('Annual CO₂ Reduction by Appliance Load Shifting', fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('CO₂ Reduction (kg/year)')
axes[0,0].tick_params(axis='x', rotation=45)
axes[0,0].grid(True, alpha=0.3)

# Add value labels
for bar, value in zip(bars, co2_reductions):
    height = bar.get_height()
    axes[0,0].text(bar.get_x() + bar.get_width()/2., height + 5,
                   f'{value:.0f} kg', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Total annual impact
total_co2_reduction = sum(co2_reductions)
axes[0,0].text(0.02, 0.98, f'Total Annual Reduction:\n{total_co2_reduction:.0f} kg CO₂\n({total_co2_reduction/1000:.1f} tonnes)', 
               transform=axes[0,0].transAxes, fontsize=12, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.8), fontweight='bold')

# Carbon intensity by hour showing optimization opportunity
hours = range(24)
carbon_intensity = [320, 310, 300, 295, 300, 310, 350, 380, 400, 390, 370, 350,
                   280, 260, 250, 240, 260, 290, 420, 450, 480, 470, 440, 380]

axes[0,1].plot(hours, carbon_intensity, 'r-', linewidth=3, marker='o', markersize=4, alpha=0.8)
axes[0,1].fill_between(hours, carbon_intensity, alpha=0.3, color='red')

# Highlight optimization windows
optimal_hours = [12, 13, 14, 15]  # Low carbon midday
peak_hours = [18, 19, 20, 21]     # High carbon evening

for hour in optimal_hours:
    axes[0,1].axvspan(hour-0.4, hour+0.4, alpha=0.3, color='green', label='Optimal (Low Carbon)' if hour == 12 else "")
for hour in peak_hours:
    axes[0,1].axvspan(hour-0.4, hour+0.4, alpha=0.3, color='red', label='Peak (High Carbon)' if hour == 18 else "")

axes[0,1].set_title('Ireland Grid Carbon Intensity by Hour', fontsize=14, fontweight='bold')
axes[0,1].set_xlabel('Hour of Day')
axes[0,1].set_ylabel('Carbon Intensity (gCO₂/kWh)')
axes[0,1].legend()
axes[0,1].grid(True, alpha=0.3)
axes[0,1].set_xticks(range(0, 24, 2))

# Environmental equivalents
equivalents = ['Car Driving\nAvoided', 'Trees Planted\nEquivalent', 'Homes Powered\nfor 1 Year']
equivalent_values = [9424, 51.4, 0.3]  # km, trees, homes
equivalent_units = ['km/year', 'trees', 'homes']

bars = axes[1,0].bar(equivalents, equivalent_values, 
                     color=['blue', 'green', 'orange'], alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1,0].set_title('Environmental Impact Equivalents\n(1,131 kg CO₂ reduction)', fontsize=14, fontweight='bold')
axes[1,0].set_ylabel('Equivalent Impact')
axes[1,0].tick_params(axis='x', rotation=45)
axes[1,0].grid(True, alpha=0.3)

# Add value labels with units
for bar, value, unit in zip(bars, equivalent_values, equivalent_units):
    height = bar.get_height()
    axes[1,0].text(bar.get_x() + bar.get_width()/2., height + max(equivalent_values)*0.02,
                   f'{value:.0f}\n{unit}', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Long-term carbon savings projection
years = range(1, 21)
annual_co2_reduction = 1131  # kg CO2/year
cumulative_co2_savings = [annual_co2_reduction * year for year in years]

# Account for grid decarbonization (3% per year reduction in carbon intensity)
grid_decarbonization_rate = 0.03
adjusted_savings = []
for year in years:
    grid_factor = (1 - grid_decarbonization_rate) ** year
    adjusted_annual = annual_co2_reduction * grid_factor
    if year == 1:
        adjusted_savings.append(adjusted_annual)
    else:
        adjusted_savings.append(adjusted_savings[-1] + adjusted_annual)

axes[1,1].plot(years, [x/1000 for x in cumulative_co2_savings], 'b-', linewidth=2, 
               label='Static Grid Carbon', alpha=0.7)
axes[1,1].plot(years, [x/1000 for x in adjusted_savings], 'g-', linewidth=3, 
               label='With Grid Decarbonization', alpha=0.9)
axes[1,1].fill_between(years, [x/1000 for x in adjusted_savings], alpha=0.3, color='green')

axes[1,1].set_title('20-Year Cumulative CO₂ Savings', fontsize=14, fontweight='bold')
axes[1,1].set_xlabel('Years')
axes[1,1].set_ylabel('Cumulative CO₂ Savings (tonnes)')
axes[1,1].legend()
axes[1,1].grid(True, alpha=0.3)

# Add milestone annotations
milestone_years = [5, 10, 15, 20]
for year in milestone_years:
    savings_tonnes = adjusted_savings[year-1] / 1000
    axes[1,1].annotate(f'{savings_tonnes:.1f}t', 
                      xy=(year, savings_tonnes), xytext=(year, savings_tonnes + 1),
                      arrowprops=dict(arrowstyle='->', color='darkgreen', lw=1.5),
                      fontsize=10, ha='center', color='darkgreen', fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/sustainability_benefits_overview.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. LOAD SHIFTING VS BATTERY STORAGE SUSTAINABILITY COMPARISON
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Carbon reduction comparison
strategies = ['Load Shifting\nOnly', 'Battery Storage\nOnly', 'Combined\nApproach']
co2_reductions = [1131, 255, 1386]  # kg CO2/year
implementation_costs = [2000, 4500, 6500]  # euros
carbon_per_euro = [x/y for x, y in zip(co2_reductions, implementation_costs)]

bars = axes[0,0].bar(strategies, co2_reductions, 
                     color=['green', 'blue', 'purple'], alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,0].set_title('Annual CO₂ Reduction by Strategy', fontsize=14, fontweight='bold')
axes[0,0].set_ylabel('CO₂ Reduction (kg/year)')
axes[0,0].grid(True, alpha=0.3)

for bar, value in zip(bars, co2_reductions):
    height = bar.get_height()
    axes[0,0].text(bar.get_x() + bar.get_width()/2., height + 20,
                   f'{value} kg', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Carbon efficiency (CO2 reduction per euro invested)
bars = axes[0,1].bar(strategies, carbon_per_euro, 
                     color=['green', 'blue', 'purple'], alpha=0.7, edgecolor='black', linewidth=0.5)
axes[0,1].set_title('Carbon Efficiency\n(CO₂ Reduction per € Invested)', fontsize=14, fontweight='bold')
axes[0,1].set_ylabel('kg CO₂ per € invested')
axes[0,1].grid(True, alpha=0.3)

for bar, value in zip(bars, carbon_per_euro):
    height = bar.get_height()
    axes[0,1].text(bar.get_x() + bar.get_width()/2., height + 0.01,
                   f'{value:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=11)

# Lifecycle carbon analysis
lifecycle_categories = ['Manufacturing\nFootprint', 'Annual Carbon\nBenefit', 'Net Annual\nBenefit']
load_shifting_values = [6.4, 1131, 1124.5]
battery_storage_values = [60, 315, 255]

x = np.arange(len(lifecycle_categories))
width = 0.35

bars1 = axes[1,0].bar(x - width/2, load_shifting_values, width, 
                      label='Load Shifting', color='green', alpha=0.7)
bars2 = axes[1,0].bar(x + width/2, battery_storage_values, width, 
                      label='Battery Storage', color='blue', alpha=0.7)

axes[1,0].set_title('Lifecycle Carbon Analysis Comparison', fontsize=14, fontweight='bold')
axes[1,0].set_ylabel('Carbon Impact (kg CO₂/year)')
axes[1,0].set_xticks(x)
axes[1,0].set_xticklabels(lifecycle_categories)
axes[1,0].legend()
axes[1,0].grid(True, alpha=0.3)

# Grid impact benefits
grid_benefits = ['Peak Demand\nReduction', 'Renewable\nIntegration', 'Grid Stability\nImprovement', 
                'Fossil Fuel\nDisplacement']
impact_scores = [9, 8, 7, 9]  # Relative impact scores (1-10)

bars = axes[1,1].bar(grid_benefits, impact_scores, 
                     color=['red', 'green', 'blue', 'orange'], alpha=0.7, edgecolor='black', linewidth=0.5)
axes[1,1].set_title('Grid System Benefits\n(Load Shifting Impact Score)', fontsize=14, fontweight='bold')
axes[1,1].set_ylabel('Impact Score (1-10)')
axes[1,1].tick_params(axis='x', rotation=45)
axes[1,1].grid(True, alpha=0.3)
axes[1,1].set_ylim(0, 10)

for bar, score in zip(bars, impact_scores):
    height = bar.get_height()
    axes[1,1].text(bar.get_x() + bar.get_width()/2., height + 0.1,
                   f'{score}/10', ha='center', va='bottom', fontweight='bold', fontsize=11)

plt.tight_layout()
plt.savefig('/home/ubuntu/sustainability_strategy_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. SEASONAL SUSTAINABILITY IMPACT
fig, axes = plt.subplots(2, 1, figsize=(15, 10))

# Monthly carbon reduction potential
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
# Higher carbon reduction in winter (higher grid carbon intensity) and summer (more load shifting potential)
monthly_co2_reduction = [110, 105, 95, 85, 90, 95, 100, 105, 90, 95, 105, 115]  # kg CO2/month

bars = axes[0].bar(months, monthly_co2_reduction, 
                   color=['blue' if x > 100 else 'green' if x > 90 else 'orange' for x in monthly_co2_reduction], 
                   alpha=0.7, edgecolor='black', linewidth=0.5)

axes[0].set_title('Monthly CO₂ Reduction Through Load Shifting', fontsize=14, fontweight='bold')
axes[0].set_ylabel('CO₂ Reduction (kg/month)')
axes[0].grid(True, alpha=0.3)

# Add seasonal annotations
axes[0].annotate('Winter: Higher grid\ncarbon intensity\nincreases benefits', 
                xy=(1, 105), xytext=(3, 125),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5),
                fontsize=10, ha='center', color='blue', fontweight='bold')

axes[0].annotate('Summer: More solar\ngeneration enables\ngreater load shifting', 
                xy=(6, 100), xytext=(8, 120),
                arrowprops=dict(arrowstyle='->', color='green', lw=1.5),
                fontsize=10, ha='center', color='green', fontweight='bold')

# Ireland's renewable energy growth and carbon intensity reduction
years_future = range(2025, 2051)
baseline_carbon_intensity = 350  # gCO2/kWh in 2025
renewable_growth_rate = 0.03  # 3% annual improvement
carbon_intensity_projection = [baseline_carbon_intensity * (1 - renewable_growth_rate)**(year-2025) 
                              for year in years_future]

axes[1].plot(years_future, carbon_intensity_projection, 'g-', linewidth=3, marker='o', markersize=4)
axes[1].fill_between(years_future, carbon_intensity_projection, alpha=0.3, color='green')

# Add milestone markers
milestone_years = [2030, 2035, 2040, 2045, 2050]
for year in milestone_years:
    if year <= 2050:
        carbon_value = baseline_carbon_intensity * (1 - renewable_growth_rate)**(year-2025)
        axes[1].axvline(x=year, color='red', linestyle='--', alpha=0.7)
        axes[1].text(year, carbon_value + 20, f'{year}\n{carbon_value:.0f}g', 
                    ha='center', va='bottom', fontsize=9, fontweight='bold', color='red')

axes[1].set_title('Ireland Grid Decarbonization Projection\n(Impact on Load Shifting Benefits)', 
                 fontsize=14, fontweight='bold')
axes[1].set_xlabel('Year')
axes[1].set_ylabel('Grid Carbon Intensity (gCO₂/kWh)')
axes[1].grid(True, alpha=0.3)

# Add annotation about continued benefits
axes[1].text(0.02, 0.98, 'Load shifting remains beneficial\neven as grid decarbonizes:\n• Reduces peak demand stress\n• Maximizes renewable utilization\n• Supports grid stability', 
            transform=axes[1].transAxes, fontsize=11, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

plt.tight_layout()
plt.savefig('/home/ubuntu/seasonal_sustainability_trends.png', dpi=300, bbox_inches='tight')
plt.close()

print("Sustainability visualizations created successfully!")
print("\nGenerated files:")
print("- sustainability_benefits_overview.png")
print("- sustainability_strategy_comparison.png") 
print("- seasonal_sustainability_trends.png")

