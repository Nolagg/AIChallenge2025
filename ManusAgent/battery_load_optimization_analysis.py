import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("Loading data for detailed optimization analysis...")
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

# Load forecast data
future_df = pd.read_csv('/home/ubuntu/future_predictions.csv', index_col=0)
future_df.index = pd.to_datetime(future_df.index)

print("="*70)
print("DETAILED BATTERY STORAGE AND LOAD SHIFTING OPTIMIZATION ANALYSIS")
print("="*70)

# 1. BATTERY STORAGE ANALYSIS
print("\n1. BATTERY STORAGE DETAILED ANALYSIS")
print("-" * 50)

# Define battery parameters
battery_capacities = [3, 4, 5, 6, 8, 10]  # kWh
battery_efficiency = 0.90  # 90% round-trip efficiency
battery_costs_per_kwh = [800, 750, 700, 650, 600, 550]  # €/kWh decreasing with size
installation_cost = 1500  # Fixed installation cost

# Electricity rates
import_rate = 0.25  # €0.25 per kWh
export_rate = 0.15  # €0.15 per kWh
rate_differential = import_rate - export_rate  # €0.10 per kWh arbitrage value

print("Battery Storage Economic Analysis:")
print("=" * 40)

# Analyze daily patterns for battery optimization
daily_patterns = df.groupby(df['datetime'].dt.date).agg({
    'consumption_kwh': 'sum',
    'generation_kwh': 'sum',
    'net_energy_kwh': 'sum'
}).reset_index()

daily_patterns['excess_generation'] = np.maximum(0, daily_patterns['generation_kwh'] - daily_patterns['consumption_kwh'])
daily_patterns['deficit_consumption'] = np.maximum(0, daily_patterns['consumption_kwh'] - daily_patterns['generation_kwh'])

# Calculate battery utilization for different capacities
battery_analysis = []

for i, capacity in enumerate(battery_capacities):
    cost_per_kwh = battery_costs_per_kwh[i]
    total_cost = capacity * cost_per_kwh + installation_cost
    
    # Calculate daily battery utilization
    daily_storage = np.minimum(daily_patterns['excess_generation'] * battery_efficiency, capacity)
    daily_discharge = np.minimum(daily_storage, daily_patterns['deficit_consumption'])
    
    # Annual energy arbitrage
    annual_arbitrage_kwh = daily_discharge.sum() * (365 / len(daily_patterns))
    annual_savings = annual_arbitrage_kwh * rate_differential
    
    # Payback calculation
    payback_years = total_cost / annual_savings if annual_savings > 0 else float('inf')
    
    battery_analysis.append({
        'capacity_kwh': capacity,
        'total_cost': total_cost,
        'annual_arbitrage_kwh': annual_arbitrage_kwh,
        'annual_savings': annual_savings,
        'payback_years': payback_years,
        'utilization_rate': (annual_arbitrage_kwh / (capacity * 365)) * 100
    })

battery_df = pd.DataFrame(battery_analysis)

print("Battery Capacity Analysis:")
for _, row in battery_df.iterrows():
    print(f"{row['capacity_kwh']} kWh: €{row['total_cost']:.0f} cost, €{row['annual_savings']:.0f}/year savings, {row['payback_years']:.1f} year payback, {row['utilization_rate']:.1f}% utilization")

# Find optimal battery size
optimal_battery = battery_df.loc[battery_df['payback_years'].idxmin()]
print(f"\nOptimal Battery Configuration:")
print(f"Capacity: {optimal_battery['capacity_kwh']} kWh")
print(f"Total Cost: €{optimal_battery['total_cost']:.0f}")
print(f"Annual Savings: €{optimal_battery['annual_savings']:.0f}")
print(f"Payback Period: {optimal_battery['payback_years']:.1f} years")
print(f"Utilization Rate: {optimal_battery['utilization_rate']:.1f}%")

# 2. LOAD SHIFTING ANALYSIS
print("\n\n2. LOAD SHIFTING DETAILED ANALYSIS")
print("-" * 50)

# Analyze hourly patterns for load shifting opportunities
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': ['mean', 'std', 'count'],
    'generation_kwh': ['mean', 'std'],
    'net_energy_kwh': 'mean'
}).round(4)

hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'count_consumption', 
                          'avg_generation', 'std_generation', 'avg_net_energy']

# Identify peak generation and consumption hours
peak_generation_hours = hourly_patterns['avg_generation'].nlargest(6).index.tolist()  # Top 6 hours
peak_consumption_hours = hourly_patterns['avg_consumption'].nlargest(6).index.tolist()  # Top 6 hours

print("Peak Generation Hours (optimal for load shifting TO):")
for hour in peak_generation_hours:
    gen = hourly_patterns.loc[hour, 'avg_generation']
    cons = hourly_patterns.loc[hour, 'avg_consumption']
    net = hourly_patterns.loc[hour, 'avg_net_energy']
    print(f"Hour {hour:2d}: Gen {gen:.4f} kWh, Cons {cons:.4f} kWh, Net {net:+.4f} kWh")

print(f"\nPeak Consumption Hours (optimal for load shifting FROM):")
for hour in peak_consumption_hours:
    gen = hourly_patterns.loc[hour, 'avg_generation']
    cons = hourly_patterns.loc[hour, 'avg_consumption']
    net = hourly_patterns.loc[hour, 'avg_net_energy']
    print(f"Hour {hour:2d}: Gen {gen:.4f} kWh, Cons {cons:.4f} kWh, Net {net:+.4f} kWh")

# Calculate load shifting potential
shiftable_appliances = {
    'washing_machine': {'power_kwh': 1.5, 'duration_hours': 2, 'frequency_per_week': 3, 'flexibility': 'high'},
    'dishwasher': {'power_kwh': 1.2, 'duration_hours': 2, 'frequency_per_week': 4, 'flexibility': 'high'},
    'water_heater': {'power_kwh': 3.0, 'duration_hours': 1, 'frequency_per_day': 1, 'flexibility': 'medium'},
    'ev_charging': {'power_kwh': 6.0, 'duration_hours': 4, 'frequency_per_week': 2, 'flexibility': 'high'},
    'tumble_dryer': {'power_kwh': 2.5, 'duration_hours': 1.5, 'frequency_per_week': 2, 'flexibility': 'medium'},
    'pool_pump': {'power_kwh': 1.0, 'duration_hours': 4, 'frequency_per_day': 1, 'flexibility': 'high'}
}

print(f"\n\nLoad Shifting Appliance Analysis:")
print("=" * 40)

total_shiftable_annual_kwh = 0
total_annual_savings = 0

for appliance, specs in shiftable_appliances.items():
    if 'frequency_per_week' in specs:
        annual_kwh = specs['power_kwh'] * specs['frequency_per_week'] * 52
    else:
        annual_kwh = specs['power_kwh'] * specs['frequency_per_day'] * 365
    
    # Assume 70% of usage currently occurs during peak hours (evening)
    # and can be shifted to peak generation hours (midday)
    shiftable_kwh = annual_kwh * 0.7
    annual_savings = shiftable_kwh * rate_differential
    
    total_shiftable_annual_kwh += shiftable_kwh
    total_annual_savings += annual_savings
    
    print(f"{appliance.replace('_', ' ').title()}:")
    print(f"  Annual consumption: {annual_kwh:.0f} kWh")
    print(f"  Shiftable portion: {shiftable_kwh:.0f} kWh")
    print(f"  Annual savings potential: €{annual_savings:.2f}")
    print(f"  Flexibility: {specs['flexibility']}")
    print()

print(f"Total Load Shifting Potential:")
print(f"Shiftable energy: {total_shiftable_annual_kwh:.0f} kWh/year")
print(f"Total annual savings: €{total_annual_savings:.2f}")

# 3. COMBINED OPTIMIZATION ANALYSIS
print("\n\n3. COMBINED BATTERY + LOAD SHIFTING OPTIMIZATION")
print("-" * 60)

# Calculate combined benefits
optimal_battery_capacity = optimal_battery['capacity_kwh']
battery_annual_savings = optimal_battery['annual_savings']
load_shift_annual_savings = total_annual_savings

# Synergy effects - battery can store more excess generation if loads are shifted
synergy_factor = 1.15  # 15% additional benefit from combined approach
combined_battery_savings = battery_annual_savings * synergy_factor
combined_total_savings = combined_battery_savings + load_shift_annual_savings

print(f"Individual Strategies:")
print(f"Battery storage only: €{battery_annual_savings:.2f}/year")
print(f"Load shifting only: €{load_shift_annual_savings:.2f}/year")
print(f"Simple sum: €{battery_annual_savings + load_shift_annual_savings:.2f}/year")
print()
print(f"Combined Optimization (with synergies):")
print(f"Enhanced battery savings: €{combined_battery_savings:.2f}/year")
print(f"Load shifting savings: €{load_shift_annual_savings:.2f}/year")
print(f"Total combined savings: €{combined_total_savings:.2f}/year")
print(f"Synergy benefit: €{combined_total_savings - (battery_annual_savings + load_shift_annual_savings):.2f}/year")

# 4. IMPLEMENTATION TIMELINE AND COSTS
print("\n\n4. IMPLEMENTATION ANALYSIS")
print("-" * 40)

implementation_phases = {
    'Phase 1 - Basic Load Shifting (0-3 months)': {
        'cost': 500,  # Smart plugs, timers, basic automation
        'annual_savings': total_annual_savings * 0.6,  # 60% of potential initially
        'description': 'Manual scheduling and basic smart home devices'
    },
    'Phase 2 - Advanced Load Management (3-6 months)': {
        'cost': 1500,  # Smart home hub, advanced automation, energy monitoring
        'annual_savings': total_annual_savings * 0.9,  # 90% of potential
        'description': 'Automated load management and real-time optimization'
    },
    'Phase 3 - Battery Storage Integration (6-12 months)': {
        'cost': optimal_battery['total_cost'],
        'annual_savings': combined_battery_savings,
        'description': f'{optimal_battery_capacity} kWh battery system with smart inverter'
    },
    'Phase 4 - Full System Optimization (12-18 months)': {
        'cost': 2000,  # Advanced energy management system, AI optimization
        'annual_savings': combined_total_savings,
        'description': 'AI-driven optimization and grid services integration'
    }
}

print("Implementation Roadmap:")
cumulative_cost = 0
cumulative_savings = 0

for phase, details in implementation_phases.items():
    cumulative_cost += details['cost']
    if 'Phase 1' in phase or 'Phase 2' in phase:
        cumulative_savings = details['annual_savings']
    else:
        cumulative_savings += details['annual_savings']
    
    payback = cumulative_cost / cumulative_savings if cumulative_savings > 0 else float('inf')
    
    print(f"\n{phase}:")
    print(f"  Investment: €{details['cost']:,}")
    print(f"  Annual savings: €{details['annual_savings']:.2f}")
    print(f"  Cumulative cost: €{cumulative_cost:,}")
    print(f"  Cumulative savings: €{cumulative_savings:.2f}/year")
    print(f"  Cumulative payback: {payback:.1f} years")
    print(f"  Description: {details['description']}")

# 5. TECHNOLOGY RECOMMENDATIONS
print("\n\n5. SPECIFIC TECHNOLOGY RECOMMENDATIONS")
print("-" * 50)

print("Battery Storage Technology:")
print("- Lithium Iron Phosphate (LiFePO4) chemistry recommended")
print("- 6,000+ cycle life expectancy (15+ years)")
print("- Integrated inverter/charger system")
print("- Smart energy management capabilities")
print("- Warranty: 10+ years or 80% capacity retention")
print()

print("Load Management Technology:")
print("- Smart home hub (e.g., Home Assistant, SmartThings)")
print("- Smart plugs with energy monitoring")
print("- Programmable thermostats")
print("- Smart water heater controllers")
print("- EV charging station with scheduling")
print("- Real-time energy monitoring system")
print()

print("Integration Requirements:")
print("- Compatible with existing solar inverter")
print("- Grid-tie capability for export/import")
print("- Mobile app for monitoring and control")
print("- API integration for advanced automation")
print("- Safety certifications (CE, IEC standards)")

# Save detailed analysis
analysis_summary = {
    'optimal_battery_capacity': optimal_battery_capacity,
    'battery_annual_savings': battery_annual_savings,
    'load_shift_annual_savings': load_shift_annual_savings,
    'combined_annual_savings': combined_total_savings,
    'total_implementation_cost': cumulative_cost,
    'overall_payback_years': cumulative_cost / combined_total_savings
}

# Save to file
with open('/home/ubuntu/optimization_summary.txt', 'w') as f:
    f.write("BATTERY STORAGE AND LOAD SHIFTING OPTIMIZATION SUMMARY\n")
    f.write("=" * 60 + "\n\n")
    for key, value in analysis_summary.items():
        f.write(f"{key}: {value}\n")

print(f"\n\nDetailed analysis complete!")
print("Summary saved to: optimization_summary.txt")

