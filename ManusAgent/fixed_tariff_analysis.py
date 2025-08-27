import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

print("🔍 COMPREHENSIVE TARIFF ANALYSIS FOR IRISH ENERGY PLANS")
print("="*80)

# Read the tariff plans file
tariff_df = pd.read_excel('/home/ubuntu/upload/TariffPlans.xlsx')
print(f"✅ Successfully loaded {len(tariff_df)} tariff plans")

# Your current consumption pattern (from previous analysis)
hourly_consumption = {
    0: 0.160, 1: 0.160, 2: 0.200, 3: 0.240, 4: 0.160, 5: 0.120,
    6: 0.100, 7: 0.080, 8: 0.060, 9: 0.060, 10: 0.060, 11: 0.080,
    12: 0.120, 13: 0.160, 14: 0.240, 15: 0.300, 16: 0.280, 17: 0.220,
    18: 0.360, 19: 0.500, 20: 0.960, 21: 0.700, 22: 0.400, 23: 0.240
}

# Your current rate structure
current_rates = {
    'day': {'rate': 0.3351, 'hours': [8,9,10,11,12,13,14,15,16,19,20,21,22]},
    'night': {'rate': 0.2527, 'hours': [23,0,1,5,6,7]},
    'peak': {'rate': 0.4673, 'hours': [17,18]},
    'ev': {'rate': 0.0854, 'hours': [2,3,4]}
}

# Calculate current annual cost
current_daily_cost = 0
for hour, consumption in hourly_consumption.items():
    for period, data in current_rates.items():
        if hour in data['hours']:
            current_daily_cost += consumption * data['rate']
            break

current_annual_cost = current_daily_cost * 365

print(f"📊 YOUR CURRENT SITUATION")
print(f"Current daily electricity cost: €{current_daily_cost:.3f}")
print(f"Current annual electricity cost: €{current_annual_cost:.2f}")

# Optimized consumption pattern (after implementing recommendations)
optimized_consumption = hourly_consumption.copy()

# Apply load shifting recommendations
# Shift water heating from peak hours (17-18) to EV hours (2-4)
peak_water_heating = 0.15
optimized_consumption[17] = max(0, optimized_consumption[17] - peak_water_heating * 0.6)
optimized_consumption[18] = max(0, optimized_consumption[18] - peak_water_heating * 0.4)
optimized_consumption[2] += peak_water_heating * 0.3
optimized_consumption[3] += peak_water_heating * 0.4
optimized_consumption[4] += peak_water_heating * 0.3

# Shift appliances from evening (19-22) to EV hours (2-4)
appliance_load = 0.25
optimized_consumption[20] = max(0, optimized_consumption[20] - appliance_load * 0.4)
optimized_consumption[21] = max(0, optimized_consumption[21] - appliance_load * 0.4)
optimized_consumption[22] = max(0, optimized_consumption[22] - appliance_load * 0.2)
optimized_consumption[2] += appliance_load * 0.2
optimized_consumption[3] += appliance_load * 0.4
optimized_consumption[4] += appliance_load * 0.4

def calculate_annual_cost_from_tariff(consumption_pattern, tariff_row):
    """Calculate annual cost for a specific tariff plan"""
    
    try:
        # Extract rates from tariff row
        day_rate = tariff_row.get('Day_Rate', 0) / 100  # Convert cents to euros
        night_rate = tariff_row.get('Night_Rate', day_rate) / 100
        peak_rate = tariff_row.get('Peak_Rate', day_rate) / 100
        ev_rate = tariff_row.get('EV_Rate', night_rate) / 100
        
        # Extract time periods
        day_period = str(tariff_row.get('Day', '8:00-23:00'))
        night_period = str(tariff_row.get('Night', '23:00-8:00'))
        peak_period = str(tariff_row.get('Peak', '17:00-19:00'))
        ev_period = str(tariff_row.get('EV', '2:00-5:00'))
        
        # Parse time periods to get hour ranges
        def parse_time_period(period_str):
            try:
                if '-' in period_str and ':' in period_str:
                    start_str, end_str = period_str.split('-')
                    start_hour = int(start_str.split(':')[0])
                    end_hour = int(end_str.split(':')[0])
                    
                    if end_hour <= start_hour:  # Crosses midnight
                        hours = list(range(start_hour, 24)) + list(range(0, end_hour))
                    else:
                        hours = list(range(start_hour, end_hour))
                    return hours
                else:
                    return []
            except:
                return []
        
        day_hours = parse_time_period(day_period)
        night_hours = parse_time_period(night_period)
        peak_hours = parse_time_period(peak_period)
        ev_hours = parse_time_period(ev_period)
        
        # If no specific periods defined, use defaults
        if not day_hours:
            day_hours = list(range(8, 23))
        if not night_hours:
            night_hours = [23, 0, 1, 2, 3, 4, 5, 6, 7]
        if not peak_hours and peak_rate > day_rate:
            peak_hours = [17, 18]
        if not ev_hours and ev_rate < night_rate:
            ev_hours = [2, 3, 4]
        
        # Calculate daily cost
        daily_cost = 0
        for hour, consumption in consumption_pattern.items():
            # Determine which rate applies (priority: EV > Peak > Night > Day)
            if hour in ev_hours and ev_rate > 0:
                rate = ev_rate
                period = 'EV'
            elif hour in peak_hours and peak_rate > 0:
                rate = peak_rate
                period = 'Peak'
            elif hour in night_hours:
                rate = night_rate
                period = 'Night'
            else:
                rate = day_rate
                period = 'Day'
            
            daily_cost += consumption * rate
        
        # Add standing charges
        annual_standing = tariff_row.get('Annual_Standing_Charge', 0) / 100
        annual_pso = tariff_row.get('Annual_PSO', 0) / 100
        
        annual_cost = daily_cost * 365 + annual_standing + annual_pso
        
        return {
            'daily_energy_cost': daily_cost,
            'annual_energy_cost': daily_cost * 365,
            'annual_standing_charge': annual_standing,
            'annual_pso': annual_pso,
            'total_annual_cost': annual_cost,
            'rates': {
                'day': day_rate,
                'night': night_rate,
                'peak': peak_rate,
                'ev': ev_rate
            },
            'periods': {
                'day_hours': day_hours,
                'night_hours': night_hours,
                'peak_hours': peak_hours,
                'ev_hours': ev_hours
            }
        }
        
    except Exception as e:
        return None

# Analyze all tariff plans
print(f"\n🎯 ANALYZING ALL {len(tariff_df)} TARIFF PLANS")
print("="*60)

tariff_results = []

for i, row in tariff_df.iterrows():
    supplier = str(row.get('Supplier', 'Unknown'))
    plan_name = str(row.get('Tariff Plan', f'Plan {i}'))
    plan_type = str(row.get('Type', 'Unknown'))
    location = str(row.get('Location', 'Unknown'))
    
    # Calculate costs for current consumption
    current_analysis = calculate_annual_cost_from_tariff(hourly_consumption, row)
    
    # Calculate costs for optimized consumption
    optimized_analysis = calculate_annual_cost_from_tariff(optimized_consumption, row)
    
    if current_analysis and optimized_analysis:
        result = {
            'supplier': supplier,
            'plan_name': plan_name,
            'plan_type': plan_type,
            'location': location,
            'current_annual_cost': current_analysis['total_annual_cost'],
            'optimized_annual_cost': optimized_analysis['total_annual_cost'],
            'optimization_savings': current_analysis['total_annual_cost'] - optimized_analysis['total_annual_cost'],
            'vs_current_plan': current_analysis['total_annual_cost'] - current_annual_cost,
            'rates': current_analysis['rates'],
            'has_ev_rate': current_analysis['rates']['ev'] > 0 and current_analysis['rates']['ev'] < current_analysis['rates']['night'],
            'has_peak_rate': current_analysis['rates']['peak'] > current_analysis['rates']['day']
        }
        
        tariff_results.append(result)

# Sort results by optimized annual cost (best overall value)
tariff_results.sort(key=lambda x: x['optimized_annual_cost'])

print(f"✅ Successfully analyzed {len(tariff_results)} tariff plans")

# Display top results
print(f"\n🏆 TOP 15 TARIFF PLANS (Ranked by Optimized Cost)")
print("="*100)
print(f"{'Rank':<4} {'Supplier':<15} {'Plan':<30} {'Type':<6} {'Current':<10} {'Optimized':<10} {'Opt.Savings':<11} {'vs Current':<10}")
print("-" * 100)

for i, result in enumerate(tariff_results[:15], 1):
    supplier = result['supplier'][:14]
    plan = result['plan_name'][:29]
    plan_type = result['plan_type'][:5]
    current = result['current_annual_cost']
    optimized = result['optimized_annual_cost']
    opt_savings = result['optimization_savings']
    vs_current = result['vs_current_plan']
    
    print(f"{i:<4} {supplier:<15} {plan:<30} {plan_type:<6} €{current:<9.0f} €{optimized:<9.0f} €{opt_savings:<10.0f} €{vs_current:<9.0f}")

# Find the best options
best_current = min(tariff_results, key=lambda x: x['current_annual_cost'])
best_optimized = min(tariff_results, key=lambda x: x['optimized_annual_cost'])
best_savings = max(tariff_results, key=lambda x: x['optimization_savings'])

print(f"\n🎯 KEY RECOMMENDATIONS")
print("="*50)

print(f"1. BEST FOR CURRENT USAGE PATTERN:")
print(f"   {best_current['supplier']} - {best_current['plan_name']}")
print(f"   Annual cost: €{best_current['current_annual_cost']:.0f}")
print(f"   Savings vs your current plan: €{-best_current['vs_current_plan']:.0f}")

print(f"\n2. BEST OVERALL VALUE (with optimization):")
print(f"   {best_optimized['supplier']} - {best_optimized['plan_name']}")
print(f"   Optimized annual cost: €{best_optimized['optimized_annual_cost']:.0f}")
print(f"   Total savings potential: €{current_annual_cost - best_optimized['optimized_annual_cost']:.0f}")

print(f"\n3. BEST FOR LOAD SHIFTING:")
print(f"   {best_savings['supplier']} - {best_savings['plan_name']}")
print(f"   Optimization savings: €{best_savings['optimization_savings']:.0f}")
print(f"   Has EV rate: {best_savings['has_ev_rate']}")

# Analyze your current plan position
current_plan_equivalent = None
for result in tariff_results:
    if abs(result['vs_current_plan']) < 20:  # Within €20 of current cost
        current_plan_equivalent = result
        break

if current_plan_equivalent:
    current_rank = tariff_results.index(current_plan_equivalent) + 1
    print(f"\n📊 YOUR CURRENT PLAN ANALYSIS:")
    print(f"   Estimated rank: #{current_rank} out of {len(tariff_results)} plans")
    print(f"   Performance: {'Good' if current_rank <= len(tariff_results)//3 else 'Average' if current_rank <= 2*len(tariff_results)//3 else 'Poor'}")

# Analyze plan types
print(f"\n📈 PLAN TYPE ANALYSIS")
print("="*40)

# Group by plan type
type_analysis = {}
for result in tariff_results:
    plan_type = result['plan_type']
    if plan_type not in type_analysis:
        type_analysis[plan_type] = []
    type_analysis[plan_type].append(result)

for plan_type, plans in type_analysis.items():
    if len(plans) >= 5:  # Only analyze types with sufficient data
        avg_current = np.mean([p['current_annual_cost'] for p in plans])
        avg_optimized = np.mean([p['optimized_annual_cost'] for p in plans])
        avg_savings = np.mean([p['optimization_savings'] for p in plans])
        
        print(f"{plan_type} plans ({len(plans)} available):")
        print(f"  Average current cost: €{avg_current:.0f}")
        print(f"  Average optimized cost: €{avg_optimized:.0f}")
        print(f"  Average optimization savings: €{avg_savings:.0f}")

# Key insights
print(f"\n💡 KEY INSIGHTS & RECOMMENDATIONS")
print("="*50)

cheapest_current = min(r['current_annual_cost'] for r in tariff_results)
cheapest_optimized = min(r['optimized_annual_cost'] for r in tariff_results)
max_optimization = max(r['optimization_savings'] for r in tariff_results)

print(f"1. SWITCHING TARIFF PLANS:")
print(f"   • Best case savings: €{current_annual_cost - cheapest_current:.0f}/year")
print(f"   • Your current plan costs €{current_annual_cost:.0f}/year")
print(f"   • Cheapest available plan: €{cheapest_current:.0f}/year")

print(f"\n2. LOAD SHIFTING OPTIMIZATION:")
print(f"   • Maximum optimization savings: €{max_optimization:.0f}/year")
print(f"   • Best combined strategy saves: €{current_annual_cost - cheapest_optimized:.0f}/year")

print(f"\n3. STRATEGY RECOMMENDATION:")
total_potential = current_annual_cost - cheapest_optimized
plan_savings = current_annual_cost - cheapest_current
optimization_savings = max_optimization

if plan_savings > optimization_savings:
    print(f"   • PRIORITY: Switch tariff plans (€{plan_savings:.0f} savings)")
    print(f"   • SECONDARY: Implement load shifting (€{optimization_savings:.0f} additional)")
else:
    print(f"   • PRIORITY: Implement load shifting (€{optimization_savings:.0f} savings)")
    print(f"   • SECONDARY: Consider switching plans (€{plan_savings:.0f} additional)")

print(f"   • TOTAL POTENTIAL: €{total_potential:.0f}/year combined savings")

# EV rate analysis
ev_plans = [r for r in tariff_results if r['has_ev_rate']]
if ev_plans:
    print(f"\n4. EV RATE PLANS:")
    print(f"   • {len(ev_plans)} plans offer EV rates")
    best_ev_plan = min(ev_plans, key=lambda x: x['optimized_annual_cost'])
    print(f"   • Best EV plan: {best_ev_plan['supplier']} - {best_ev_plan['plan_name']}")
    print(f"   • Optimized cost: €{best_ev_plan['optimized_annual_cost']:.0f}")
    print(f"   • EV rate: {best_ev_plan['rates']['ev']:.4f} €/kWh")

# Create summary visualization data
print(f"\n📊 CREATING ANALYSIS SUMMARY")
print("="*40)

# Save detailed results
results_df = pd.DataFrame(tariff_results)
results_df.to_csv('/home/ubuntu/tariff_analysis_results.csv', index=False)
print(f"✅ Detailed results saved to tariff_analysis_results.csv")

# Summary statistics
print(f"\nSUMMARY STATISTICS:")
print(f"• Plans analyzed: {len(tariff_results)}")
print(f"• Current annual cost: €{current_annual_cost:.0f}")
print(f"• Cheapest plan (current usage): €{cheapest_current:.0f}")
print(f"• Cheapest plan (optimized usage): €{cheapest_optimized:.0f}")
print(f"• Maximum potential savings: €{current_annual_cost - cheapest_optimized:.0f}")
print(f"• Percentage savings potential: {((current_annual_cost - cheapest_optimized) / current_annual_cost * 100):.1f}%")

print(f"\n✅ ANALYSIS COMPLETE!")
print(f"Check the detailed results above and the CSV file for comprehensive tariff comparison.")

