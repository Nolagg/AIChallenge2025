import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("Updating analysis with actual time-of-use electricity rates...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

print("="*80)
print("UPDATED ANALYSIS WITH ACTUAL TIME-OF-USE RATES")
print("="*80)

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

# Create rate lookup
rate_by_hour = {hour: get_electricity_rate(hour) for hour in range(24)}

print("\n1. ACTUAL ELECTRICITY RATE STRUCTURE")
print("-" * 45)
print("Time Period | Hours | Rate (€/kWh) | Rate (cents/kWh)")
print("-" * 60)
print("EV Rate     | 2-5 AM   | €0.0854 | 8.54 cents")
print("Night Rate  | 11PM-2AM, 5-8AM | €0.2527 | 25.27 cents") 
print("Day Rate    | 8AM-5PM, 7-11PM | €0.3351 | 33.51 cents")
print("Peak Rate   | 5-7 PM   | €0.4673 | 46.73 cents")

print(f"\nRate Differentials:")
peak_rate = 0.4673
ev_rate = 0.0854
day_rate = 0.3351
night_rate = 0.2527

print(f"Peak vs EV: €{peak_rate - ev_rate:.4f}/kWh ({peak_rate/ev_rate:.1f}x multiplier)")
print(f"Peak vs Day: €{peak_rate - day_rate:.4f}/kWh ({peak_rate/day_rate:.1f}x multiplier)")
print(f"Day vs EV: €{day_rate - ev_rate:.4f}/kWh ({day_rate/ev_rate:.1f}x multiplier)")

# 2. RECALCULATE HOURLY PATTERNS WITH ACTUAL RATES
print(f"\n2. CONSUMPTION PATTERNS WITH ACTUAL RATE IMPACT")
print("-" * 55)

hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': 'mean',
    'generation_kwh': 'mean',
    'net_energy_kwh': 'mean'
}).round(4)

# Calculate current costs with actual rates
current_hourly_costs = []
for hour in range(24):
    consumption = hourly_patterns.loc[hour, 'consumption_kwh']
    generation = hourly_patterns.loc[hour, 'generation_kwh']
    net_consumption = max(0, consumption - generation)  # Only pay for net consumption
    rate = rate_by_hour[hour]
    cost = net_consumption * rate
    current_hourly_costs.append(cost)

current_daily_cost = sum(current_hourly_costs)
current_annual_cost = current_daily_cost * 365

print(f"Current daily electricity cost: €{current_daily_cost:.4f}")
print(f"Current annual electricity cost: €{current_annual_cost:.2f}")

print(f"\nHourly Cost Breakdown:")
print("Hour | Consumption | Generation | Net Cons | Rate | Cost")
print("-" * 60)
for hour in range(24):
    consumption = hourly_patterns.loc[hour, 'consumption_kwh']
    generation = hourly_patterns.loc[hour, 'generation_kwh']
    net_consumption = max(0, consumption - generation)
    rate = rate_by_hour[hour]
    cost = net_consumption * rate
    print(f"{hour:2d}   | {consumption:8.4f}    | {generation:7.4f}    | {net_consumption:6.4f}   | {rate:.4f} | €{cost:.4f}")

# 3. OPTIMAL LOAD SHIFTING OPPORTUNITIES
print(f"\n3. OPTIMAL LOAD SHIFTING OPPORTUNITIES WITH ACTUAL RATES")
print("-" * 65)

# Define optimal time windows based on actual rates
optimal_windows = {
    'EV_rate': {'hours': [2, 3, 4], 'rate': 0.0854, 'description': 'EV Rate (2-5 AM)'},
    'night_rate': {'hours': [0, 1, 5, 6, 7, 23], 'rate': 0.2527, 'description': 'Night Rate'},
    'day_rate': {'hours': [8, 9, 10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22], 'rate': 0.3351, 'description': 'Day Rate'},
    'peak_rate': {'hours': [17, 18], 'rate': 0.4673, 'description': 'Peak Rate (5-7 PM)'}
}

print("Optimal Load Shifting Strategy:")
print("FROM Peak Rate (5-7 PM) at €0.4673/kWh")
print("TO EV Rate (2-5 AM) at €0.0854/kWh")
print(f"Savings potential: €{peak_rate - ev_rate:.4f}/kWh ({((peak_rate - ev_rate)/peak_rate)*100:.1f}% cost reduction)")

print("\nSecondary optimization:")
print("FROM Day Rate (8AM-5PM, 7-11PM) at €0.3351/kWh") 
print("TO EV Rate (2-5 AM) at €0.0854/kWh")
print(f"Savings potential: €{day_rate - ev_rate:.4f}/kWh ({((day_rate - ev_rate)/day_rate)*100:.1f}% cost reduction)")

# 4. APPLIANCE-SPECIFIC SAVINGS WITH ACTUAL RATES
print(f"\n4. APPLIANCE-SPECIFIC SAVINGS WITH ACTUAL RATES")
print("-" * 55)

# Updated appliance analysis with actual rates
appliances = {
    'immersion_heater': {
        'name': 'Immersion Heater (Water Heating)',
        'daily_energy_kwh': 6.0,
        'current_schedule_hour': 18,  # 6 PM (peak rate)
        'optimal_schedule_hour': 3,   # 3 AM (EV rate)
        'shiftable_percentage': 0.8   # 80% can be shifted
    },
    'washing_machine': {
        'name': 'Washing Machine',
        'daily_energy_kwh': 1.0,
        'current_schedule_hour': 19,  # 7 PM (day rate)
        'optimal_schedule_hour': 3,   # 3 AM (EV rate)
        'shiftable_percentage': 0.9   # 90% can be shifted
    },
    'dishwasher': {
        'name': 'Dishwasher',
        'daily_energy_kwh': 1.2,
        'current_schedule_hour': 20,  # 8 PM (day rate)
        'optimal_schedule_hour': 4,   # 4 AM (EV rate)
        'shiftable_percentage': 0.9   # 90% can be shifted
    },
    'tumble_dryer': {
        'name': 'Tumble Dryer',
        'daily_energy_kwh': 1.3,
        'current_schedule_hour': 21,  # 9 PM (day rate)
        'optimal_schedule_hour': 2,   # 2 AM (EV rate)
        'shiftable_percentage': 0.8   # 80% can be shifted
    },
    'ev_charging': {
        'name': 'Electric Vehicle Charging',
        'daily_energy_kwh': 8.0,  # If EV present, 3-4 times per week
        'current_schedule_hour': 18,  # 6 PM (peak rate)
        'optimal_schedule_hour': 3,   # 3 AM (EV rate) - perfect match!
        'shiftable_percentage': 1.0   # 100% can be shifted
    },
    'storage_heaters': {
        'name': 'Storage Heaters (Alternative to Pool Pump)',
        'daily_energy_kwh': 6.0,  # Similar to pool pump profile
        'current_schedule_hour': 19,  # 7 PM (day rate)
        'optimal_schedule_hour': 3,   # 3 AM (EV rate)
        'shiftable_percentage': 1.0   # 100% can be shifted
    },
    'heat_pump_water_heater': {
        'name': 'Heat Pump Water Heater (Alternative)',
        'daily_energy_kwh': 4.0,  # More efficient than immersion
        'current_schedule_hour': 18,  # 6 PM (peak rate)
        'optimal_schedule_hour': 3,   # 3 AM (EV rate)
        'shiftable_percentage': 0.9   # 90% can be shifted
    }
}

total_annual_savings = 0
print("APPLIANCE SAVINGS ANALYSIS:")
print("=" * 50)

for appliance_id, specs in appliances.items():
    daily_energy = specs['daily_energy_kwh']
    current_rate = rate_by_hour[specs['current_schedule_hour']]
    optimal_rate = rate_by_hour[specs['optimal_schedule_hour']]
    shiftable_portion = specs['shiftable_percentage']
    
    # Calculate current cost
    current_daily_cost = daily_energy * current_rate
    
    # Calculate optimized cost
    shifted_energy = daily_energy * shiftable_portion
    remaining_energy = daily_energy - shifted_energy
    optimized_daily_cost = shifted_energy * optimal_rate + remaining_energy * current_rate
    
    # Calculate savings
    daily_savings = current_daily_cost - optimized_daily_cost
    annual_savings = daily_savings * 365
    
    # Adjust for frequency (some appliances not used daily)
    if 'ev_charging' in appliance_id:
        annual_savings *= 0.5  # 3-4 times per week
    elif 'storage_heaters' in appliance_id:
        annual_savings *= 0.6  # Winter heating season
    
    total_annual_savings += annual_savings
    
    print(f"\n{specs['name']}:")
    print(f"  Daily energy: {daily_energy:.1f} kWh")
    print(f"  Current schedule: {specs['current_schedule_hour']}:00 (€{current_rate:.4f}/kWh)")
    print(f"  Optimal schedule: {specs['optimal_schedule_hour']}:00 (€{optimal_rate:.4f}/kWh)")
    print(f"  Rate differential: €{current_rate - optimal_rate:.4f}/kWh")
    print(f"  Shiftable portion: {shiftable_portion*100:.0f}%")
    print(f"  Daily savings: €{daily_savings:.4f}")
    print(f"  Annual savings: €{annual_savings:.2f}")

print(f"\nTOTAL ANNUAL SAVINGS POTENTIAL: €{total_annual_savings:.2f}")

# 5. ALTERNATIVE APPLIANCES FOR POOL PUMP PROFILE
print(f"\n5. ALTERNATIVE APPLIANCES FOR POOL PUMP PROFILE")
print("-" * 55)

pool_pump_alternatives = {
    'storage_heaters': {
        'name': 'Electric Storage Heaters',
        'power_kw': 3.0,
        'runtime_hours': 2.0,
        'daily_energy_kwh': 6.0,
        'season': 'Winter (Oct-Mar)',
        'flexibility': 'Very High',
        'description': 'Perfect for EV rate charging, release heat during day'
    },
    'heat_pump_water_heater': {
        'name': 'Heat Pump Water Heater',
        'power_kw': 2.0,
        'runtime_hours': 2.0,
        'daily_energy_kwh': 4.0,
        'season': 'Year-round',
        'flexibility': 'High',
        'description': 'More efficient than immersion, can run during EV rate'
    },
    'workshop_equipment': {
        'name': 'Workshop/Garage Equipment',
        'power_kw': 1.5,
        'runtime_hours': 4.0,
        'daily_energy_kwh': 6.0,
        'season': 'Year-round',
        'flexibility': 'Very High',
        'description': 'Compressors, welders, tools - flexible timing'
    },
    'electric_underfloor_heating': {
        'name': 'Electric Underfloor Heating',
        'power_kw': 2.5,
        'runtime_hours': 2.4,
        'daily_energy_kwh': 6.0,
        'season': 'Winter (Nov-Mar)',
        'flexibility': 'High',
        'description': 'Thermal mass allows EV rate charging, day heat release'
    },
    'dehumidifier_system': {
        'name': 'Whole House Dehumidifier',
        'power_kw': 0.8,
        'runtime_hours': 7.5,
        'daily_energy_kwh': 6.0,
        'season': 'Year-round',
        'flexibility': 'Very High',
        'description': 'Can run during any low-rate period, improves air quality'
    }
}

print("POOL PUMP ALTERNATIVES (6 kWh daily, flexible timing):")
print("=" * 60)

for alt_id, specs in pool_pump_alternatives.items():
    # Calculate savings potential using EV rate
    current_cost_day_rate = specs['daily_energy_kwh'] * day_rate  # Assume currently on day rate
    optimized_cost_ev_rate = specs['daily_energy_kwh'] * ev_rate
    daily_savings = current_cost_day_rate - optimized_cost_ev_rate
    
    # Adjust for seasonal usage
    if 'Winter' in specs['season']:
        annual_savings = daily_savings * 150  # 5 months
    else:
        annual_savings = daily_savings * 365  # Year-round
    
    print(f"\n{specs['name']}:")
    print(f"  Power: {specs['power_kw']} kW")
    print(f"  Runtime: {specs['runtime_hours']} hours/day")
    print(f"  Daily energy: {specs['daily_energy_kwh']} kWh")
    print(f"  Season: {specs['season']}")
    print(f"  Flexibility: {specs['flexibility']}")
    print(f"  Annual savings potential: €{annual_savings:.2f}")
    print(f"  Description: {specs['description']}")

# 6. UPDATED IMPLEMENTATION PRIORITIES
print(f"\n6. UPDATED IMPLEMENTATION PRIORITIES WITH ACTUAL RATES")
print("-" * 65)

# Recalculate priorities based on actual savings potential
priority_analysis = []

for appliance_id, specs in appliances.items():
    daily_energy = specs['daily_energy_kwh']
    current_rate = rate_by_hour[specs['current_schedule_hour']]
    optimal_rate = rate_by_hour[specs['optimal_schedule_hour']]
    
    daily_savings = daily_energy * (current_rate - optimal_rate) * specs['shiftable_percentage']
    annual_savings = daily_savings * 365
    
    # Adjust for usage frequency
    if 'ev_charging' in appliance_id:
        annual_savings *= 0.5
    elif 'storage_heaters' in appliance_id:
        annual_savings *= 0.6
    
    priority_analysis.append({
        'appliance': specs['name'],
        'annual_savings': annual_savings,
        'rate_differential': current_rate - optimal_rate,
        'implementation_difficulty': 'Low' if 'ev' in appliance_id or 'storage' in appliance_id else 'Medium'
    })

# Sort by annual savings
priority_analysis.sort(key=lambda x: x['annual_savings'], reverse=True)

print("UPDATED PRIORITY RANKING:")
print("=" * 30)
for i, item in enumerate(priority_analysis, 1):
    print(f"{i}. {item['appliance']}")
    print(f"   Annual savings: €{item['annual_savings']:.2f}")
    print(f"   Rate differential: €{item['rate_differential']:.4f}/kWh")
    print(f"   Implementation: {item['implementation_difficulty']}")
    print()

# Save updated analysis
with open('/home/ubuntu/updated_rate_analysis_summary.txt', 'w') as f:
    f.write("UPDATED ANALYSIS WITH ACTUAL TIME-OF-USE RATES\n")
    f.write("=" * 50 + "\n\n")
    f.write(f"Current annual electricity cost: €{current_annual_cost:.2f}\n")
    f.write(f"Total annual savings potential: €{total_annual_savings:.2f}\n")
    f.write(f"Peak vs EV rate differential: €{peak_rate - ev_rate:.4f}/kWh\n")
    f.write(f"Day vs EV rate differential: €{day_rate - ev_rate:.4f}/kWh\n")
    f.write("\nTop 3 Opportunities:\n")
    for i, item in enumerate(priority_analysis[:3], 1):
        f.write(f"{i}. {item['appliance']}: €{item['annual_savings']:.2f}/year\n")

print(f"\nUpdated analysis complete!")
print("Summary saved to: updated_rate_analysis_summary.txt")

