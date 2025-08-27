import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')

print("Loading data for predictive analysis...")
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# Load aggregated data
daily_stats = pd.read_csv('/home/ubuntu/daily_energy_stats.csv', index_col=0)
daily_stats.index = pd.to_datetime(daily_stats.index)
monthly_stats = pd.read_csv('/home/ubuntu/monthly_stats.csv', index_col=[0,1])

print("="*60)
print("PREDICTIVE MODELING AND FORECASTING ANALYSIS")
print("="*60)

# 1. TREND ANALYSIS
print("\n1. LONG-TERM TREND ANALYSIS")
print("-" * 40)

# Prepare data for trend analysis
daily_stats_reset = daily_stats.reset_index()
daily_stats_reset['days_from_start'] = (daily_stats_reset['date'] - daily_stats_reset['date'].min()).dt.days

# Linear trend analysis for consumption
consumption_trend = LinearRegression()
X_days = daily_stats_reset['days_from_start'].values.reshape(-1, 1)
y_consumption = daily_stats_reset['daily_consumption'].values

consumption_trend.fit(X_days, y_consumption)
consumption_slope = consumption_trend.coef_[0]
consumption_intercept = consumption_trend.intercept_

print(f"Consumption trend: {consumption_slope:.6f} kWh per day")
print(f"Annual consumption change: {consumption_slope * 365:.2f} kWh per year")

if consumption_slope > 0:
    print("Consumption is increasing over time")
else:
    print("Consumption is decreasing over time")

# Linear trend analysis for generation
generation_trend = LinearRegression()
y_generation = daily_stats_reset['daily_generation'].values

generation_trend.fit(X_days, y_generation)
generation_slope = generation_trend.coef_[0]
generation_intercept = generation_trend.intercept_

print(f"\nGeneration trend: {generation_slope:.6f} kWh per day")
print(f"Annual generation change: {generation_slope * 365:.2f} kWh per year")

if generation_slope > 0:
    print("Generation is increasing over time (system improving)")
else:
    print("Generation is decreasing over time (possible degradation)")

# 2. SEASONAL FORECASTING MODEL
print("\n2. SEASONAL FORECASTING MODEL")
print("-" * 40)

# Create seasonal model based on historical patterns
def create_seasonal_model(data, column):
    """Create seasonal model based on day of year"""
    data_copy = data.copy()
    data_copy['day_of_year'] = data_copy.index.dayofyear
    data_copy['year'] = data_copy.index.year
    
    # Calculate average by day of year
    seasonal_pattern = data_copy.groupby('day_of_year')[column].mean()
    
    # Calculate year-over-year trend
    yearly_avg = data_copy.groupby('year')[column].mean()
    if len(yearly_avg) > 1:
        yearly_trend = (yearly_avg.iloc[-1] - yearly_avg.iloc[0]) / (len(yearly_avg) - 1)
    else:
        yearly_trend = 0
    
    return seasonal_pattern, yearly_trend

# Create seasonal models
consumption_seasonal, consumption_yearly_trend = create_seasonal_model(daily_stats, 'daily_consumption')
generation_seasonal, generation_yearly_trend = create_seasonal_model(daily_stats, 'daily_generation')

print(f"Consumption yearly trend: {consumption_yearly_trend:.3f} kWh per year")
print(f"Generation yearly trend: {generation_yearly_trend:.3f} kWh per year")

# 3. FUTURE PROJECTIONS
print("\n3. FUTURE PROJECTIONS (Next 12 Months)")
print("-" * 40)

# Generate future dates
last_date = daily_stats.index.max()
future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=365, freq='D')

# Create future predictions
future_predictions = []

for date in future_dates:
    day_of_year = date.dayofyear
    years_from_start = (date - daily_stats.index.min()).days / 365.25
    
    # Seasonal baseline
    consumption_seasonal_base = consumption_seasonal.get(day_of_year, consumption_seasonal.mean())
    generation_seasonal_base = generation_seasonal.get(day_of_year, generation_seasonal.mean())
    
    # Apply trends
    predicted_consumption = consumption_seasonal_base + (consumption_yearly_trend * years_from_start)
    predicted_generation = generation_seasonal_base + (generation_yearly_trend * years_from_start)
    
    # Ensure non-negative values
    predicted_consumption = max(0, predicted_consumption)
    predicted_generation = max(0, predicted_generation)
    
    future_predictions.append({
        'date': date,
        'predicted_consumption': predicted_consumption,
        'predicted_generation': predicted_generation,
        'predicted_net_energy': predicted_consumption - predicted_generation
    })

future_df = pd.DataFrame(future_predictions)
future_df.set_index('date', inplace=True)

# Calculate monthly projections
future_monthly = future_df.resample('M').sum()

print("Monthly projections for next 12 months:")
print(future_monthly.round(2))

# 4. ANNUAL PROJECTIONS
print("\n4. ANNUAL PROJECTIONS")
print("-" * 40)

# Calculate annual totals
annual_consumption_projection = future_df['predicted_consumption'].sum()
annual_generation_projection = future_df['predicted_generation'].sum()
annual_net_consumption = annual_consumption_projection - annual_generation_projection

print(f"Projected annual consumption: {annual_consumption_projection:.2f} kWh")
print(f"Projected annual generation: {annual_generation_projection:.2f} kWh")
print(f"Projected net consumption: {annual_net_consumption:.2f} kWh")
print(f"Projected self-sufficiency ratio: {(annual_generation_projection/annual_consumption_projection)*100:.1f}%")

# Compare with historical averages
historical_annual_consumption = daily_stats['daily_consumption'].sum() / 2  # 2-year average
historical_annual_generation = daily_stats['daily_generation'].sum() / 2

print(f"\nComparison with historical averages:")
print(f"Consumption change: {((annual_consumption_projection/historical_annual_consumption)-1)*100:+.1f}%")
print(f"Generation change: {((annual_generation_projection/historical_annual_generation)-1)*100:+.1f}%")

# 5. COST PROJECTIONS
print("\n5. COST PROJECTIONS")
print("-" * 40)

# Use current rates
import_rate = 0.25  # €0.25 per kWh
export_rate = 0.15  # €0.15 per kWh

# Calculate projected costs
projected_cost_without_solar = annual_consumption_projection * import_rate
projected_revenue_from_export = annual_generation_projection * export_rate
projected_actual_cost = annual_net_consumption * import_rate
projected_annual_savings = projected_cost_without_solar - projected_actual_cost + projected_revenue_from_export

print(f"Projected annual costs:")
print(f"Cost without solar: €{projected_cost_without_solar:.2f}")
print(f"Revenue from exports: €{projected_revenue_from_export:.2f}")
print(f"Actual net cost: €{projected_actual_cost:.2f}")
print(f"Projected annual savings: €{projected_annual_savings:.2f}")

# Compare with historical savings
historical_annual_savings = 438.74 / 2  # 2-year average
print(f"Savings change vs historical: {((projected_annual_savings/historical_annual_savings)-1)*100:+.1f}%")

# 6. SCENARIO ANALYSIS
print("\n6. SCENARIO ANALYSIS")
print("-" * 40)

# Scenario 1: Electricity price increase
price_increase_scenarios = [1.1, 1.2, 1.3]  # 10%, 20%, 30% increase

print("Impact of electricity price increases on annual savings:")
for multiplier in price_increase_scenarios:
    new_import_rate = import_rate * multiplier
    new_export_rate = export_rate * multiplier
    
    scenario_cost_without_solar = annual_consumption_projection * new_import_rate
    scenario_revenue_from_export = annual_generation_projection * new_export_rate
    scenario_actual_cost = annual_net_consumption * new_import_rate
    scenario_savings = scenario_cost_without_solar - scenario_actual_cost + scenario_revenue_from_export
    
    print(f"{(multiplier-1)*100:+.0f}% price increase: €{scenario_savings:.2f} annual savings ({((scenario_savings/projected_annual_savings)-1)*100:+.1f}% change)")

# Scenario 2: System degradation
degradation_scenarios = [0.95, 0.90, 0.85]  # 5%, 10%, 15% degradation

print(f"\nImpact of solar system degradation on annual savings:")
for multiplier in degradation_scenarios:
    degraded_generation = annual_generation_projection * multiplier
    degraded_net_consumption = annual_consumption_projection - degraded_generation
    
    degraded_cost_without_solar = annual_consumption_projection * import_rate
    degraded_revenue_from_export = degraded_generation * export_rate
    degraded_actual_cost = degraded_net_consumption * import_rate
    degraded_savings = degraded_cost_without_solar - degraded_actual_cost + degraded_revenue_from_export
    
    print(f"{(1-multiplier)*100:.0f}% degradation: €{degraded_savings:.2f} annual savings ({((degraded_savings/projected_annual_savings)-1)*100:+.1f}% change)")

# 7. OPTIMIZATION POTENTIAL
print("\n7. OPTIMIZATION POTENTIAL PROJECTIONS")
print("-" * 40)

# Battery storage scenario
battery_efficiency = 0.90  # 90% round-trip efficiency
max_daily_storage = 4.0  # 4 kWh battery capacity

# Estimate potential for load shifting
daily_excess_generation = future_df.groupby(future_df.index.date)['predicted_generation'].sum() - \
                         future_df.groupby(future_df.index.date)['predicted_consumption'].sum()

# Days with excess generation that could be stored
storage_potential_days = daily_excess_generation[daily_excess_generation > 0]
annual_storage_potential = min(storage_potential_days.sum() * battery_efficiency, 
                              len(storage_potential_days) * max_daily_storage)

additional_self_consumption = min(annual_storage_potential, annual_net_consumption)
battery_savings = additional_self_consumption * (import_rate - export_rate)

print(f"Battery storage optimization potential:")
print(f"Additional self-consumption: {additional_self_consumption:.2f} kWh/year")
print(f"Additional annual savings: €{battery_savings:.2f}")
print(f"Total optimized savings: €{projected_annual_savings + battery_savings:.2f}")

# Save predictions
future_df.to_csv('/home/ubuntu/future_predictions.csv')
future_monthly.to_csv('/home/ubuntu/future_monthly_predictions.csv')

print(f"\nPredictions saved to:")
print("- future_predictions.csv (daily predictions)")
print("- future_monthly_predictions.csv (monthly aggregates)")

print("\nPredictive analysis complete!")

