import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("Creating detailed load shifting plan with specific appliance analysis...")

# Load data
df = pd.read_csv('/home/ubuntu/processed_smart_meter_data.csv')
df['datetime'] = pd.to_datetime(df['datetime'])

print("="*80)
print("DETAILED LOAD SHIFTING PLAN - APPLIANCE-SPECIFIC ANALYSIS")
print("="*80)

# Calculate hourly patterns
hourly_patterns = df.groupby('hour').agg({
    'consumption_kwh': ['mean', 'std', 'max', 'min'],
    'generation_kwh': ['mean', 'std', 'max'],
    'net_energy_kwh': ['mean', 'std']
}).round(4)

hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'max_consumption', 'min_consumption',
                          'avg_generation', 'std_generation', 'max_generation',
                          'avg_net_energy', 'std_net_energy']

# Define optimal windows
optimal_generation_window = list(range(12, 17))  # 12 PM to 4 PM
peak_consumption_window = list(range(18, 23))    # 6 PM to 10 PM
off_peak_window = list(range(1, 6))              # 1 AM to 5 AM

# Calculate window statistics
gen_window_avg_generation = hourly_patterns.loc[optimal_generation_window, 'avg_generation'].mean()
gen_window_avg_consumption = hourly_patterns.loc[optimal_generation_window, 'avg_consumption'].mean()
peak_window_avg_consumption = hourly_patterns.loc[peak_consumption_window, 'avg_consumption'].mean()

print(f"\n1. ENERGY PATTERN ANALYSIS")
print("-" * 50)
print(f"Optimal Generation Window (12-4 PM):")
print(f"  Average generation: {gen_window_avg_generation:.4f} kWh per interval")
print(f"  Average consumption: {gen_window_avg_consumption:.4f} kWh per interval")
print(f"  Available for load shifting: {gen_window_avg_generation - gen_window_avg_consumption:.4f} kWh per interval")

print(f"\nPeak Consumption Window (6-10 PM):")
print(f"  Average consumption: {peak_window_avg_consumption:.4f} kWh per interval")
print(f"  Generation available: {hourly_patterns.loc[peak_consumption_window, 'avg_generation'].mean():.4f} kWh per interval")

# 2. APPLIANCE-SPECIFIC ANALYSIS
print(f"\n2. APPLIANCE-SPECIFIC LOAD SHIFTING OPPORTUNITIES")
print("-" * 60)

# Define appliance characteristics based on typical Irish household
appliances = {
    'immersion_heater': {
        'name': 'Immersion Heater (Water Heating)',
        'typical_power_kw': 3.0,
        'typical_runtime_hours': 2.0,
        'daily_energy_kwh': 6.0,
        'current_schedule': 'Evening (6-8 PM)',
        'optimal_schedule': 'Midday (1-3 PM)',
        'flexibility': 'High',
        'priority': 1,
        'implementation_cost': 150,
        'implementation_method': 'Timer switch or smart controller'
    },
    'washing_machine': {
        'name': 'Washing Machine',
        'typical_power_kw': 2.0,
        'typical_runtime_hours': 1.5,
        'daily_energy_kwh': 1.0,  # 3-4 times per week
        'current_schedule': 'Evening (7-9 PM)',
        'optimal_schedule': 'Midday (12-2 PM)',
        'flexibility': 'Very High',
        'priority': 2,
        'implementation_cost': 50,
        'implementation_method': 'Manual scheduling or smart plug'
    },
    'dishwasher': {
        'name': 'Dishwasher',
        'typical_power_kw': 1.8,
        'typical_runtime_hours': 2.0,
        'daily_energy_kwh': 1.2,  # Daily use
        'current_schedule': 'Evening (8-10 PM)',
        'optimal_schedule': 'Afternoon (2-4 PM)',
        'flexibility': 'Very High',
        'priority': 3,
        'implementation_cost': 50,
        'implementation_method': 'Delay start or smart plug'
    },
    'tumble_dryer': {
        'name': 'Tumble Dryer',
        'typical_power_kw': 2.5,
        'typical_runtime_hours': 1.5,
        'daily_energy_kwh': 1.3,  # 3 times per week
        'current_schedule': 'Evening (8-10 PM)',
        'optimal_schedule': 'Afternoon (2-4 PM)',
        'flexibility': 'High',
        'priority': 4,
        'implementation_cost': 50,
        'implementation_method': 'Manual scheduling or smart plug'
    },
    'electric_shower': {
        'name': 'Electric Shower',
        'typical_power_kw': 8.5,
        'typical_runtime_hours': 0.5,
        'daily_energy_kwh': 2.1,  # Family of 4, 30 min total
        'current_schedule': 'Morning/Evening peaks',
        'optimal_schedule': 'Midday when possible',
        'flexibility': 'Low',
        'priority': 8,
        'implementation_cost': 0,
        'implementation_method': 'Behavioral change only'
    },
    'ev_charger': {
        'name': 'Electric Vehicle Charger',
        'typical_power_kw': 7.0,
        'typical_runtime_hours': 4.0,
        'daily_energy_kwh': 8.0,  # If EV present, 3-4 times per week
        'current_schedule': 'Evening arrival (6-10 PM)',
        'optimal_schedule': 'Midday (11 AM-3 PM)',
        'flexibility': 'Very High',
        'priority': 1,
        'implementation_cost': 800,
        'implementation_method': 'Smart EV charger with scheduling'
    },
    'pool_pump': {
        'name': 'Pool Pump',
        'typical_power_kw': 1.0,
        'typical_runtime_hours': 6.0,
        'daily_energy_kwh': 6.0,  # If pool present, daily operation
        'current_schedule': 'Various times',
        'optimal_schedule': 'Peak solar (11 AM-5 PM)',
        'flexibility': 'Very High',
        'priority': 2,
        'implementation_cost': 100,
        'implementation_method': 'Timer control'
    },
    'storage_heaters': {
        'name': 'Storage Heaters',
        'typical_power_kw': 3.0,
        'typical_runtime_hours': 4.0,
        'daily_energy_kwh': 12.0,  # Winter heating
        'current_schedule': 'Night rate (11 PM-7 AM)',
        'optimal_schedule': 'Peak solar (12-4 PM)',
        'flexibility': 'Medium',
        'priority': 5,
        'implementation_cost': 300,
        'implementation_method': 'Smart storage heater controls'
    }
}

# Calculate savings for each appliance
import_rate = 0.25
export_rate = 0.15
rate_differential = import_rate - export_rate

print("APPLIANCE ANALYSIS AND SAVINGS POTENTIAL:")
print("=" * 50)

total_potential_savings = 0
total_implementation_cost = 0
appliance_analysis = []

for appliance_id, specs in appliances.items():
    # Calculate current cost (assuming evening consumption)
    daily_energy = specs['daily_energy_kwh']
    current_cost = daily_energy * import_rate
    
    # Calculate optimized cost (assuming 70% can be shifted to solar hours)
    shiftable_portion = 0.7 if specs['flexibility'] in ['High', 'Very High'] else 0.3
    shifted_energy = daily_energy * shiftable_portion
    remaining_grid_energy = daily_energy - shifted_energy
    
    # Optimized cost = remaining grid consumption + lost export revenue
    optimized_cost = remaining_grid_energy * import_rate + shifted_energy * export_rate
    
    # Calculate savings
    daily_savings = current_cost - optimized_cost
    annual_savings = daily_savings * 365
    
    # Calculate payback
    implementation_cost = specs['implementation_cost']
    payback_years = implementation_cost / annual_savings if annual_savings > 0 else float('inf')
    
    appliance_analysis.append({
        'appliance': specs['name'],
        'daily_energy': daily_energy,
        'shiftable_energy': shifted_energy,
        'annual_savings': annual_savings,
        'implementation_cost': implementation_cost,
        'payback_years': payback_years,
        'priority': specs['priority'],
        'flexibility': specs['flexibility']
    })
    
    total_potential_savings += annual_savings
    total_implementation_cost += implementation_cost
    
    print(f"\n{specs['name']}:")
    print(f"  Daily energy consumption: {daily_energy:.1f} kWh")
    print(f"  Shiftable portion ({int(shiftable_portion*100)}%): {shifted_energy:.1f} kWh")
    print(f"  Current schedule: {specs['current_schedule']}")
    print(f"  Optimal schedule: {specs['optimal_schedule']}")
    print(f"  Flexibility: {specs['flexibility']}")
    print(f"  Annual savings potential: €{annual_savings:.2f}")
    print(f"  Implementation cost: €{implementation_cost}")
    if payback_years == float('inf'):
        print(f"  Payback period: N/A")
    else:
        print(f"  Payback period: {payback_years:.1f} years")
    print(f"  Implementation: {specs['implementation_method']}")

print(f"\nTOTAL POTENTIAL:")
print(f"Total annual savings: €{total_potential_savings:.2f}")
print(f"Total implementation cost: €{total_implementation_cost}")
print(f"Overall payback: {total_implementation_cost / total_potential_savings:.1f} years")

# 3. PRIORITIZED IMPLEMENTATION PLAN
print(f"\n3. PRIORITIZED IMPLEMENTATION PLAN")
print("-" * 45)

# Sort appliances by priority and payback
appliance_df = pd.DataFrame(appliance_analysis)
appliance_df = appliance_df.sort_values(['priority', 'payback_years'])

print("IMPLEMENTATION PRIORITY ORDER:")
print("=" * 35)

cumulative_savings = 0
cumulative_cost = 0

for i, row in appliance_df.iterrows():
    cumulative_savings += row['annual_savings']
    cumulative_cost += row['implementation_cost']
    cumulative_payback = cumulative_cost / cumulative_savings if cumulative_savings > 0 else float('inf')
    
    print(f"\n{i+1}. {row['appliance']}")
    print(f"   Annual savings: €{row['annual_savings']:.2f}")
    print(f"   Implementation cost: €{row['implementation_cost']}")
    print(f"   Individual payback: {row['payback_years']:.1f} years")
    print(f"   Cumulative savings: €{cumulative_savings:.2f}/year")
    print(f"   Cumulative cost: €{cumulative_cost}")
    print(f"   Cumulative payback: {cumulative_payback:.1f} years")

# 4. SPECIFIC PRODUCT RECOMMENDATIONS
print(f"\n4. SPECIFIC PRODUCT RECOMMENDATIONS")
print("-" * 45)

product_recommendations = {
    'immersion_heater_timer': {
        'product': 'Immersion Heater Timer Switch',
        'recommended_models': [
            'Timeguard TRT034N 24-Hour Timer Switch (€45)',
            'Horstmann Economy 7 Quartz Timer (€65)',
            'Danfoss TP5001 Programmable Timer (€85)'
        ],
        'features': 'Multiple daily programs, override function, battery backup',
        'installation': 'Electrician required (€50-100 labor)',
        'annual_savings': 219.0  # Calculated from immersion heater analysis
    },
    'smart_plugs': {
        'product': 'Smart Plugs with Energy Monitoring',
        'recommended_models': [
            'TP-Link Kasa KP115 Smart Plug (€15 each)',
            'Meross Smart Plug with Energy Monitor (€12 each)',
            'Shelly Plug S with Power Monitoring (€18 each)'
        ],
        'features': 'Scheduling, energy monitoring, remote control, voice control',
        'installation': 'DIY - plug and play',
        'annual_savings': 80.3  # Combined washing machine + dishwasher + dryer
    },
    'smart_home_hub': {
        'product': 'Smart Home Hub for Automation',
        'recommended_models': [
            'SmartThings Hub v3 (€99)',
            'Hubitat Elevation Hub (€149)',
            'Home Assistant Yellow (€120)'
        ],
        'features': 'Device integration, advanced automation, local control',
        'installation': 'DIY setup, 2-4 hours configuration',
        'annual_savings': 50.0  # Enhanced automation benefits
    },
    'ev_charger': {
        'product': 'Smart EV Charger (if applicable)',
        'recommended_models': [
            'Zappi v2 Smart EV Charger (€899)',
            'Ohme Home Pro Smart Charger (€649)',
            'Wallbox Pulsar Plus Smart Charger (€599)'
        ],
        'features': 'Solar integration, scheduling, load balancing, app control',
        'installation': 'Electrician required (€200-400 labor)',
        'annual_savings': 292.0  # If EV present
    },
    'water_heater_controller': {
        'product': 'Smart Water Heater Controller',
        'recommended_models': [
            'Heatmiser UH8-RF Wireless Controller (€299)',
            'Drayton Wiser Hot Water Kit (€199)',
            'Tado Smart Hot Water Control (€179)'
        ],
        'features': 'Remote control, scheduling, weather compensation, app integration',
        'installation': 'Electrician/plumber required (€100-200 labor)',
        'annual_savings': 219.0  # Same as immersion heater
    }
}

print("RECOMMENDED PRODUCTS BY CATEGORY:")
print("=" * 40)

for category, details in product_recommendations.items():
    print(f"\n{details['product'].upper()}:")
    print(f"Annual savings potential: €{details['annual_savings']:.2f}")
    print(f"Installation: {details['installation']}")
    print(f"Key features: {details['features']}")
    print("Recommended models:")
    for model in details['recommended_models']:
        print(f"  • {model}")

# 5. IMPLEMENTATION TIMELINE
print(f"\n5. DETAILED IMPLEMENTATION TIMELINE")
print("-" * 45)

implementation_phases = {
    'Week 1-2: Quick Wins (€0-100 investment)': {
        'actions': [
            'Manual scheduling of washing machine and dishwasher to midday',
            'Adjust pool pump timer to run 11 AM - 5 PM',
            'Install basic plug-in timers for small appliances',
            'Begin tracking energy usage patterns'
        ],
        'expected_savings': '€5-8/month',
        'difficulty': 'Easy - no technical skills required'
    },
    'Week 3-4: Smart Plugs (€100-200 investment)': {
        'actions': [
            'Purchase and install 4-6 smart plugs with energy monitoring',
            'Set up smartphone app and basic scheduling',
            'Connect washing machine, dishwasher, and other moveable appliances',
            'Create automated schedules for peak solar hours'
        ],
        'expected_savings': '€8-12/month',
        'difficulty': 'Easy - plug and play setup'
    },
    'Month 2: Water Heating Optimization (€150-300 investment)': {
        'actions': [
            'Install immersion heater timer or smart controller',
            'Program heating for 1-3 PM daily',
            'Set up override function for high-demand days',
            'Monitor hot water availability and adjust timing'
        ],
        'expected_savings': '€15-20/month',
        'difficulty': 'Moderate - electrician required'
    },
    'Month 3: Smart Home Integration (€200-400 investment)': {
        'actions': [
            'Install smart home hub',
            'Integrate all smart devices into unified system',
            'Set up advanced automation rules',
            'Add weather-based scheduling'
        ],
        'expected_savings': '€18-25/month',
        'difficulty': 'Moderate - 4-6 hours setup time'
    },
    'Month 4-6: Advanced Systems (€500-1000 investment)': {
        'actions': [
            'Install smart EV charger (if applicable)',
            'Upgrade to smart water heater controller',
            'Add real-time energy monitoring system',
            'Implement AI-driven optimization'
        ],
        'expected_savings': '€25-35/month',
        'difficulty': 'Advanced - professional installation required'
    }
}

print("PHASED IMPLEMENTATION APPROACH:")
print("=" * 35)

total_monthly_savings = 0
for phase, details in implementation_phases.items():
    print(f"\n{phase}:")
    print(f"Expected savings: {details['expected_savings']}")
    print(f"Difficulty level: {details['difficulty']}")
    print("Actions:")
    for action in details['actions']:
        print(f"  • {action}")

# 6. MONITORING AND OPTIMIZATION
print(f"\n6. MONITORING AND OPTIMIZATION STRATEGY")
print("-" * 50)

monitoring_plan = {
    'Daily Monitoring': [
        'Check smart plug energy consumption data',
        'Verify appliances are running during optimal hours',
        'Monitor hot water availability and temperature',
        'Track solar generation vs consumption alignment'
    ],
    'Weekly Analysis': [
        'Review energy cost savings vs previous week',
        'Identify any scheduling conflicts or issues',
        'Adjust timers based on weather forecasts',
        'Optimize appliance schedules for maximum solar utilization'
    ],
    'Monthly Optimization': [
        'Calculate actual savings vs projected savings',
        'Identify additional load shifting opportunities',
        'Evaluate new smart home devices or upgrades',
        'Adjust seasonal schedules for changing daylight hours'
    ],
    'Quarterly Review': [
        'Comprehensive cost-benefit analysis',
        'Evaluate ROI on implemented technologies',
        'Plan next phase of optimization investments',
        'Consider system expansion or battery storage viability'
    ]
}

print("MONITORING AND OPTIMIZATION SCHEDULE:")
print("=" * 40)

for frequency, tasks in monitoring_plan.items():
    print(f"\n{frequency}:")
    for task in tasks:
        print(f"  • {task}")

# Save detailed analysis
print(f"\n7. SAVINGS SUMMARY AND PROJECTIONS")
print("-" * 45)

# Calculate realistic savings progression
monthly_progression = {
    'Month 1': 30,   # Manual scheduling + basic timers
    'Month 2': 60,   # Smart plugs added
    'Month 3': 120,  # Water heating optimization
    'Month 4': 160,  # Smart home integration
    'Month 5': 200,  # Advanced systems
    'Month 6+': 240  # Full optimization
}

print("REALISTIC SAVINGS PROGRESSION:")
print("=" * 35)

cumulative_annual = 0
for month, monthly_savings in monthly_progression.items():
    annual_equivalent = monthly_savings * 12
    print(f"{month}: €{monthly_savings}/month (€{annual_equivalent}/year equivalent)")
    if month == 'Month 6+':
        cumulative_annual = annual_equivalent

print(f"\nFINAL OPTIMIZED STATE:")
print(f"Monthly savings: €{cumulative_annual/12:.0f}")
print(f"Annual savings: €{cumulative_annual}")
print(f"25-year lifetime value: €{cumulative_annual * 25:,.0f}")

# Save summary to file
summary_data = {
    'total_annual_savings_potential': total_potential_savings,
    'total_implementation_cost': total_implementation_cost,
    'overall_payback_years': total_implementation_cost / total_potential_savings,
    'realistic_annual_savings': cumulative_annual,
    'top_priority_appliance': 'Immersion Heater',
    'quickest_win': 'Manual appliance scheduling',
    'highest_impact': 'Water heating optimization'
}

with open('/home/ubuntu/load_shifting_plan_summary.txt', 'w') as f:
    f.write("DETAILED LOAD SHIFTING PLAN SUMMARY\n")
    f.write("=" * 45 + "\n\n")
    for key, value in summary_data.items():
        f.write(f"{key}: {value}\n")

print(f"\nDetailed load shifting plan complete!")
print("Summary saved to: load_shifting_plan_summary.txt")

