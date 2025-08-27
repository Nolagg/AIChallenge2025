import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the analysis results
results_df = pd.read_csv('/home/ubuntu/tariff_analysis_results.csv')

# Set up the plotting style
plt.style.use('default')
sns.set_palette("husl")

# Create comprehensive visualization
fig, axes = plt.subplots(2, 2, figsize=(20, 16))

# 1. Top 20 Plans Comparison
ax1 = axes[0, 0]
top_20 = results_df.head(20)

x_pos = np.arange(len(top_20))
width = 0.35

bars1 = ax1.bar(x_pos - width/2, top_20['current_annual_cost'], width, 
               label='Current Usage', alpha=0.8, color='#ff7f0e')
bars2 = ax1.bar(x_pos + width/2, top_20['optimized_annual_cost'], width,
               label='Optimized Usage', alpha=0.8, color='#2ca02c')

# Add current plan line
current_cost = 676.41
ax1.axhline(y=current_cost, color='red', linestyle='--', linewidth=2, 
           label=f'Your Current Plan (€{current_cost:.0f})')

ax1.set_xlabel('Tariff Plans (Ranked by Optimized Cost)')
ax1.set_ylabel('Annual Cost (€)')
ax1.set_title('Top 20 Tariff Plans Comparison')
ax1.set_xticks(x_pos)
ax1.set_xticklabels([f"{row['supplier'][:8]}\n{row['plan_name'][:15]}" 
                    for _, row in top_20.iterrows()], rotation=45, ha='right')
ax1.legend()
ax1.grid(True, alpha=0.3)

# 2. Savings Potential by Plan Type
ax2 = axes[0, 1]
type_analysis = results_df.groupby('plan_type').agg({
    'current_annual_cost': 'mean',
    'optimized_annual_cost': 'mean',
    'optimization_savings': 'mean',
    'vs_current_plan': 'mean'
}).round(0)

# Filter out plan types with too few samples
type_analysis = type_analysis[results_df['plan_type'].value_counts() >= 5]

plan_types = type_analysis.index
x_pos = np.arange(len(plan_types))

bars1 = ax2.bar(x_pos - width/2, type_analysis['current_annual_cost'], width,
               label='Current Usage', alpha=0.8, color='#ff7f0e')
bars2 = ax2.bar(x_pos + width/2, type_analysis['optimized_annual_cost'], width,
               label='Optimized Usage', alpha=0.8, color='#2ca02c')

ax2.axhline(y=current_cost, color='red', linestyle='--', linewidth=2,
           label=f'Your Current Plan (€{current_cost:.0f})')

ax2.set_xlabel('Plan Type')
ax2.set_ylabel('Average Annual Cost (€)')
ax2.set_title('Average Cost by Plan Type')
ax2.set_xticks(x_pos)
ax2.set_xticklabels(plan_types)
ax2.legend()
ax2.grid(True, alpha=0.3)

# 3. Optimization Savings Distribution
ax3 = axes[1, 0]
ax3.hist(results_df['optimization_savings'], bins=30, alpha=0.7, color='#2ca02c', edgecolor='black')
ax3.axvline(x=results_df['optimization_savings'].mean(), color='red', linestyle='--', 
           linewidth=2, label=f'Average: €{results_df["optimization_savings"].mean():.0f}')
ax3.axvline(x=results_df['optimization_savings'].max(), color='orange', linestyle='--',
           linewidth=2, label=f'Maximum: €{results_df["optimization_savings"].max():.0f}')

ax3.set_xlabel('Optimization Savings (€/year)')
ax3.set_ylabel('Number of Plans')
ax3.set_title('Distribution of Load Shifting Savings Potential')
ax3.legend()
ax3.grid(True, alpha=0.3)

# 4. Supplier Comparison
ax4 = axes[1, 1]
supplier_analysis = results_df.groupby('supplier').agg({
    'optimized_annual_cost': ['mean', 'min', 'count']
}).round(0)

# Flatten column names
supplier_analysis.columns = ['avg_cost', 'min_cost', 'plan_count']
supplier_analysis = supplier_analysis[supplier_analysis['plan_count'] >= 3]  # At least 3 plans
supplier_analysis = supplier_analysis.sort_values('min_cost')

suppliers = supplier_analysis.index
x_pos = np.arange(len(suppliers))

bars = ax4.bar(x_pos, supplier_analysis['min_cost'], alpha=0.8, color='#1f77b4')
ax4.scatter(x_pos, supplier_analysis['avg_cost'], color='red', s=50, 
           label='Average Cost', zorder=5)

ax4.axhline(y=current_cost, color='red', linestyle='--', linewidth=2,
           label=f'Your Current Plan (€{current_cost:.0f})')

ax4.set_xlabel('Supplier')
ax4.set_ylabel('Annual Cost (€)')
ax4.set_title('Best Plan by Supplier (Optimized Usage)')
ax4.set_xticks(x_pos)
ax4.set_xticklabels(suppliers, rotation=45, ha='right')
ax4.legend()
ax4.grid(True, alpha=0.3)

# Add plan count annotations
for i, (supplier, data) in enumerate(supplier_analysis.iterrows()):
    ax4.annotate(f'{int(data["plan_count"])} plans', 
                xy=(i, data['min_cost']), 
                xytext=(0, 10), textcoords='offset points',
                ha='center', fontsize=8)

plt.tight_layout()
plt.savefig('/home/ubuntu/tariff_analysis_visualization.png', dpi=300, bbox_inches='tight')
plt.close()

# Create a detailed comparison chart for top 10 plans
fig, ax = plt.subplots(1, 1, figsize=(16, 10))

top_10 = results_df.head(10)
y_pos = np.arange(len(top_10))

# Create horizontal bar chart
current_bars = ax.barh(y_pos - 0.2, top_10['current_annual_cost'], 0.4, 
                      label='Current Usage Pattern', alpha=0.8, color='#ff7f0e')
optimized_bars = ax.barh(y_pos + 0.2, top_10['optimized_annual_cost'], 0.4,
                        label='Optimized Usage Pattern', alpha=0.8, color='#2ca02c')

# Add current plan reference line
ax.axvline(x=current_cost, color='red', linestyle='--', linewidth=3,
          label=f'Your Current Plan (€{current_cost:.0f})')

# Customize the chart
ax.set_yticks(y_pos)
ax.set_yticklabels([f"{row['supplier']}\n{row['plan_name'][:30]}" 
                   for _, row in top_10.iterrows()])
ax.set_xlabel('Annual Cost (€)')
ax.set_title('Top 10 Tariff Plans - Detailed Comparison', fontsize=16, fontweight='bold')
ax.legend(loc='lower right')
ax.grid(True, alpha=0.3, axis='x')

# Add savings annotations
for i, (_, row) in enumerate(top_10.iterrows()):
    savings = current_cost - row['optimized_annual_cost']
    ax.annotate(f'Save €{savings:.0f}', 
               xy=(row['optimized_annual_cost'], i + 0.2),
               xytext=(10, 0), textcoords='offset points',
               va='center', fontweight='bold', color='green')

plt.tight_layout()
plt.savefig('/home/ubuntu/top_10_tariff_comparison.png', dpi=300, bbox_inches='tight')
plt.close()

# Create EV rate analysis chart
ev_plans = results_df[results_df['has_ev_rate'] == True].head(15)

if len(ev_plans) > 0:
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    
    x_pos = np.arange(len(ev_plans))
    
    bars = ax.bar(x_pos, ev_plans['optimization_savings'], alpha=0.8, color='#9467bd')
    
    ax.set_xlabel('EV Rate Plans')
    ax.set_ylabel('Load Shifting Savings (€/year)')
    ax.set_title('Load Shifting Savings Potential - EV Rate Plans', fontsize=14, fontweight='bold')
    ax.set_xticks(x_pos)
    ax.set_xticklabels([f"{row['supplier'][:10]}\n{row['plan_name'][:20]}" 
                       for _, row in ev_plans.iterrows()], rotation=45, ha='right')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for i, bar in enumerate(bars):
        height = bar.get_height()
        ax.annotate(f'€{height:.0f}',
                   xy=(bar.get_x() + bar.get_width() / 2, height),
                   xytext=(0, 3), textcoords="offset points",
                   ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/ev_rate_plans_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

print("✅ Visualizations created:")
print("- tariff_analysis_visualization.png (comprehensive overview)")
print("- top_10_tariff_comparison.png (detailed top 10 comparison)")
print("- ev_rate_plans_analysis.png (EV rate plans analysis)")

# Create summary statistics
print(f"\n📊 FINAL SUMMARY STATISTICS")
print("="*50)

best_plan = results_df.iloc[0]
print(f"BEST TARIFF PLAN:")
print(f"  Supplier: {best_plan['supplier']}")
print(f"  Plan: {best_plan['plan_name']}")
print(f"  Type: {best_plan['plan_type']}")
print(f"  Current usage cost: €{best_plan['current_annual_cost']:.0f}")
print(f"  Optimized usage cost: €{best_plan['optimized_annual_cost']:.0f}")
print(f"  Total savings vs current plan: €{676.41 - best_plan['optimized_annual_cost']:.0f}")

print(f"\nCOMPARISON WITH CURRENT PLAN:")
print(f"  Your current annual cost: €676")
print(f"  Best available plan: €{best_plan['optimized_annual_cost']:.0f}")
print(f"  Potential savings: €{676.41 - best_plan['optimized_annual_cost']:.0f} ({((676.41 - best_plan['optimized_annual_cost'])/676.41*100):.1f}%)")

print(f"\nLOAD SHIFTING IMPACT:")
max_optimization = results_df['optimization_savings'].max()
print(f"  Maximum optimization savings: €{max_optimization:.0f}")
print(f"  Plans with EV rates: {len(results_df[results_df['has_ev_rate'] == True])}")
print(f"  Average optimization savings: €{results_df['optimization_savings'].mean():.0f}")

print(f"\nRECOMMENDATION:")
plan_switching_savings = 676.41 - best_plan['current_annual_cost']
optimization_savings = best_plan['optimization_savings']

if plan_switching_savings > optimization_savings:
    print(f"  1. PRIORITY: Switch to {best_plan['supplier']} (€{plan_switching_savings:.0f} savings)")
    print(f"  2. SECONDARY: Implement load shifting (€{optimization_savings:.0f} additional)")
else:
    print(f"  1. PRIORITY: Implement load shifting (€{optimization_savings:.0f} savings)")
    print(f"  2. SECONDARY: Switch to {best_plan['supplier']} (€{plan_switching_savings:.0f} additional)")

print(f"  3. TOTAL POTENTIAL: €{676.41 - best_plan['optimized_annual_cost']:.0f}/year combined")

