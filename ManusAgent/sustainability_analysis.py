import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("Analyzing sustainability benefits of load shifting and battery storage...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

print("="*80)
print("SUSTAINABILITY IMPACT ANALYSIS - LOAD SHIFTING & BATTERY STORAGE")
print("="*80)

# 1. CARBON INTENSITY ANALYSIS
print("\n1. CARBON INTENSITY AND GRID IMPACT ANALYSIS")
print("-" * 55)

# Ireland's electricity grid carbon intensity by hour (approximate values)
# Based on EirGrid data - higher carbon intensity during evening peaks when gas plants operate
carbon_intensity_by_hour = {
    0: 320, 1: 310, 2: 300, 3: 295, 4: 300, 5: 310,      # Night: moderate (wind + some gas)
    6: 350, 7: 380, 8: 400, 9: 390, 10: 370, 11: 350,    # Morning: higher (gas peaking)
    12: 280, 13: 260, 14: 250, 15: 240, 16: 260, 17: 290, # Midday: lower (solar + wind)
    18: 420, 19: 450, 20: 480, 21: 470, 22: 440, 23: 380  # Evening: highest (gas peaking)
}  # gCO2/kWh

# Calculate hourly patterns
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': 'mean',
    'generation_kwh': 'mean',
    'net_energy_kwh': 'mean'
}).round(4)

print("Ireland Grid Carbon Intensity by Hour:")
print("Time Period | Carbon Intensity | Grid Mix")
print("-" * 45)
print("Night (12-6 AM)  | 300-320 gCO2/kWh | Wind + Base Load")
print("Morning (6-12 PM) | 350-400 gCO2/kWh | Gas Peaking + Renewables") 
print("Midday (12-6 PM)  | 240-290 gCO2/kWh | Solar + Wind Peak")
print("Evening (6-12 AM) | 380-480 gCO2/kWh | Gas Peaking Dominance")

# 2. LOAD SHIFTING CARBON BENEFITS
print(f"\n2. LOAD SHIFTING CARBON FOOTPRINT REDUCTION")
print("-" * 50)

# Calculate current carbon footprint
current_carbon_footprint = 0
optimized_carbon_footprint = 0

for hour in range(24):
    consumption = hourly_patterns.loc[hour, 'consumption_kwh']
    generation = hourly_patterns.loc[hour, 'generation_kwh']
    net_consumption = max(0, consumption - generation)  # Only count grid consumption
    
    carbon_intensity = carbon_intensity_by_hour[hour]
    current_carbon_footprint += net_consumption * carbon_intensity

# Calculate optimized carbon footprint with load shifting
# Assume 30% of evening consumption (high carbon) shifted to midday (low carbon)
load_shifting_scenarios = {
    'immersion_heater': {
        'shifted_kwh_daily': 4.2,  # 6 kWh * 70% shiftable
        'from_hour': 20,  # 8 PM (high carbon)
        'to_hour': 14,    # 2 PM (low carbon)
        'annual_kwh': 4.2 * 365
    },
    'washing_machine': {
        'shifted_kwh_daily': 0.7,  # 1 kWh * 70% shiftable
        'from_hour': 19,  # 7 PM
        'to_hour': 12,    # 12 PM
        'annual_kwh': 0.7 * 365
    },
    'dishwasher': {
        'shifted_kwh_daily': 0.84,  # 1.2 kWh * 70% shiftable
        'from_hour': 21,  # 9 PM
        'to_hour': 15,    # 3 PM
        'annual_kwh': 0.84 * 365
    },
    'ev_charging': {
        'shifted_kwh_daily': 5.6,  # 8 kWh * 70% shiftable
        'from_hour': 19,  # 7 PM
        'to_hour': 13,    # 1 PM
        'annual_kwh': 5.6 * 365 * 0.5  # Assume 3-4 times per week
    },
    'pool_pump': {
        'shifted_kwh_daily': 4.2,  # 6 kWh * 70% shiftable
        'from_hour': 22,  # 10 PM
        'to_hour': 13,    # 1 PM
        'annual_kwh': 4.2 * 365
    }
}

total_carbon_reduction = 0
total_shifted_kwh = 0

print("CARBON FOOTPRINT REDUCTION BY APPLIANCE:")
print("=" * 45)

for appliance, data in load_shifting_scenarios.items():
    from_carbon = carbon_intensity_by_hour[data['from_hour']]
    to_carbon = carbon_intensity_by_hour[data['to_hour']]
    
    daily_carbon_reduction = data['shifted_kwh_daily'] * (from_carbon - to_carbon)
    annual_carbon_reduction = daily_carbon_reduction * 365 / 1000  # Convert to kg CO2
    
    total_carbon_reduction += annual_carbon_reduction
    total_shifted_kwh += data['annual_kwh']
    
    print(f"\n{appliance.replace('_', ' ').title()}:")
    print(f"  Shifted energy: {data['shifted_kwh_daily']:.1f} kWh/day")
    print(f"  From: {data['from_hour']}:00 ({from_carbon} gCO2/kWh)")
    print(f"  To: {data['to_hour']}:00 ({to_carbon} gCO2/kWh)")
    print(f"  Carbon intensity reduction: {from_carbon - to_carbon} gCO2/kWh")
    print(f"  Annual CO2 reduction: {annual_carbon_reduction:.1f} kg CO2")

print(f"\nTOTAL LOAD SHIFTING IMPACT:")
print(f"Total energy shifted: {total_shifted_kwh:.0f} kWh/year")
print(f"Total CO2 reduction: {total_carbon_reduction:.1f} kg CO2/year")
print(f"Equivalent to: {total_carbon_reduction/1000:.2f} tonnes CO2/year")

# 3. BATTERY STORAGE CARBON ANALYSIS
print(f"\n3. BATTERY STORAGE CARBON IMPACT ANALYSIS")
print("-" * 45)

# Battery storage carbon analysis
battery_capacity = 6  # kWh
daily_cycles = 0.8    # Realistic utilization
annual_cycles = daily_cycles * 365
battery_efficiency = 0.9

# Carbon benefit: storing low-carbon midday electricity for high-carbon evening use
midday_carbon_intensity = 250  # gCO2/kWh (average 12-4 PM)
evening_carbon_intensity = 450  # gCO2/kWh (average 6-10 PM)

daily_stored_energy = battery_capacity * daily_cycles * battery_efficiency
annual_stored_energy = daily_stored_energy * 365

battery_carbon_benefit = annual_stored_energy * (evening_carbon_intensity - midday_carbon_intensity) / 1000

# Battery manufacturing carbon footprint
battery_manufacturing_carbon = battery_capacity * 150  # kg CO2 per kWh (typical LiFePO4)
battery_lifespan_years = 15
annual_manufacturing_carbon = battery_manufacturing_carbon / battery_lifespan_years

net_battery_carbon_benefit = battery_carbon_benefit - annual_manufacturing_carbon

print(f"Battery Storage Carbon Analysis:")
print(f"Battery capacity: {battery_capacity} kWh")
print(f"Annual energy stored: {annual_stored_energy:.0f} kWh")
print(f"Carbon intensity difference: {evening_carbon_intensity - midday_carbon_intensity} gCO2/kWh")
print(f"Annual carbon benefit: {battery_carbon_benefit:.1f} kg CO2")
print(f"Manufacturing footprint (annual): {annual_manufacturing_carbon:.1f} kg CO2")
print(f"Net annual carbon benefit: {net_battery_carbon_benefit:.1f} kg CO2")

# 4. GRID STABILITY AND RENEWABLE INTEGRATION BENEFITS
print(f"\n4. GRID STABILITY AND RENEWABLE INTEGRATION BENEFITS")
print("-" * 60)

# Calculate grid impact metrics
peak_consumption_reduction = sum([data['shifted_kwh_daily'] for data in load_shifting_scenarios.values()])
peak_demand_reduction_percent = (peak_consumption_reduction / 15) * 100  # Assume 15 kWh evening consumption

print(f"GRID IMPACT METRICS:")
print(f"Peak demand reduction: {peak_consumption_reduction:.1f} kWh/day")
print(f"Peak demand reduction: {peak_demand_reduction_percent:.1f}%")
print(f"Annual peak reduction: {peak_consumption_reduction * 365:.0f} kWh")

print(f"\nRENEWABLE INTEGRATION BENEFITS:")
print(f"• Increased solar self-consumption: {total_shifted_kwh:.0f} kWh/year")
print(f"• Reduced grid export during oversupply periods")
print(f"• Decreased reliance on fossil fuel peaking plants")
print(f"• Enhanced grid stability through demand response")

# 5. BROADER ENVIRONMENTAL BENEFITS
print(f"\n5. BROADER ENVIRONMENTAL BENEFITS")
print("-" * 40)

# Calculate equivalent environmental impacts
car_emissions_per_km = 120  # gCO2/km (average car)
tree_co2_absorption = 22    # kg CO2/year per mature tree

equivalent_car_km = (total_carbon_reduction * 1000) / car_emissions_per_km
equivalent_trees = total_carbon_reduction / tree_co2_absorption

print(f"ENVIRONMENTAL EQUIVALENTS (Load Shifting Only):")
print(f"CO2 reduction equivalent to:")
print(f"• Driving {equivalent_car_km:.0f} km less per year")
print(f"• Planting {equivalent_trees:.1f} mature trees")
print(f"• Removing a car from roads for {equivalent_car_km/15000:.1f} years")

# 6. LIFECYCLE SUSTAINABILITY ANALYSIS
print(f"\n6. LIFECYCLE SUSTAINABILITY ANALYSIS")
print("-" * 42)

# Smart device lifecycle analysis
smart_devices = {
    'smart_plugs': {'quantity': 4, 'lifespan_years': 8, 'manufacturing_co2_kg': 2},
    'smart_controller': {'quantity': 1, 'lifespan_years': 12, 'manufacturing_co2_kg': 15},
    'smart_hub': {'quantity': 1, 'lifespan_years': 10, 'manufacturing_co2_kg': 8},
    'ev_charger': {'quantity': 1, 'lifespan_years': 15, 'manufacturing_co2_kg': 50}
}

total_device_manufacturing_carbon = 0
for device, specs in smart_devices.items():
    device_carbon = specs['quantity'] * specs['manufacturing_co2_kg']
    annual_carbon = device_carbon / specs['lifespan_years']
    total_device_manufacturing_carbon += annual_carbon
    
    print(f"{device.replace('_', ' ').title()}:")
    print(f"  Manufacturing footprint: {device_carbon} kg CO2")
    print(f"  Annual footprint: {annual_carbon:.1f} kg CO2/year")

print(f"\nTOTAL DEVICE MANUFACTURING:")
print(f"Annual manufacturing footprint: {total_device_manufacturing_carbon:.1f} kg CO2/year")

# Net sustainability benefit
net_annual_carbon_benefit = total_carbon_reduction - total_device_manufacturing_carbon
carbon_payback_years = (sum([specs['quantity'] * specs['manufacturing_co2_kg'] 
                            for specs in smart_devices.values()]) / total_carbon_reduction)

print(f"\nNET SUSTAINABILITY IMPACT:")
print(f"Annual carbon benefit: {total_carbon_reduction:.1f} kg CO2/year")
print(f"Annual manufacturing cost: {total_device_manufacturing_carbon:.1f} kg CO2/year")
print(f"Net annual benefit: {net_annual_carbon_benefit:.1f} kg CO2/year")
print(f"Carbon payback period: {carbon_payback_years:.1f} years")

# 7. FUTURE SUSTAINABILITY PROJECTIONS
print(f"\n7. FUTURE SUSTAINABILITY PROJECTIONS")
print("-" * 42)

# Ireland's grid decarbonization trajectory
grid_carbon_reduction_per_year = 3  # % per year (Ireland's renewable targets)
current_avg_carbon_intensity = 350  # gCO2/kWh
years_projection = [1, 5, 10, 15, 20]

print(f"GRID DECARBONIZATION IMPACT:")
print(f"Year | Grid Carbon | Load Shift Benefit | Cumulative CO2 Saved")
print("-" * 60)

cumulative_co2_saved = 0
for year in years_projection:
    grid_carbon = current_avg_carbon_intensity * (1 - grid_carbon_reduction_per_year/100)**year
    # As grid gets cleaner, load shifting benefit decreases but remains positive
    load_shift_benefit = total_carbon_reduction * (grid_carbon / current_avg_carbon_intensity)
    cumulative_co2_saved += load_shift_benefit
    
    print(f"{year:4d} | {grid_carbon:8.0f}    | {load_shift_benefit:13.1f}      | {cumulative_co2_saved:13.1f}")

# 8. SUSTAINABILITY RECOMMENDATIONS
print(f"\n8. SUSTAINABILITY RECOMMENDATIONS")
print("-" * 40)

sustainability_recommendations = {
    'Immediate (High Impact)': [
        'Prioritize load shifting over battery storage for maximum carbon reduction',
        'Focus on shifting high-carbon evening loads to low-carbon midday hours',
        'Target water heating as highest carbon impact opportunity',
        'Implement EV charging optimization if applicable'
    ],
    'Medium-term (Infrastructure)': [
        'Choose energy-efficient smart devices with long lifespans',
        'Select renewable energy suppliers for remaining grid consumption',
        'Consider heat pump integration for thermal load shifting',
        'Evaluate community energy storage participation'
    ],
    'Long-term (System Integration)': [
        'Plan for grid services participation (demand response)',
        'Consider vehicle-to-grid integration when available',
        'Evaluate green hydrogen production during excess generation',
        'Participate in local energy communities and peer-to-peer trading'
    ]
}

for category, recommendations in sustainability_recommendations.items():
    print(f"\n{category}:")
    for rec in recommendations:
        print(f"  • {rec}")

# Save sustainability analysis
sustainability_summary = {
    'annual_co2_reduction_kg': total_carbon_reduction,
    'equivalent_car_km_avoided': equivalent_car_km,
    'equivalent_trees_planted': equivalent_trees,
    'carbon_payback_years': carbon_payback_years,
    'net_annual_carbon_benefit_kg': net_annual_carbon_benefit,
    'peak_demand_reduction_kwh': peak_consumption_reduction,
    'renewable_integration_kwh': total_shifted_kwh
}

with open('/home/ubuntu/sustainability_analysis_summary.txt', 'w') as f:
    f.write("SUSTAINABILITY ANALYSIS SUMMARY\n")
    f.write("=" * 40 + "\n\n")
    for key, value in sustainability_summary.items():
        f.write(f"{key}: {value:.1f}\n")

print(f"\n\nSustainability analysis complete!")
print("Summary saved to: sustainability_analysis_summary.txt")

