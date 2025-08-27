import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

# Set up the plotting style
plt.style.use('default')
plt.rcParams['font.family'] = 'Arial'
plt.rcParams['font.size'] = 10

def create_landing_page_mockup():
    """Create landing page UI mockup"""
    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Header
    header = Rectangle((0, 11), 16, 1, facecolor='#f8f9fa', edgecolor='#e9ecef', linewidth=1)
    ax.add_patch(header)
    ax.text(1, 11.5, '🏠 EnergyOptimize Ireland', fontsize=14, fontweight='bold', color='#22c55e')
    ax.text(14, 11.5, 'Demo  About  Contact', fontsize=10, ha='right')
    
    # Hero section
    hero = Rectangle((0, 6), 16, 5, facecolor='#f0fdf4', edgecolor='#e9ecef', linewidth=1)
    ax.add_patch(hero)
    
    # Main title
    ax.text(8, 9.5, '🏠 EnergyOptimize Ireland', fontsize=24, fontweight='bold', ha='center', color='#1f2937')
    ax.text(8, 9, 'Reduce Your Electricity Bills by', fontsize=16, ha='center', color='#4b5563')
    ax.text(8, 8.5, '€1,000-3,000 Annually', fontsize=20, fontweight='bold', ha='center', color='#22c55e')
    ax.text(8, 8, 'AI-Powered Energy Optimization for Irish Households', fontsize=14, ha='center', color='#6b7280')
    
    # CTA buttons
    upload_btn = FancyBboxPatch((5.5, 7.2), 2.5, 0.5, boxstyle="round,pad=0.05", 
                               facecolor='#22c55e', edgecolor='#16a34a', linewidth=2)
    ax.add_patch(upload_btn)
    ax.text(6.75, 7.45, '📤 Upload Smart Meter Data', fontsize=10, ha='center', color='white', fontweight='bold')
    
    demo_btn = FancyBboxPatch((8.5, 7.2), 2, 0.5, boxstyle="round,pad=0.05", 
                             facecolor='white', edgecolor='#22c55e', linewidth=2)
    ax.add_patch(demo_btn)
    ax.text(9.5, 7.45, '🎯 See Demo Analysis', fontsize=10, ha='center', color='#22c55e', fontweight='bold')
    
    # Value proposition cards
    card_positions = [(3, 4.5), (8, 4.5), (13, 4.5)]
    card_icons = ['💰', '🌱', '⚡']
    card_titles = ['Save Money', 'Go Green', 'Easy Setup']
    card_descriptions = ['€2,000/year\naverage', '1+ tonne CO₂\nreduction', '5 minutes\nto start']
    
    for i, (x, y) in enumerate(card_positions):
        card = FancyBboxPatch((x-1.5, y-1.5), 3, 2.5, boxstyle="round,pad=0.1", 
                             facecolor='white', edgecolor='#e5e7eb', linewidth=1)
        ax.add_patch(card)
        ax.text(x, y+0.7, card_icons[i], fontsize=24, ha='center')
        ax.text(x, y+0.2, card_titles[i], fontsize=12, fontweight='bold', ha='center')
        ax.text(x, y-0.5, card_descriptions[i], fontsize=10, ha='center', color='#6b7280')
    
    # Testimonial
    testimonial = FancyBboxPatch((2, 2.5), 12, 1, boxstyle="round,pad=0.1", 
                                facecolor='#fef3c7', edgecolor='#f59e0b', linewidth=1)
    ax.add_patch(testimonial)
    ax.text(8, 3, '"Saved €2,332 in my first year!" - Dublin Homeowner', 
           fontsize=14, ha='center', style='italic', color='#92400e')
    
    # Footer
    footer = Rectangle((0, 0), 16, 1.5, facecolor='#1f2937', edgecolor='none')
    ax.add_patch(footer)
    ax.text(8, 0.75, 'EnergyOptimize Ireland - Powering Ireland\'s Energy Transition', 
           fontsize=12, ha='center', color='white')
    
    plt.title('Landing Page Mockup - EnergyOptimize Ireland', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('/home/ubuntu/landing_page_mockup.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

def create_upload_flow_mockup():
    """Create upload flow UI mockup"""
    fig, axes = plt.subplots(2, 2, figsize=(20, 16))
    
    # Step 1: File Upload
    ax1 = axes[0, 0]
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')
    
    # Header
    header1 = Rectangle((0, 9), 10, 1, facecolor='#f8f9fa', edgecolor='#e9ecef', linewidth=1)
    ax1.add_patch(header1)
    ax1.text(0.5, 9.5, '← Back to Home', fontsize=10, color='#6b7280')
    ax1.text(9.5, 9.5, 'Step 1 of 3: Upload Data', fontsize=10, ha='right', fontweight='bold')
    
    # Upload area
    ax1.text(5, 8, 'Upload Your Smart Meter Data', fontsize=14, fontweight='bold', ha='center')
    
    upload_area = FancyBboxPatch((1, 4), 8, 3, boxstyle="round,pad=0.1", 
                                facecolor='#f9fafb', edgecolor='#d1d5db', linewidth=2, linestyle='--')
    ax1.add_patch(upload_area)
    
    ax1.text(5, 6, '📁', fontsize=36, ha='center')
    ax1.text(5, 5.2, 'Drag & drop your CSV file here', fontsize=12, ha='center', fontweight='bold')
    ax1.text(5, 4.8, 'or click to browse', fontsize=10, ha='center', color='#6b7280')
    ax1.text(5, 4.2, '✅ CSV format    ✅ Max 10MB    ✅ ESB Networks supported', 
            fontsize=9, ha='center', color='#059669')
    
    # Security note
    ax1.text(5, 3, '🔒 Your data is encrypted and never shared', fontsize=10, ha='center', color='#6b7280')
    ax1.text(5, 2.5, '📊 Minimum 3 months of data recommended', fontsize=10, ha='center', color='#6b7280')
    
    # Continue button
    continue_btn1 = FancyBboxPatch((4, 1), 2, 0.5, boxstyle="round,pad=0.05", 
                                  facecolor='#22c55e', edgecolor='#16a34a', linewidth=1)
    ax1.add_patch(continue_btn1)
    ax1.text(5, 1.25, 'Continue →', fontsize=10, ha='center', color='white', fontweight='bold')
    
    ax1.set_title('Step 1: File Upload', fontsize=14, fontweight='bold')
    
    # Step 2: Rate Plan Input
    ax2 = axes[0, 1]
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    
    # Header
    header2 = Rectangle((0, 9), 10, 1, facecolor='#f8f9fa', edgecolor='#e9ecef', linewidth=1)
    ax2.add_patch(header2)
    ax2.text(0.5, 9.5, '← Back', fontsize=10, color='#6b7280')
    ax2.text(9.5, 9.5, 'Step 2 of 3: Rate Plan', fontsize=10, ha='right', fontweight='bold')
    
    ax2.text(5, 8, 'Enter Your Electricity Rate Plan', fontsize=14, fontweight='bold', ha='center')
    
    # Rate type dropdown
    ax2.text(1, 7.5, 'Rate Type:', fontsize=10, fontweight='bold')
    dropdown = Rectangle((3, 7.3), 3, 0.4, facecolor='white', edgecolor='#d1d5db', linewidth=1)
    ax2.add_patch(dropdown)
    ax2.text(3.2, 7.5, 'Time-of-Use ▼', fontsize=10)
    
    # Rate table
    table_bg = Rectangle((1, 3.5), 8, 3.5, facecolor='white', edgecolor='#e5e7eb', linewidth=1)
    ax2.add_patch(table_bg)
    
    # Table headers
    ax2.text(1.5, 6.7, 'Period', fontsize=10, fontweight='bold')
    ax2.text(3.5, 6.7, 'Time', fontsize=10, fontweight='bold')
    ax2.text(6.5, 6.7, 'Rate (cents/kWh)', fontsize=10, fontweight='bold')
    ax2.text(8.5, 6.7, 'Actions', fontsize=10, fontweight='bold')
    
    # Table rows
    rows = [
        ('Peak', '5pm - 7pm', '46.73'),
        ('Day', '8am-5pm / 7pm-11pm', '33.51'),
        ('Night', '11pm-2am / 5am-8am', '25.27'),
        ('EV', '2am - 5am', '8.54')
    ]
    
    for i, (period, time, rate) in enumerate(rows):
        y_pos = 6.2 - i * 0.4
        ax2.text(1.5, y_pos, period, fontsize=9)
        ax2.text(3.5, y_pos, time, fontsize=9)
        ax2.text(6.5, y_pos, rate, fontsize=9)
        ax2.text(8.5, y_pos, '🗑️', fontsize=9)
    
    # Add period button
    add_btn = FancyBboxPatch((1, 3.8), 2.5, 0.3, boxstyle="round,pad=0.02", 
                            facecolor='#f3f4f6', edgecolor='#d1d5db', linewidth=1)
    ax2.add_patch(add_btn)
    ax2.text(2.25, 3.95, '+ Add Custom Period', fontsize=9, ha='center', color='#374151')
    
    # Navigation buttons
    back_btn2 = FancyBboxPatch((2, 1), 1.5, 0.4, boxstyle="round,pad=0.02", 
                              facecolor='#f3f4f6', edgecolor='#d1d5db', linewidth=1)
    ax2.add_patch(back_btn2)
    ax2.text(2.75, 1.2, '← Back', fontsize=9, ha='center')
    
    continue_btn2 = FancyBboxPatch((6.5, 1), 1.5, 0.4, boxstyle="round,pad=0.02", 
                                  facecolor='#22c55e', edgecolor='#16a34a', linewidth=1)
    ax2.add_patch(continue_btn2)
    ax2.text(7.25, 1.2, 'Continue →', fontsize=9, ha='center', color='white', fontweight='bold')
    
    ax2.set_title('Step 2: Rate Plan Input', fontsize=14, fontweight='bold')
    
    # Step 3: Processing
    ax3 = axes[1, 0]
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    ax3.axis('off')
    
    # Header
    header3 = Rectangle((0, 9), 10, 1, facecolor='#f8f9fa', edgecolor='#e9ecef', linewidth=1)
    ax3.add_patch(header3)
    ax3.text(5, 9.5, 'Step 3 of 3: Analysis', fontsize=10, ha='center', fontweight='bold')
    
    ax3.text(5, 8, '🔄 Analyzing Your Energy Data', fontsize=16, fontweight='bold', ha='center')
    
    # Progress bar
    progress_bg = Rectangle((2, 7), 6, 0.3, facecolor='#e5e7eb', edgecolor='none')
    ax3.add_patch(progress_bg)
    progress_fill = Rectangle((2, 7), 4.5, 0.3, facecolor='#22c55e', edgecolor='none')
    ax3.add_patch(progress_fill)
    ax3.text(8.5, 7.15, '75%', fontsize=10, fontweight='bold')
    
    # Processing steps
    steps = [
        ('✅', 'Processing smart meter data (2.1M records)'),
        ('✅', 'Analyzing consumption patterns'),
        ('✅', 'Calculating rate optimization opportunities'),
        ('🔄', 'Generating personalized recommendations...'),
        ('⏳', 'Creating sustainability analysis...'),
        ('⏳', 'Compiling comprehensive report...')
    ]
    
    for i, (icon, text) in enumerate(steps):
        y_pos = 6 - i * 0.4
        ax3.text(2, y_pos, f'{icon} {text}', fontsize=10)
    
    ax3.text(5, 3, 'This usually takes 30-60 seconds', fontsize=12, ha='center', color='#6b7280')
    
    # Fun fact
    fact_bg = FancyBboxPatch((1.5, 1.5), 7, 1, boxstyle="round,pad=0.1", 
                            facecolor='#fef3c7', edgecolor='#f59e0b', linewidth=1)
    ax3.add_patch(fact_bg)
    ax3.text(5, 2.2, '💡 Did you know? The average Irish household can save', fontsize=10, ha='center')
    ax3.text(5, 1.8, '€1,800 annually through smart load shifting!', fontsize=10, ha='center', fontweight='bold')
    
    ax3.set_title('Step 3: Analysis Processing', fontsize=14, fontweight='bold')
    
    # Results Dashboard Preview
    ax4 = axes[1, 1]
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 10)
    ax4.axis('off')
    
    # Header
    header4 = Rectangle((0, 9), 10, 1, facecolor='#1f2937', edgecolor='none')
    ax4.add_patch(header4)
    ax4.text(1, 9.5, '🏠 EnergyOptimize', fontsize=10, color='white', fontweight='bold')
    ax4.text(9, 9.5, '👤 Account', fontsize=10, color='white', ha='right')
    
    ax4.text(5, 8.2, 'Your Energy Optimization Report', fontsize=14, fontweight='bold', ha='center')
    ax4.text(5, 7.8, 'Generated: 25 Aug 2025', fontsize=10, ha='center', color='#6b7280')
    
    # Metrics cards
    metrics = [
        ('💰', '€2,332', 'Annual Savings'),
        ('🌱', '1.4t', 'CO₂ Reduction'),
        ('⚡', '15.5', 'Peak Reduction\nkWh/day'),
        ('📊', '8.7', 'Optimization\nScore')
    ]
    
    card_width = 2
    start_x = 1
    for i, (icon, value, label) in enumerate(metrics):
        x_pos = start_x + i * 2
        card = FancyBboxPatch((x_pos, 5.5), card_width-0.2, 1.5, boxstyle="round,pad=0.05", 
                             facecolor='white', edgecolor='#e5e7eb', linewidth=1)
        ax4.add_patch(card)
        ax4.text(x_pos + card_width/2 - 0.1, 6.7, icon, fontsize=16, ha='center')
        ax4.text(x_pos + card_width/2 - 0.1, 6.3, value, fontsize=12, fontweight='bold', ha='center')
        ax4.text(x_pos + card_width/2 - 0.1, 5.9, label, fontsize=8, ha='center', color='#6b7280')
    
    # Action buttons
    buttons = ['📄 Download Report', '📤 Share Results', '🔧 Get Help']
    for i, btn_text in enumerate(buttons):
        x_pos = 1 + i * 2.5
        btn = FancyBboxPatch((x_pos, 4.5), 2.3, 0.4, boxstyle="round,pad=0.02", 
                            facecolor='#22c55e' if i == 0 else '#f3f4f6', 
                            edgecolor='#16a34a' if i == 0 else '#d1d5db', linewidth=1)
        ax4.add_patch(btn)
        ax4.text(x_pos + 1.15, 4.7, btn_text, fontsize=8, ha='center', 
                color='white' if i == 0 else '#374151', fontweight='bold')
    
    # Charts preview
    chart1 = Rectangle((1, 2), 3.5, 2, facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
    ax4.add_patch(chart1)
    ax4.text(2.75, 3.5, 'Savings Breakdown', fontsize=10, fontweight='bold', ha='center')
    ax4.text(2.75, 2.5, '📊 Chart Preview', fontsize=12, ha='center', color='#6b7280')
    
    chart2 = Rectangle((5.5, 2), 3.5, 2, facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
    ax4.add_patch(chart2)
    ax4.text(7.25, 3.5, 'Environmental Impact', fontsize=10, fontweight='bold', ha='center')
    ax4.text(7.25, 2.5, '🌱 Impact Metrics', fontsize=12, ha='center', color='#6b7280')
    
    ax4.set_title('Results Dashboard Preview', fontsize=14, fontweight='bold')
    
    plt.suptitle('Upload Flow & Results - EnergyOptimize Ireland', fontsize=18, fontweight='bold', y=0.95)
    plt.tight_layout()
    plt.savefig('/home/ubuntu/upload_flow_mockup.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

def create_report_generation_mockup():
    """Create report generation interface mockup"""
    fig, ax = plt.subplots(1, 1, figsize=(16, 12))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12)
    ax.axis('off')
    
    # Header
    header = Rectangle((0, 11), 16, 1, facecolor='#1f2937', edgecolor='none')
    ax.add_patch(header)
    ax.text(1, 11.5, '🏠 EnergyOptimize Ireland', fontsize=14, color='white', fontweight='bold')
    ax.text(15, 11.5, 'Dashboard | Reports | Settings', fontsize=10, color='white', ha='right')
    
    # Main title
    ax.text(8, 10, 'Generate Custom Report', fontsize=20, fontweight='bold', ha='center')
    
    # Report type selection
    ax.text(2, 9, 'Report Type:', fontsize=12, fontweight='bold')
    dropdown = Rectangle((4, 8.7), 4, 0.5, facecolor='white', edgecolor='#d1d5db', linewidth=1)
    ax.add_patch(dropdown)
    ax.text(4.2, 8.95, 'Comprehensive Analysis ▼', fontsize=11)
    
    # Report sections checklist
    sections_bg = Rectangle((2, 5.5), 6, 2.8, facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
    ax.add_patch(sections_bg)
    ax.text(2.2, 8, 'Report Sections:', fontsize=11, fontweight='bold')
    
    sections = [
        '✅ Executive Summary',
        '✅ Detailed Savings Analysis', 
        '✅ Implementation Roadmap',
        '✅ Sustainability Benefits',
        '✅ Product Recommendations',
        '✅ Technical Appendix'
    ]
    
    for i, section in enumerate(sections):
        ax.text(2.4, 7.5 - i*0.3, section, fontsize=10, color='#059669')
    
    # Customization options
    custom_bg = Rectangle((9, 5.5), 6, 2.8, facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
    ax.add_patch(custom_bg)
    ax.text(9.2, 8, 'Customization Options:', fontsize=11, fontweight='bold')
    
    options = [
        'Target Audience: Homeowner ▼',
        'Detail Level: Detailed ▼',
        'Focus Area: Cost Savings ▼',
        'Include Charts: ✅ Include Visualizations',
        'Format: 📄 PDF  📊 Interactive Web  📧 Email'
    ]
    
    for i, option in enumerate(options):
        ax.text(9.4, 7.5 - i*0.3, option, fontsize=10)
    
    # AI Generation status
    ai_bg = Rectangle((2, 2.5), 12, 2.5, facecolor='#fef3c7', edgecolor='#f59e0b', linewidth=2)
    ax.add_patch(ai_bg)
    ax.text(8, 4.7, '🤖 AI Report Generation:', fontsize=14, fontweight='bold', ha='center')
    
    # Progress indicators
    progress_items = [
        ('🔄', 'Analyzing your data patterns...'),
        ('🔄', 'Generating personalized insights...'),
        ('🔄', 'Creating implementation recommendations...'),
        ('⏳', 'Compiling final report... (Est. 45 seconds)')
    ]
    
    for i, (icon, text) in enumerate(progress_items):
        ax.text(2.5, 4.2 - i*0.3, f'{icon} {text}', fontsize=11)
    
    # Action buttons
    cancel_btn = FancyBboxPatch((4, 1), 2, 0.6, boxstyle="round,pad=0.05", 
                               facecolor='#f3f4f6', edgecolor='#d1d5db', linewidth=1)
    ax.add_patch(cancel_btn)
    ax.text(5, 1.3, '🚫 Cancel', fontsize=12, ha='center', color='#374151', fontweight='bold')
    
    generate_btn = FancyBboxPatch((10, 1), 2.5, 0.6, boxstyle="round,pad=0.05", 
                                 facecolor='#22c55e', edgecolor='#16a34a', linewidth=2)
    ax.add_patch(generate_btn)
    ax.text(11.25, 1.3, '📄 Generate Report', fontsize=12, ha='center', color='white', fontweight='bold')
    
    plt.title('Report Generation Interface - EnergyOptimize Ireland', fontsize=16, fontweight='bold', pad=20)
    plt.tight_layout()
    plt.savefig('/home/ubuntu/report_generation_mockup.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

def create_mobile_mockup():
    """Create mobile interface mockup"""
    fig, axes = plt.subplots(1, 3, figsize=(18, 12))
    
    for ax in axes:
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        # Phone frame
        phone_frame = FancyBboxPatch((0.5, 0.5), 5, 9, boxstyle="round,pad=0.1", 
                                    facecolor='white', edgecolor='#374151', linewidth=3)
        ax.add_patch(phone_frame)
    
    # Mobile Landing Page
    ax1 = axes[0]
    
    # Header
    header_mobile = Rectangle((0.7, 8.5), 4.6, 0.8, facecolor='#22c55e', edgecolor='none')
    ax1.add_patch(header_mobile)
    ax1.text(3, 8.9, '🏠 EnergyOptimize', fontsize=12, ha='center', color='white', fontweight='bold')
    
    # Hero content
    ax1.text(3, 8, 'Reduce Your Bills by', fontsize=11, ha='center', fontweight='bold')
    ax1.text(3, 7.6, '€1,000-3,000', fontsize=16, ha='center', color='#22c55e', fontweight='bold')
    ax1.text(3, 7.2, 'Annually', fontsize=11, ha='center')
    
    # Upload button
    upload_btn_mobile = FancyBboxPatch((1, 6.5), 4, 0.6, boxstyle="round,pad=0.05", 
                                      facecolor='#22c55e', edgecolor='#16a34a', linewidth=1)
    ax1.add_patch(upload_btn_mobile)
    ax1.text(3, 6.8, '📤 Upload Data', fontsize=11, ha='center', color='white', fontweight='bold')
    
    # Benefits
    benefits = ['💰 Save Money', '🌱 Go Green', '⚡ Easy Setup']
    for i, benefit in enumerate(benefits):
        y_pos = 5.8 - i * 0.8
        benefit_card = FancyBboxPatch((1, y_pos-0.3), 4, 0.6, boxstyle="round,pad=0.05", 
                                     facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
        ax1.add_patch(benefit_card)
        ax1.text(3, y_pos, benefit, fontsize=10, ha='center', fontweight='bold')
    
    ax1.set_title('Mobile Landing', fontsize=12, fontweight='bold')
    
    # Mobile Upload
    ax2 = axes[1]
    
    # Header
    header_upload = Rectangle((0.7, 8.5), 4.6, 0.8, facecolor='#f8f9fa', edgecolor='#e9ecef', linewidth=1)
    ax2.add_patch(header_upload)
    ax2.text(1, 8.9, '← Back', fontsize=10, color='#6b7280')
    ax2.text(5, 8.9, 'Step 1/3', fontsize=10, ha='right', fontweight='bold')
    
    ax2.text(3, 8, 'Upload CSV File', fontsize=12, ha='center', fontweight='bold')
    
    # Upload area
    upload_area_mobile = FancyBboxPatch((1, 5), 4, 2.5, boxstyle="round,pad=0.1", 
                                       facecolor='#f9fafb', edgecolor='#d1d5db', linewidth=2, linestyle='--')
    ax2.add_patch(upload_area_mobile)
    
    ax2.text(3, 6.5, '📁', fontsize=24, ha='center')
    ax2.text(3, 6, 'Tap to select file', fontsize=10, ha='center', fontweight='bold')
    ax2.text(3, 5.5, 'CSV format only', fontsize=9, ha='center', color='#6b7280')
    
    # Security note
    ax2.text(3, 4.5, '🔒 Data encrypted', fontsize=9, ha='center', color='#059669')
    
    # Continue button
    continue_mobile = FancyBboxPatch((1.5, 3.5), 3, 0.5, boxstyle="round,pad=0.05", 
                                    facecolor='#22c55e', edgecolor='#16a34a', linewidth=1)
    ax2.add_patch(continue_mobile)
    ax2.text(3, 3.75, 'Continue', fontsize=10, ha='center', color='white', fontweight='bold')
    
    ax2.set_title('Mobile Upload', fontsize=12, fontweight='bold')
    
    # Mobile Results
    ax3 = axes[2]
    
    # Header
    header_results = Rectangle((0.7, 8.5), 4.6, 0.8, facecolor='#1f2937', edgecolor='none')
    ax3.add_patch(header_results)
    ax3.text(3, 8.9, 'Your Results', fontsize=12, ha='center', color='white', fontweight='bold')
    
    # Key metric
    ax3.text(3, 8.2, '€2,332', fontsize=18, ha='center', color='#22c55e', fontweight='bold')
    ax3.text(3, 7.9, 'Annual Savings', fontsize=10, ha='center', color='#6b7280')
    
    # Mini metrics
    mini_metrics = [('🌱 1.4t CO₂', 7.3), ('⚡ 15.5 kWh', 6.9), ('📊 Score: 8.7', 6.5)]
    for metric, y_pos in mini_metrics:
        metric_card = FancyBboxPatch((1, y_pos-0.15), 4, 0.3, boxstyle="round,pad=0.02", 
                                    facecolor='#f9fafb', edgecolor='#e5e7eb', linewidth=1)
        ax3.add_patch(metric_card)
        ax3.text(3, y_pos, metric, fontsize=9, ha='center', fontweight='bold')
    
    # Top recommendation
    rec_card = FancyBboxPatch((1, 4.5), 4, 1.5, boxstyle="round,pad=0.05", 
                             facecolor='#fef3c7', edgecolor='#f59e0b', linewidth=1)
    ax3.add_patch(rec_card)
    ax3.text(3, 5.7, '🥇 Top Priority', fontsize=10, ha='center', fontweight='bold')
    ax3.text(3, 5.4, 'Immersion Heater', fontsize=11, ha='center', fontweight='bold')
    ax3.text(3, 5.1, '€669/year savings', fontsize=10, ha='center', color='#92400e')
    ax3.text(3, 4.8, 'Install smart timer', fontsize=9, ha='center')
    
    # Action buttons
    download_mobile = FancyBboxPatch((1, 3.8), 4, 0.4, boxstyle="round,pad=0.02", 
                                    facecolor='#22c55e', edgecolor='#16a34a', linewidth=1)
    ax3.add_patch(download_mobile)
    ax3.text(3, 4, '📄 Download Report', fontsize=10, ha='center', color='white', fontweight='bold')
    
    share_mobile = FancyBboxPatch((1, 3.2), 4, 0.4, boxstyle="round,pad=0.02", 
                                 facecolor='#f3f4f6', edgecolor='#d1d5db', linewidth=1)
    ax3.add_patch(share_mobile)
    ax3.text(3, 3.4, '📤 Share Results', fontsize=10, ha='center', color='#374151', fontweight='bold')
    
    ax3.set_title('Mobile Results', fontsize=12, fontweight='bold')
    
    plt.suptitle('Mobile Interface Mockups - EnergyOptimize Ireland', fontsize=16, fontweight='bold', y=0.95)
    plt.tight_layout()
    plt.savefig('/home/ubuntu/mobile_mockups.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()

# Generate all mockups
print("Creating UI mockups for EnergyOptimize Ireland...")

create_landing_page_mockup()
print("✅ Landing page mockup created")

create_upload_flow_mockup()
print("✅ Upload flow mockup created")

create_report_generation_mockup()
print("✅ Report generation mockup created")

create_mobile_mockup()
print("✅ Mobile mockups created")

print("\n🎉 All UI mockups generated successfully!")
print("\nGenerated files:")
print("- landing_page_mockup.png")
print("- upload_flow_mockup.png") 
print("- report_generation_mockup.png")
print("- mobile_mockups.png")
print("\nThese mockups provide visual references for your React frontend development!")

