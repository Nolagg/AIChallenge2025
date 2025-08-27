import pandas as pd
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

print("🔍 COMPREHENSIVE TARIFF ANALYSIS FOR IRISH ENERGY PLANS")
print("="*80)

# Read the tariff plans file
try:
    tariff_df = pd.read_excel('/home/ubuntu/upload/TariffPlans.xlsx')
    print(f"✅ Successfully loaded {len(tariff_df)} tariff plans")
    print(f"📊 Columns available: {list(tariff_df.columns)}")
    
    # Display basic info about the dataset
    print(f"\n📈 Data overview:")
    print(f"- Total plans: {len(tariff_df)}")
    print(f"- Unique suppliers: {tariff_df['Supplier'].nunique() if 'Supplier' in tariff_df.columns else 'N/A'}")
    
    # Show first few rows to understand structure
    print(f"\n🔍 Sample data structure:")
    print(tariff_df.head(3).to_string())
    
except Exception as e:
    print(f"❌ Error reading tariff file: {e}")
    exit()

# Your current consumption pattern (from previous analysis)
print(f"\n📊 YOUR CURRENT CONSUMPTION PATTERNS")
print("="*50)

# Hourly consumption (kWh per hour) - from smart meter analysis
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

print(f"Current daily electricity cost: €{current_daily_cost:.3f}")
print(f"Current annual electricity cost: €{current_annual_cost:.2f}")

# Optimized consumption pattern (after implementing recommendations)
print(f"\n⚡ OPTIMIZED CONSUMPTION PATTERN (After Load Shifting)")
print("="*60)

# Apply load shifting recommendations
optimized_consumption = hourly_consumption.copy()

# Shift water heating from peak hours (17-18) to EV hours (2-4)
peak_water_heating = 0.15  # Estimated water heating consumption during peak
optimized_consumption[17] -= peak_water_heating * 0.6  # Reduce peak hour consumption
optimized_consumption[18] -= peak_water_heating * 0.4
optimized_consumption[2] += peak_water_heating * 0.3   # Add to EV hours
optimized_consumption[3] += peak_water_heating * 0.4
optimized_consumption[4] += peak_water_heating * 0.3

# Shift appliances from evening (19-22) to EV hours (2-4)
appliance_load = 0.25  # Estimated appliance consumption
optimized_consumption[20] -= appliance_load * 0.4  # Reduce evening consumption
optimized_consumption[21] -= appliance_load * 0.4
optimized_consumption[22] -= appliance_load * 0.2
optimized_consumption[2] += appliance_load * 0.2   # Add to EV hours
optimized_consumption[3] += appliance_load * 0.4
optimized_consumption[4] += appliance_load * 0.4

# Ensure no negative consumption
for hour in optimized_consumption:
    optimized_consumption[hour] = max(0, optimized_consumption[hour])

print("Consumption changes after optimization:")
for hour in range(24):
    original = hourly_consumption[hour]
    optimized = optimized_consumption[hour]
    change = optimized - original
    if abs(change) > 0.01:
        print(f"Hour {hour:2d}: {original:.3f} → {optimized:.3f} kWh ({change:+.3f})")

def analyze_tariff_plan(tariff_row, consumption_pattern, plan_name=""):
    """Analyze a specific tariff plan against consumption pattern"""
    
    try:
        # Extract rate information from the tariff row
        # Try to identify the rate structure from available columns
        
        # Look for rate columns (common patterns in Irish tariff data)
        rate_columns = [col for col in tariff_row.index if 'rate' in col.lower() or 'cent' in col.lower() or 'price' in col.lower()]
        time_columns = [col for col in tariff_row.index if 'time' in col.lower() or 'hour' in col.lower() or 'period' in col.lower()]
        
        # Check if this is a time-of-use plan or flat rate
        plan_type = "unknown"
        
        # Try to extract rates - this will depend on the actual structure of your file
        # Let's examine the actual columns first
        
        # For now, let's create a generic analysis framework
        # We'll need to see the actual column structure to implement properly
        
        daily_cost = 0
        rate_structure = {}
        
        # This is a placeholder - we'll implement based on actual file structure
        print(f"Analyzing plan: {plan_name}")
        print(f"Available columns: {list(tariff_row.index)}")
        
        return {
            'plan_name': plan_name,
            'daily_cost': daily_cost,
            'annual_cost': daily_cost * 365,
            'rate_structure': rate_structure,
            'plan_type': plan_type
        }
        
    except Exception as e:
        print(f"Error analyzing plan {plan_name}: {e}")
        return None

# Let's first understand the structure of the tariff data
print(f"\n🔍 ANALYZING TARIFF FILE STRUCTURE")
print("="*50)

# Display column names and sample data
print("Available columns:")
for i, col in enumerate(tariff_df.columns):
    print(f"{i+1:2d}. {col}")

print(f"\nSample row data:")
if len(tariff_df) > 0:
    sample_row = tariff_df.iloc[0]
    for col in tariff_df.columns:
        value = sample_row[col]
        if pd.notna(value):
            print(f"{col}: {value}")

# Try to identify rate-related columns
rate_related_columns = []
for col in tariff_df.columns:
    col_lower = str(col).lower()
    if any(keyword in col_lower for keyword in ['rate', 'cent', 'price', 'kwh', 'unit']):
        rate_related_columns.append(col)

print(f"\nRate-related columns identified: {rate_related_columns}")

# Try to identify time-related columns
time_related_columns = []
for col in tariff_df.columns:
    col_lower = str(col).lower()
    if any(keyword in col_lower for keyword in ['time', 'hour', 'period', 'day', 'night', 'peak']):
        time_related_columns.append(col)

print(f"Time-related columns identified: {time_related_columns}")

# Let's look at unique values in key columns to understand the data better
print(f"\n📋 DATA ANALYSIS")
print("="*30)

# Check for supplier information
if 'Supplier' in tariff_df.columns:
    print(f"Unique suppliers ({tariff_df['Supplier'].nunique()}):")
    supplier_counts = tariff_df['Supplier'].value_counts()
    for supplier, count in supplier_counts.head(10).items():
        print(f"  {supplier}: {count} plans")

# Check for plan types
plan_type_columns = [col for col in tariff_df.columns if 'type' in str(col).lower() or 'plan' in str(col).lower()]
if plan_type_columns:
    for col in plan_type_columns[:3]:  # Show first 3 plan type columns
        if tariff_df[col].nunique() < 20:  # Only show if reasonable number of unique values
            print(f"\n{col} distribution:")
            type_counts = tariff_df[col].value_counts()
            for plan_type, count in type_counts.head(10).items():
                print(f"  {plan_type}: {count}")

# Now let's try to extract and analyze specific rate structures
print(f"\n💰 RATE STRUCTURE ANALYSIS")
print("="*40)

def extract_rate_info(row):
    """Extract rate information from a tariff row"""
    rate_info = {}
    
    # Common column patterns in Irish energy tariffs
    column_mappings = {
        'day_rate': ['Day Rate', 'Day', 'Standard Rate', 'Unit Rate Day'],
        'night_rate': ['Night Rate', 'Night', 'Off Peak', 'Unit Rate Night'],
        'peak_rate': ['Peak Rate', 'Peak', 'Peak Period'],
        'standing_charge': ['Standing Charge', 'Daily Charge', 'Fixed Charge']
    }
    
    for rate_type, possible_columns in column_mappings.items():
        for col in possible_columns:
            if col in row.index and pd.notna(row[col]):
                try:
                    # Try to convert to float (handle various formats)
                    value = str(row[col]).replace('€', '').replace('c', '').replace(',', '.')
                    rate_info[rate_type] = float(value)
                    break
                except:
                    continue
    
    return rate_info

# Analyze a few sample plans
print("Sample rate analysis:")
for i in range(min(5, len(tariff_df))):
    row = tariff_df.iloc[i]
    supplier = row.get('Supplier', f'Plan {i+1}')
    plan_name = row.get('Plan Name', row.get('Product Name', 'Unknown Plan'))
    
    print(f"\n{i+1}. {supplier} - {plan_name}")
    
    # Show all numeric columns that might be rates
    numeric_cols = tariff_df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        value = row[col]
        if pd.notna(value) and value > 0 and value < 100:  # Likely a rate in cents
            print(f"   {col}: {value}")

# Let's create a more systematic analysis
print(f"\n🎯 SYSTEMATIC TARIFF COMPARISON")
print("="*50)

def calculate_annual_cost_generic(consumption_pattern, day_rate, night_rate=None, peak_rate=None, standing_charge=0):
    """Calculate annual cost with generic rate structure"""
    
    daily_energy_cost = 0
    
    for hour, consumption in consumption_pattern.items():
        # Default to day rate
        rate = day_rate / 100  # Convert cents to euros
        
        # Apply night rate if available (typically 23:00-07:00)
        if night_rate and hour in [23, 0, 1, 2, 3, 4, 5, 6, 7]:
            rate = night_rate / 100
        
        # Apply peak rate if available (typically 17:00-19:00)
        if peak_rate and hour in [17, 18, 19]:
            rate = peak_rate / 100
        
        daily_energy_cost += consumption * rate
    
    # Add standing charge (convert from daily to annual if needed)
    daily_standing_charge = standing_charge / 100 if standing_charge < 10 else standing_charge / 365 / 100
    
    annual_cost = (daily_energy_cost + daily_standing_charge) * 365
    
    return {
        'daily_energy_cost': daily_energy_cost,
        'daily_standing_charge': daily_standing_charge,
        'daily_total_cost': daily_energy_cost + daily_standing_charge,
        'annual_cost': annual_cost
    }

# Try to analyze plans systematically
tariff_analysis_results = []

# Look for the most common rate column patterns
potential_rate_columns = []
for col in tariff_df.columns:
    col_str = str(col).lower()
    if any(keyword in col_str for keyword in ['cent', 'rate', 'kwh']) and tariff_df[col].dtype in ['float64', 'int64']:
        potential_rate_columns.append(col)

print(f"Potential rate columns found: {potential_rate_columns}")

# If we have rate columns, let's analyze them
if potential_rate_columns:
    print(f"\nAnalyzing plans with identified rate columns...")
    
    for i, row in tariff_df.head(20).iterrows():  # Analyze first 20 plans
        try:
            supplier = str(row.get('Supplier', 'Unknown'))
            plan_name = str(row.get('Plan Name', row.get('Product Name', f'Plan {i}')))
            
            # Try to extract rates
            rates = {}
            for col in potential_rate_columns:
                if pd.notna(row[col]) and row[col] > 0:
                    rates[col] = row[col]
            
            if rates:
                # Use the first rate as day rate, try to identify others
                day_rate = list(rates.values())[0]
                night_rate = None
                peak_rate = None
                standing_charge = 0
                
                # Try to identify specific rate types
                for col, value in rates.items():
                    col_lower = str(col).lower()
                    if 'night' in col_lower or 'off' in col_lower:
                        night_rate = value
                    elif 'peak' in col_lower:
                        peak_rate = value
                    elif 'standing' in col_lower or 'daily' in col_lower or 'fixed' in col_lower:
                        standing_charge = value
                
                # Calculate costs for current and optimized consumption
                current_cost = calculate_annual_cost_generic(hourly_consumption, day_rate, night_rate, peak_rate, standing_charge)
                optimized_cost = calculate_annual_cost_generic(optimized_consumption, day_rate, night_rate, peak_rate, standing_charge)
                
                tariff_analysis_results.append({
                    'supplier': supplier,
                    'plan_name': plan_name,
                    'day_rate': day_rate,
                    'night_rate': night_rate,
                    'peak_rate': peak_rate,
                    'standing_charge': standing_charge,
                    'current_annual_cost': current_cost['annual_cost'],
                    'optimized_annual_cost': optimized_cost['annual_cost'],
                    'savings_from_optimization': current_cost['annual_cost'] - optimized_cost['annual_cost'],
                    'vs_current_plan': current_cost['annual_cost'] - current_annual_cost
                })
                
        except Exception as e:
            continue

# Display results
if tariff_analysis_results:
    print(f"\n📊 TARIFF COMPARISON RESULTS")
    print("="*60)
    
    # Sort by current annual cost
    tariff_analysis_results.sort(key=lambda x: x['current_annual_cost'])
    
    print(f"{'Rank':<4} {'Supplier':<15} {'Plan':<25} {'Current Cost':<12} {'Optimized Cost':<14} {'Savings':<10} {'vs Current':<12}")
    print("-" * 100)
    
    for i, result in enumerate(tariff_analysis_results[:15], 1):
        supplier = result['supplier'][:14]
        plan = result['plan_name'][:24]
        current = result['current_annual_cost']
        optimized = result['optimized_annual_cost']
        savings = result['savings_from_optimization']
        vs_current = result['vs_current_plan']
        
        print(f"{i:<4} {supplier:<15} {plan:<25} €{current:<11.2f} €{optimized:<13.2f} €{savings:<9.2f} €{vs_current:<11.2f}")
    
    # Find the best options
    best_current = min(tariff_analysis_results, key=lambda x: x['current_annual_cost'])
    best_optimized = min(tariff_analysis_results, key=lambda x: x['optimized_annual_cost'])
    
    print(f"\n🏆 BEST TARIFF RECOMMENDATIONS")
    print("="*50)
    
    print(f"Best for CURRENT usage pattern:")
    print(f"  {best_current['supplier']} - {best_current['plan_name']}")
    print(f"  Annual cost: €{best_current['current_annual_cost']:.2f}")
    print(f"  Savings vs your current plan: €{-best_current['vs_current']:.2f}")
    
    print(f"\nBest for OPTIMIZED usage pattern:")
    print(f"  {best_optimized['supplier']} - {best_optimized['plan_name']}")
    print(f"  Annual cost: €{best_optimized['optimized_annual_cost']:.2f}")
    print(f"  Total savings (plan + optimization): €{current_annual_cost - best_optimized['optimized_annual_cost']:.2f}")
    
    # Check if your current plan is still competitive
    your_current_rank = None
    for i, result in enumerate(tariff_analysis_results, 1):
        if abs(result['vs_current']) < 10:  # If very close to current cost, might be current plan
            your_current_rank = i
            break
    
    if your_current_rank:
        print(f"\n📈 Your current plan ranks #{your_current_rank} out of {len(tariff_analysis_results)} analyzed plans")
    
    print(f"\n💡 KEY INSIGHTS:")
    print(f"- Cheapest plan saves €{-min(r['vs_current'] for r in tariff_analysis_results):.2f}/year vs current")
    print(f"- Load shifting optimization saves €{max(r['savings_from_optimization'] for r in tariff_analysis_results):.2f}/year additional")
    print(f"- Combined strategy could save €{current_annual_cost - min(r['optimized_annual_cost'] for r in tariff_analysis_results):.2f}/year total")

else:
    print("❌ Could not analyze tariff plans - need to examine file structure more carefully")
    print("\nLet's examine the raw data structure:")
    
    # Show detailed structure
    print(f"\nDetailed column analysis:")
    for col in tariff_df.columns:
        dtype = tariff_df[col].dtype
        non_null = tariff_df[col].count()
        unique_vals = tariff_df[col].nunique()
        
        print(f"{col:<30} | Type: {dtype:<10} | Non-null: {non_null:<5} | Unique: {unique_vals:<5}")
        
        # Show sample values for key columns
        if non_null > 0 and unique_vals < 50:
            sample_vals = tariff_df[col].dropna().unique()[:5]
            print(f"                              Sample values: {sample_vals}")

print(f"\n✅ Analysis complete! Check the results above for tariff recommendations.")

