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

print("Loading historical and forecast data...")

# Load historical data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])
daily_stats = pd.read_csv('/home/ubuntu/daily_energy_stats.csv', index_col=0)
daily_stats.index = pd.to_datetime(daily_stats.index)

# Load forecast data
future_df = pd.read_csv('/home/ubuntu/future_predictions.csv', index_col=0)
future_df.index = pd.to_datetime(future_df.index)
future_monthly = pd.read_csv('/home/ubuntu/future_monthly_predictions.csv', index_col=0)
future_monthly.index = pd.to_datetime(future_monthly.index)

print("Creating forecast visualizations...")

# 1. HISTORICAL VS FORECAST COMPARISON
fig, axes = plt.subplots(3, 1, figsize=(15, 12))

# Daily consumption and generation forecast
last_historical_date = daily_stats.index.max()
forecast_start = future_df.index.min()

# Plot last 6 months of historical data + 12 months forecast
historical_recent = daily_stats[daily_stats.index >= (last_historical_date - timedelta(days=180))]
forecast_12m = future_df[future_df.index <= (forecast_start + timedelta(days=365))]

axes[0].plot(historical_recent.index, historical_recent['daily_consumption'], 
             label='Historical Consumption', color='red', alpha=0.7, linewidth=1)
axes[0].plot(historical_recent.index, historical_recent['daily_generation'], 
             label='Historical Generation', color='green', alpha=0.7, linewidth=1)

axes[0].plot(forecast_12m.index, forecast_12m['predicted_consumption'], 
             label='Forecast Consumption', color='darkred', linestyle='--', linewidth=2)
axes[0].plot(forecast_12m.index, forecast_12m['predicted_generation'], 
             label='Forecast Generation', color='darkgreen', linestyle='--', linewidth=2)

axes[0].axvline(x=last_historical_date, color='black', linestyle=':', alpha=0.7, label='Forecast Start')
axes[0].set_title('Historical vs Forecast: Daily Energy Patterns', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Energy (kWh)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Net energy balance forecast
axes[1].plot(historical_recent.index, historical_recent['daily_net_energy'], 
             label='Historical Net Energy', color='blue', alpha=0.7, linewidth=1)
axes[1].plot(forecast_12m.index, forecast_12m['predicted_net_energy'], 
             label='Forecast Net Energy', color='darkblue', linestyle='--', linewidth=2)

axes[1].axhline(y=0, color='black', linestyle='-', alpha=0.5)
axes[1].axvline(x=last_historical_date, color='black', linestyle=':', alpha=0.7)
axes[1].fill_between(forecast_12m.index, forecast_12m['predicted_net_energy'], 0, 
                     where=(forecast_12m['predicted_net_energy'] >= 0), color='red', alpha=0.2, label='Net Consumption')
axes[1].fill_between(forecast_12m.index, forecast_12m['predicted_net_energy'], 0, 
                     where=(forecast_12m['predicted_net_energy'] < 0), color='green', alpha=0.2, label='Net Generation')

axes[1].set_title('Net Energy Balance Forecast', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Net Energy (kWh)')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# Self-sufficiency ratio forecast
historical_self_sufficiency = (historical_recent['daily_generation'] / historical_recent['daily_consumption'] * 100).fillna(0)
forecast_self_sufficiency = (forecast_12m['predicted_generation'] / forecast_12m['predicted_consumption'] * 100).fillna(0)

axes[2].plot(historical_recent.index, historical_self_sufficiency, 
             label='Historical Self-Sufficiency', color='purple', alpha=0.7, linewidth=1)
axes[2].plot(forecast_12m.index, forecast_self_sufficiency, 
             label='Forecast Self-Sufficiency', color='darkviolet', linestyle='--', linewidth=2)

axes[2].axhline(y=100, color='red', linestyle='--', alpha=0.7, label='100% Self-Sufficient')
axes[2].axvline(x=last_historical_date, color='black', linestyle=':', alpha=0.7)
axes[2].set_title('Self-Sufficiency Ratio Forecast', fontsize=14, fontweight='bold')
axes[2].set_ylabel('Self-Sufficiency (%)')
axes[2].set_xlabel('Date')
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/forecast_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. MONTHLY FORECAST ANALYSIS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Monthly consumption and generation forecast
months = range(1, 13)
month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# Calculate monthly averages from forecast
future_monthly_by_month = future_df.groupby(future_df.index.month).agg({
    'predicted_consumption': 'mean',
    'predicted_generation': 'mean'
})

axes[0,0].bar(months, future_monthly_by_month['predicted_consumption'], 
              color='red', alpha=0.7, label='Forecast Consumption')
axes[0,0].set_title('Forecast: Average Daily Consumption by Month', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Month')
axes[0,0].set_ylabel('Average Daily Consumption (kWh)')
axes[0,0].set_xticks(months)
axes[0,0].set_xticklabels(month_names)
axes[0,0].grid(True, alpha=0.3)

axes[0,1].bar(months, future_monthly_by_month['predicted_generation'], 
              color='green', alpha=0.7, label='Forecast Generation')
axes[0,1].set_title('Forecast: Average Daily Generation by Month', fontsize=12, fontweight='bold')
axes[0,1].set_xlabel('Month')
axes[0,1].set_ylabel('Average Daily Generation (kWh)')
axes[0,1].set_xticks(months)
axes[0,1].set_xticklabels(month_names)
axes[0,1].grid(True, alpha=0.3)

# Monthly self-sufficiency forecast
monthly_self_sufficiency = (future_monthly_by_month['predicted_generation'] / 
                           future_monthly_by_month['predicted_consumption'] * 100)

axes[1,0].bar(months, monthly_self_sufficiency, color='blue', alpha=0.7)
axes[1,0].axhline(y=100, color='red', linestyle='--', alpha=0.7, label='100% Self-Sufficient')
axes[1,0].set_title('Forecast: Monthly Self-Sufficiency Ratio', fontsize=12, fontweight='bold')
axes[1,0].set_xlabel('Month')
axes[1,0].set_ylabel('Self-Sufficiency (%)')
axes[1,0].set_xticks(months)
axes[1,0].set_xticklabels(month_names)
axes[1,0].legend()
axes[1,0].grid(True, alpha=0.3)

# Cost savings forecast by month
import_rate = 0.25
export_rate = 0.15

monthly_consumption_total = future_df.groupby(future_df.index.month)['predicted_consumption'].sum()
monthly_generation_total = future_df.groupby(future_df.index.month)['predicted_generation'].sum()
monthly_net_consumption = monthly_consumption_total - monthly_generation_total

monthly_cost_without_solar = monthly_consumption_total * import_rate
monthly_revenue_from_export = monthly_generation_total * export_rate
monthly_actual_cost = monthly_net_consumption * import_rate
monthly_savings = monthly_cost_without_solar - monthly_actual_cost + monthly_revenue_from_export

axes[1,1].bar(months, monthly_savings, color='green', alpha=0.7)
axes[1,1].set_title('Forecast: Monthly Cost Savings', fontsize=12, fontweight='bold')
axes[1,1].set_xlabel('Month')
axes[1,1].set_ylabel('Monthly Savings (€)')
axes[1,1].set_xticks(months)
axes[1,1].set_xticklabels(month_names)
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/monthly_forecast_analysis.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. SCENARIO ANALYSIS VISUALIZATION
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Price increase scenarios
price_scenarios = [1.0, 1.1, 1.2, 1.3]
price_labels = ['Current', '+10%', '+20%', '+30%']

annual_consumption = future_df['predicted_consumption'].sum()
annual_generation = future_df['predicted_generation'].sum()
annual_net_consumption = annual_consumption - annual_generation

scenario_savings = []
for multiplier in price_scenarios:
    new_import_rate = import_rate * multiplier
    new_export_rate = export_rate * multiplier
    
    cost_without_solar = annual_consumption * new_import_rate
    revenue_from_export = annual_generation * new_export_rate
    actual_cost = annual_net_consumption * new_import_rate
    savings = cost_without_solar - actual_cost + revenue_from_export
    scenario_savings.append(savings)

axes[0,0].bar(price_labels, scenario_savings, color='blue', alpha=0.7)
axes[0,0].set_title('Impact of Electricity Price Changes', fontsize=12, fontweight='bold')
axes[0,0].set_ylabel('Annual Savings (€)')
axes[0,0].grid(True, alpha=0.3)

# System degradation scenarios
degradation_scenarios = [1.0, 0.95, 0.90, 0.85]
degradation_labels = ['No Degradation', '5% Degradation', '10% Degradation', '15% Degradation']

degradation_savings = []
for multiplier in degradation_scenarios:
    degraded_generation = annual_generation * multiplier
    degraded_net_consumption = annual_consumption - degraded_generation
    
    cost_without_solar = annual_consumption * import_rate
    revenue_from_export = degraded_generation * export_rate
    actual_cost = degraded_net_consumption * import_rate
    savings = cost_without_solar - actual_cost + revenue_from_export
    degradation_savings.append(savings)

axes[0,1].bar(degradation_labels, degradation_savings, color='orange', alpha=0.7)
axes[0,1].set_title('Impact of System Degradation', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Annual Savings (€)')
axes[0,1].tick_params(axis='x', rotation=45)
axes[0,1].grid(True, alpha=0.3)

# Historical vs Forecast comparison
historical_annual_consumption = daily_stats['daily_consumption'].sum() / 2
historical_annual_generation = daily_stats['daily_generation'].sum() / 2
historical_self_sufficiency = (historical_annual_generation / historical_annual_consumption) * 100
forecast_self_sufficiency_annual = (annual_generation / annual_consumption) * 100

comparison_data = {
    'Consumption (kWh)': [historical_annual_consumption, annual_consumption],
    'Generation (kWh)': [historical_annual_generation, annual_generation],
    'Self-Sufficiency (%)': [historical_self_sufficiency, forecast_self_sufficiency_annual]
}

x = np.arange(len(comparison_data))
width = 0.35

axes[1,0].bar(x - width/2, [historical_annual_consumption, historical_annual_generation, historical_self_sufficiency], 
              width, label='Historical Average', color='lightblue', alpha=0.7)
axes[1,0].bar(x + width/2, [annual_consumption, annual_generation, forecast_self_sufficiency_annual], 
              width, label='Forecast', color='darkblue', alpha=0.7)

axes[1,0].set_title('Historical vs Forecast Comparison', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Value')
axes[1,0].set_xticks(x)
axes[1,0].set_xticklabels(['Consumption\n(kWh)', 'Generation\n(kWh)', 'Self-Sufficiency\n(%)'])
axes[1,0].legend()
axes[1,0].grid(True, alpha=0.3)

# Optimization potential
optimization_scenarios = ['Current Forecast', 'With Battery Storage', 'With Load Shifting', 'Fully Optimized']
base_savings = 541.34
battery_savings = 541.34 + 23.70
load_shift_savings = 541.34 + 50  # Estimated additional savings from load shifting
full_optimization = 541.34 + 23.70 + 50 + 30  # Additional efficiency improvements

optimization_values = [base_savings, battery_savings, load_shift_savings, full_optimization]

axes[1,1].bar(optimization_scenarios, optimization_values, color='green', alpha=0.7)
axes[1,1].set_title('Optimization Potential', fontsize=12, fontweight='bold')
axes[1,1].set_ylabel('Annual Savings (€)')
axes[1,1].tick_params(axis='x', rotation=45)
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/scenario_analysis.png', dpi=300, bbox_inches='tight')
plt.close()

print("Forecast visualizations created successfully!")
print("\nGenerated files:")
print("- forecast_comparison.png")
print("- monthly_forecast_analysis.png")
print("- scenario_analysis.png")

