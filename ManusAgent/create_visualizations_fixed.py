import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import matplotlib.dates as mdates
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

print("Loading data for visualization...")
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# Load aggregated data
daily_stats = pd.read_csv('/home/ubuntu/daily_energy_stats.csv', index_col=0)
daily_stats.index = pd.to_datetime(daily_stats.index)
hourly_patterns = pd.read_csv('/home/ubuntu/hourly_patterns.csv', index_col=0)
weekly_patterns = pd.read_csv('/home/ubuntu/weekly_patterns.csv', index_col=0)
monthly_stats = pd.read_csv('/home/ubuntu/monthly_stats.csv', index_col=[0,1])

# Load seasonal stats with proper handling
seasonal_raw = pd.read_csv('/home/ubuntu/seasonal_stats.csv', header=[0,1], index_col=0)
seasonal_raw.columns = seasonal_raw.columns.droplevel(0)  # Remove first level
seasonal_stats = seasonal_raw

print("Creating visualizations...")

# 1. TIME SERIES OVERVIEW
fig, axes = plt.subplots(3, 1, figsize=(15, 12))

# Daily consumption and generation
axes[0].plot(daily_stats.index, daily_stats['daily_consumption'], label='Daily Consumption', color='red', alpha=0.7)
axes[0].plot(daily_stats.index, daily_stats['daily_generation'], label='Daily Generation', color='green', alpha=0.7)
axes[0].set_title('Daily Energy Consumption and Generation Over 2 Years', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Energy (kWh)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Net energy balance
axes[1].plot(daily_stats.index, daily_stats['daily_net_energy'], label='Net Energy (Consumption - Generation)', color='blue', alpha=0.7)
axes[1].axhline(y=0, color='black', linestyle='--', alpha=0.5)
axes[1].fill_between(daily_stats.index, daily_stats['daily_net_energy'], 0, 
                     where=(daily_stats['daily_net_energy'] >= 0), color='red', alpha=0.3, label='Net Consumption')
axes[1].fill_between(daily_stats.index, daily_stats['daily_net_energy'], 0, 
                     where=(daily_stats['daily_net_energy'] < 0), color='green', alpha=0.3, label='Net Generation')
axes[1].set_title('Daily Net Energy Balance', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Net Energy (kWh)')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

# 30-day rolling average
rolling_consumption = daily_stats['daily_consumption'].rolling(window=30).mean()
rolling_generation = daily_stats['daily_generation'].rolling(window=30).mean()

axes[2].plot(daily_stats.index, rolling_consumption, label='30-day Avg Consumption', color='darkred', linewidth=2)
axes[2].plot(daily_stats.index, rolling_generation, label='30-day Avg Generation', color='darkgreen', linewidth=2)
axes[2].set_title('30-Day Rolling Average Energy Trends', fontsize=14, fontweight='bold')
axes[2].set_ylabel('Energy (kWh)')
axes[2].set_xlabel('Date')
axes[2].legend()
axes[2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/time_series_overview.png', dpi=300, bbox_inches='tight')
plt.close()

# 2. HOURLY PATTERNS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Create hourly heatmap data
df['date'] = df['datetime'].dt.date
hourly_consumption = df.pivot_table(values='consumption_kwh', index='date', columns='hour', aggfunc='mean')
hourly_generation = df.pivot_table(values='generation_kwh', index='date', columns='hour', aggfunc='mean')

# Sample data for better visualization (every 10th day)
sample_consumption = hourly_consumption.iloc[::10, :]
sample_generation = hourly_generation.iloc[::10, :]

# Consumption heatmap
sns.heatmap(sample_consumption, cmap='Reds', ax=axes[0,0], cbar_kws={'label': 'kWh'})
axes[0,0].set_title('Hourly Consumption Patterns (Sample Days)', fontsize=12, fontweight='bold')
axes[0,0].set_xlabel('Hour of Day')
axes[0,0].set_ylabel('Date (Sample)')

# Generation heatmap
sns.heatmap(sample_generation, cmap='Greens', ax=axes[0,1], cbar_kws={'label': 'kWh'})
axes[0,1].set_title('Hourly Generation Patterns (Sample Days)', fontsize=12, fontweight='bold')
axes[0,1].set_xlabel('Hour of Day')
axes[0,1].set_ylabel('Date (Sample)')

# Average hourly patterns
hours = range(24)
axes[1,0].bar(hours, hourly_patterns['avg_consumption'], color='red', alpha=0.7)
axes[1,0].set_title('Average Consumption by Hour', fontsize=12, fontweight='bold')
axes[1,0].set_xlabel('Hour of Day')
axes[1,0].set_ylabel('Average Consumption (kWh)')
axes[1,0].grid(True, alpha=0.3)

axes[1,1].bar(hours, hourly_patterns['avg_generation'], color='green', alpha=0.7)
axes[1,1].set_title('Average Generation by Hour', fontsize=12, fontweight='bold')
axes[1,1].set_xlabel('Hour of Day')
axes[1,1].set_ylabel('Average Generation (kWh)')
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/hourly_patterns.png', dpi=300, bbox_inches='tight')
plt.close()

# 3. SEASONAL AND WEEKLY PATTERNS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Weekly patterns
day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
axes[0,0].bar(day_names, weekly_patterns['consumption_kwh'], color='red', alpha=0.7)
axes[0,0].set_title('Average Consumption by Day of Week', fontsize=12, fontweight='bold')
axes[0,0].set_ylabel('Average Consumption (kWh)')
axes[0,0].grid(True, alpha=0.3)

axes[0,1].bar(day_names, weekly_patterns['generation_kwh'], color='green', alpha=0.7)
axes[0,1].set_title('Average Generation by Day of Week', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Average Generation (kWh)')
axes[0,1].grid(True, alpha=0.3)

# Seasonal patterns - fix the indexing
seasons = ['Autumn', 'Spring', 'Summer', 'Winter']
seasonal_consumption = [seasonal_stats.loc[season, 'mean'] for season in seasons]
seasonal_generation = [seasonal_stats.loc[season, 'mean.1'] for season in seasons]

axes[1,0].bar(seasons, seasonal_consumption, color='red', alpha=0.7)
axes[1,0].set_title('Average Consumption by Season', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Average Consumption (kWh)')
axes[1,0].grid(True, alpha=0.3)

axes[1,1].bar(seasons, seasonal_generation, color='green', alpha=0.7)
axes[1,1].set_title('Average Generation by Season', fontsize=12, fontweight='bold')
axes[1,1].set_ylabel('Average Generation (kWh)')
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/seasonal_weekly_patterns.png', dpi=300, bbox_inches='tight')
plt.close()

# 4. MONTHLY TRENDS
fig, axes = plt.subplots(2, 1, figsize=(15, 10))

# Extract monthly data for plotting
monthly_data = monthly_stats.reset_index()
monthly_data['date'] = pd.to_datetime(monthly_data[['year', 'month']].assign(day=1))

axes[0].plot(monthly_data['date'], monthly_data['consumption_kwh'], marker='o', label='Monthly Consumption', color='red', linewidth=2)
axes[0].plot(monthly_data['date'], monthly_data['generation_kwh'], marker='s', label='Monthly Generation', color='green', linewidth=2)
axes[0].set_title('Monthly Energy Consumption and Generation Trends', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Energy (kWh)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Self-sufficiency ratio
self_sufficiency = (monthly_data['generation_kwh'] / monthly_data['consumption_kwh'] * 100)
axes[1].plot(monthly_data['date'], self_sufficiency, marker='o', color='blue', linewidth=2)
axes[1].axhline(y=100, color='red', linestyle='--', alpha=0.7, label='100% Self-Sufficient')
axes[1].set_title('Monthly Self-Sufficiency Ratio', fontsize=14, fontweight='bold')
axes[1].set_ylabel('Self-Sufficiency (%)')
axes[1].set_xlabel('Date')
axes[1].legend()
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/monthly_trends.png', dpi=300, bbox_inches='tight')
plt.close()

# 5. ENERGY BALANCE AND COST ANALYSIS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Energy balance pie chart
total_consumption = df['consumption_kwh'].sum()
total_generation = df['generation_kwh'].sum()
net_consumption = total_consumption - total_generation

energy_balance = [total_generation, net_consumption]
labels = [f'Self-Generated\n{total_generation:.0f} kWh\n({total_generation/total_consumption*100:.1f}%)', 
          f'Grid Import\n{net_consumption:.0f} kWh\n({net_consumption/total_consumption*100:.1f}%)']
colors = ['green', 'red']

axes[0,0].pie(energy_balance, labels=labels, colors=colors, autopct='', startangle=90)
axes[0,0].set_title('2-Year Energy Balance', fontsize=12, fontweight='bold')

# Monthly self-sufficiency trend
axes[0,1].plot(monthly_data['date'], self_sufficiency, marker='o', color='blue', linewidth=2)
axes[0,1].fill_between(monthly_data['date'], self_sufficiency, alpha=0.3, color='blue')
axes[0,1].axhline(y=self_sufficiency.mean(), color='red', linestyle='--', alpha=0.7, 
                  label=f'Average: {self_sufficiency.mean():.1f}%')
axes[0,1].set_title('Self-Sufficiency Trend Over Time', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Self-Sufficiency (%)')
axes[0,1].legend()
axes[0,1].grid(True, alpha=0.3)

# Cost savings analysis
import_rate = 0.25  # €0.25 per kWh
export_rate = 0.15  # €0.15 per kWh

monthly_data['cost_without_solar'] = monthly_data['consumption_kwh'] * import_rate
monthly_data['revenue_from_export'] = monthly_data['generation_kwh'] * export_rate
monthly_data['actual_cost'] = (monthly_data['consumption_kwh'] - monthly_data['generation_kwh']) * import_rate
monthly_data['monthly_savings'] = monthly_data['cost_without_solar'] - monthly_data['actual_cost'] + monthly_data['revenue_from_export']

axes[1,0].bar(monthly_data['date'], monthly_data['monthly_savings'], color='green', alpha=0.7)
axes[1,0].set_title('Monthly Cost Savings from Solar', fontsize=12, fontweight='bold')
axes[1,0].set_ylabel('Savings (€)')
axes[1,0].grid(True, alpha=0.3)

# Cumulative savings
cumulative_savings = monthly_data['monthly_savings'].cumsum()
axes[1,1].plot(monthly_data['date'], cumulative_savings, marker='o', color='green', linewidth=2)
axes[1,1].fill_between(monthly_data['date'], cumulative_savings, alpha=0.3, color='green')
axes[1,1].set_title('Cumulative Cost Savings', fontsize=12, fontweight='bold')
axes[1,1].set_ylabel('Cumulative Savings (€)')
axes[1,1].set_xlabel('Date')
axes[1,1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('/home/ubuntu/energy_balance_costs.png', dpi=300, bbox_inches='tight')
plt.close()

# 6. GENERATION EFFICIENCY ANALYSIS
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Daily generation vs consumption scatter
axes[0,0].scatter(daily_stats['daily_consumption'], daily_stats['daily_generation'], alpha=0.6, color='blue')
axes[0,0].set_xlabel('Daily Consumption (kWh)')
axes[0,0].set_ylabel('Daily Generation (kWh)')
axes[0,0].set_title('Daily Generation vs Consumption', fontsize=12, fontweight='bold')
axes[0,0].grid(True, alpha=0.3)

# Add correlation coefficient
correlation = daily_stats['daily_consumption'].corr(daily_stats['daily_generation'])
axes[0,0].text(0.05, 0.95, f'Correlation: {correlation:.3f}', transform=axes[0,0].transAxes, 
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

# Generation efficiency by month
monthly_generation_avg = monthly_data.groupby(monthly_data['date'].dt.month)['generation_kwh'].mean()
month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
axes[0,1].bar(range(1, 13), monthly_generation_avg, color='green', alpha=0.7)
axes[0,1].set_xticks(range(1, 13))
axes[0,1].set_xticklabels(month_names)
axes[0,1].set_title('Average Generation by Month', fontsize=12, fontweight='bold')
axes[0,1].set_ylabel('Average Generation (kWh)')
axes[0,1].grid(True, alpha=0.3)

# Peak generation hours
generation_by_hour = df.groupby('hour')['generation_kwh'].sum()
axes[1,0].bar(range(24), generation_by_hour, color='orange', alpha=0.7)
axes[1,0].set_title('Total Generation by Hour (2 Years)', fontsize=12, fontweight='bold')
axes[1,0].set_xlabel('Hour of Day')
axes[1,0].set_ylabel('Total Generation (kWh)')
axes[1,0].grid(True, alpha=0.3)

# Days with significant generation
generation_categories = ['No Generation', '0-0.5 kWh', '0.5-1 kWh', '1-2 kWh', '2+ kWh']
gen_counts = [
    (daily_stats['daily_generation'] == 0).sum(),
    ((daily_stats['daily_generation'] > 0) & (daily_stats['daily_generation'] <= 0.5)).sum(),
    ((daily_stats['daily_generation'] > 0.5) & (daily_stats['daily_generation'] <= 1)).sum(),
    ((daily_stats['daily_generation'] > 1) & (daily_stats['daily_generation'] <= 2)).sum(),
    (daily_stats['daily_generation'] > 2).sum()
]

axes[1,1].pie(gen_counts, labels=generation_categories, autopct='%1.1f%%', startangle=90)
axes[1,1].set_title('Distribution of Daily Generation Levels', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/ubuntu/generation_efficiency.png', dpi=300, bbox_inches='tight')
plt.close()

print("All visualizations created successfully!")
print("\nGenerated files:")
print("- time_series_overview.png")
print("- hourly_patterns.png") 
print("- seasonal_weekly_patterns.png")
print("- monthly_trends.png")
print("- energy_balance_costs.png")
print("- generation_efficiency.png")

