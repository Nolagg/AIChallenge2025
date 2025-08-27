# UI Design Mockups & LLM Report Generation Strategy
## EnergyOptimize Ireland - Hackathon Implementation Guide

---

## 1. UI Design Mockups

### 1.1 Landing Page Design

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ [🏠 EnergyOptimize Ireland]                    [Demo] [About] [Contact]      │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                    🏠 EnergyOptimize Ireland                                │
│              Reduce Your Electricity Bills by                              │
│                €1,000-3,000 Annually                                       │
│                                                                             │
│        AI-Powered Energy Optimization for Irish Households                 │
│                                                                             │
│    [📤 Upload Smart Meter Data]  [🎯 See Demo Analysis]                   │
│                                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐                        │
│  │     💰      │  │     🌱      │  │     ⚡      │                        │
│  │ Save Money  │  │  Go Green   │  │ Easy Setup  │                        │
│  │ €2,000/year │  │ 1+ tonne CO₂│  │ 5 minutes   │                        │
│  │   average   │  │  reduction  │  │   to start  │                        │
│  └─────────────┘  └─────────────┘  └─────────────┘                        │
│                                                                             │
│           "Saved €2,332 in my first year!" - Dublin Homeowner              │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.2 Upload Flow - Step 1: File Upload

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ← Back to Home                    Step 1 of 3: Upload Data                  │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                     Upload Your Smart Meter Data                           │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                             📁                                      │   │
│  │                                                                     │   │
│  │              Drag & drop your CSV file here                        │   │
│  │                     or click to browse                              │   │
│  │                                                                     │   │
│  │     ✅ CSV format    ✅ Max 10MB    ✅ ESB Networks supported       │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  🔒 Your data is encrypted and never shared                                │
│  📊 Minimum 3 months of data recommended for best results                  │
│                                                                             │
│                              [Continue →]                                  │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.3 Upload Flow - Step 2: Rate Plan Input

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ ← Back                           Step 2 of 3: Rate Plan                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                    Enter Your Electricity Rate Plan                        │
│                                                                             │
│  Rate Type: [Time-of-Use ▼]                                               │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ Period    │ Time                    │ Rate (cents/kWh) │ Actions    │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │ Peak      │ 5pm - 7pm             │ [46.73]          │ [🗑️]      │   │
│  │ Day       │ 8am-5pm / 7pm-11pm    │ [33.51]          │ [🗑️]      │   │
│  │ Night     │ 11pm-2am / 5am-8am    │ [25.27]          │ [🗑️]      │   │
│  │ EV        │ 2am - 5am             │ [8.54]           │ [🗑️]      │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  [+ Add Custom Period]                                                     │
│                                                                             │
│  💡 Don't know your rates? [Find My Supplier Rates]                       │
│                                                                             │
│                    [← Back]        [Continue →]                            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.4 Upload Flow - Step 3: Analysis Processing

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                            Step 3 of 3: Analysis                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                      🔄 Analyzing Your Energy Data                         │
│                                                                             │
│                    ████████████████████░░░░ 75%                           │
│                                                                             │
│  ✅ Processing smart meter data (2.1M records)                            │
│  ✅ Analyzing consumption patterns                                         │
│  ✅ Calculating rate optimization opportunities                            │
│  🔄 Generating personalized recommendations...                             │
│  ⏳ Creating sustainability analysis...                                    │
│  ⏳ Compiling comprehensive report...                                      │
│                                                                             │
│              This usually takes 30-60 seconds                              │
│                                                                             │
│     💡 Did you know? The average Irish household can save                  │
│        €1,800 annually through smart load shifting!                       │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.5 Results Dashboard - Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ [🏠 EnergyOptimize]  [Dashboard] [Reports] [Settings]     [👤 Account]     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                    Your Energy Optimization Report                         │
│                        Generated: 25 Aug 2025                              │
│                                                                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐          │
│  │     💰      │ │     🌱      │ │     ⚡      │ │     📊      │          │
│  │   €2,332    │ │   1.4t      │ │   15.5      │ │    8.7      │          │
│  │Annual Savings│ │CO₂ Reduction│ │Peak Reduction│ │Optimization │          │
│  │             │ │             │ │    kWh/day  │ │   Score     │          │
│  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘          │
│                                                                             │
│  [📄 Download Report] [📤 Share Results] [🔧 Get Implementation Help]      │
│                                                                             │
│  ┌─────────────────────────────┐ ┌─────────────────────────────┐          │
│  │      Savings Breakdown      │ │    Environmental Impact     │          │
│  │                             │ │                             │          │
│  │  ████ Immersion: €669      │ │   🚗 11,692 km less        │          │
│  │  ███  EV Charging: €558    │ │      driving annually       │          │
│  │  ██   Appliances: €275     │ │                             │          │
│  │  █    Storage: €328        │ │   🌳 64 trees planted       │          │
│  │                             │ │      equivalent             │          │
│  └─────────────────────────────┘ └─────────────────────────────┘          │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.6 Results Dashboard - Detailed Recommendations

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          Priority Recommendations                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  🥇 Priority 1: Immersion Heater Optimization                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ 💰 Savings: €669/year  ⏱️ Payback: 5 months  🔧 Difficulty: Medium  │   │
│  │                                                                     │   │
│  │ 📋 Action: Install smart timer, program for 2-4 AM                 │   │
│  │ 🛒 Products: Drayton Wiser (€199) + Installation (€100)           │   │
│  │ ⚡ Rate Impact: 46.73¢ → 8.54¢ per kWh (81.7% savings)           │   │
│  │                                                                     │   │
│  │ [📖 Learn More] [🛒 Shop Products] [📞 Get Quote]                 │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  🥈 Priority 2: Appliance Load Shifting                                   │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ 💰 Savings: €275/year  ⏱️ Payback: 2 months  🔧 Difficulty: Easy   │   │
│  │                                                                     │   │
│  │ 📋 Action: Use delay start functions, install smart plugs          │   │
│  │ 🛒 Products: TP-Link Kasa Smart Plugs (€15 each)                  │   │
│  │ ⚡ Schedule: Dishwasher 3AM, Washing 4AM, Dryer 2AM               │   │
│  │                                                                     │   │
│  │ [▶️ Start Tonight] [🛒 Shop Plugs] [📱 Setup Guide]               │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  🥉 Priority 3: EV Charging Optimization (if applicable)                  │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ 💰 Savings: €558/year  ⏱️ Payback: 19 months  🔧 Difficulty: Medium │   │
│  │                                                                     │   │
│  │ 📋 Action: Install smart EV charger with solar integration         │   │
│  │ 🛒 Products: Zappi v2 (€899) + Installation (€300)                │   │
│  │ ⚡ Schedule: Automatic charging 2-5 AM during EV rate              │   │
│  │                                                                     │   │
│  │ [🚗 Check Compatibility] [🛒 Get Quote] [📞 Book Install]          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 1.7 Report Generation Interface

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           Generate Custom Report                           │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  Report Type: [Comprehensive Analysis ▼]                                  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ ✅ Executive Summary                                                │   │
│  │ ✅ Detailed Savings Analysis                                        │   │
│  │ ✅ Implementation Roadmap                                           │   │
│  │ ✅ Sustainability Benefits                                          │   │
│  │ ✅ Product Recommendations                                          │   │
│  │ ✅ Technical Appendix                                               │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  Customization Options:                                                    │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ Target Audience: [Homeowner ▼]                                     │   │
│  │ Detail Level:    [Detailed ▼]                                      │   │
│  │ Focus Area:      [Cost Savings ▼]                                  │   │
│  │ Include Charts:  [✅] Include Visualizations                       │   │
│  │ Format:          [📄 PDF] [📊 Interactive Web] [📧 Email Summary]  │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  🤖 AI Report Generation:                                                  │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ 🔄 Analyzing your data patterns...                                  │   │
│  │ 🔄 Generating personalized insights...                              │   │
│  │ 🔄 Creating implementation recommendations...                       │   │
│  │ ⏳ Compiling final report... (Est. 45 seconds)                     │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│                    [🚫 Cancel]    [📄 Generate Report]                    │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. LLM Integration Strategy

### 2.1 Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          LLM Report Generation Pipeline                     │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  User Request → Data Processing → LLM Prompt Engineering → Report Generation │
│                                                                             │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐  │
│  │   Analysis  │    │   Prompt    │    │     LLM     │    │   Report    │  │
│  │    Data     │ →  │ Templates   │ →  │  Processing │ →  │  Assembly   │  │
│  │             │    │             │    │             │    │             │  │
│  └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘  │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        Components                                   │   │
│  │                                                                     │   │
│  │  • Structured Data Extraction                                      │   │
│  │  • Dynamic Prompt Generation                                       │   │
│  │  • Multi-Section Report Assembly                                   │   │
│  │  • Quality Validation & Formatting                                 │   │
│  │  • PDF/HTML Export Pipeline                                        │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 LLM Integration Implementation

```python
# llm_report_generator.py
import openai
import json
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime

@dataclass
class ReportSection:
    title: str
    content: str
    section_type: str  # 'executive', 'analysis', 'recommendations', 'technical'
    priority: int

class LLMReportGenerator:
    def __init__(self, api_key: str, model: str = "gpt-4"):
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model
        self.max_tokens = 4000
        self.temperature = 0.3  # Lower for more consistent, factual output
        
    def generate_comprehensive_report(self, analysis_data: Dict) -> Dict:
        """Generate a comprehensive energy optimization report"""
        
        # Extract key metrics for context
        context = self._extract_report_context(analysis_data)
        
        # Generate each section
        sections = []
        
        # 1. Executive Summary
        exec_summary = self._generate_executive_summary(context)
        sections.append(ReportSection("Executive Summary", exec_summary, "executive", 1))
        
        # 2. Detailed Analysis
        detailed_analysis = self._generate_detailed_analysis(context)
        sections.append(ReportSection("Energy Analysis", detailed_analysis, "analysis", 2))
        
        # 3. Optimization Recommendations
        recommendations = self._generate_recommendations(context)
        sections.append(ReportSection("Optimization Recommendations", recommendations, "recommendations", 3))
        
        # 4. Implementation Plan
        implementation = self._generate_implementation_plan(context)
        sections.append(ReportSection("Implementation Roadmap", implementation, "implementation", 4))
        
        # 5. Sustainability Impact
        sustainability = self._generate_sustainability_section(context)
        sections.append(ReportSection("Environmental Impact", sustainability, "sustainability", 5))
        
        # 6. Financial Projections
        financial = self._generate_financial_projections(context)
        sections.append(ReportSection("Financial Analysis", financial, "financial", 6))
        
        return {
            'sections': sections,
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'model_used': self.model,
                'total_sections': len(sections),
                'report_type': 'comprehensive'
            }
        }
    
    def _extract_report_context(self, analysis_data: Dict) -> Dict:
        """Extract and structure key data for LLM context"""
        
        optimization = analysis_data.get('optimization', {})
        sustainability = analysis_data.get('sustainability', {})
        consumption = analysis_data.get('consumption_analysis', {})
        
        # Top 5 appliance opportunities
        appliances = optimization.get('appliance_opportunities', [])[:5]
        
        # Key metrics
        total_savings = optimization.get('total_annual_savings_euros', 0)
        co2_reduction = sustainability.get('carbon_reduction', {}).get('total_annual_co2_reduction_kg', 0)
        
        # Rate structure insights
        rate_periods = optimization.get('optimal_rate_periods', {})
        
        return {
            'total_annual_savings': total_savings,
            'co2_reduction_kg': co2_reduction,
            'co2_reduction_tonnes': co2_reduction / 1000,
            'top_appliances': appliances,
            'rate_structure': rate_periods,
            'consumption_patterns': consumption.get('patterns', {}),
            'implementation_phases': optimization.get('implementation_phases', []),
            'key_insights': optimization.get('key_insights', [])
        }
    
    def _generate_executive_summary(self, context: Dict) -> str:
        """Generate executive summary using LLM"""
        
        prompt = f"""
        You are an energy efficiency expert writing an executive summary for an Irish household's energy optimization analysis.
        
        Key Data:
        - Annual savings potential: €{context['total_annual_savings']:.0f}
        - CO₂ reduction: {context['co2_reduction_kg']:.0f} kg/year ({context['co2_reduction_tonnes']:.1f} tonnes)
        - Top opportunity: {context['top_appliances'][0]['name'] if context['top_appliances'] else 'N/A'} (€{context['top_appliances'][0]['annual_savings_euros']:.0f}/year if context['top_appliances'] else 0})
        - Rate structure: {len(context['rate_structure'].get('all_periods', {}))} time-of-use periods
        
        Write a compelling 3-paragraph executive summary that:
        1. Opens with the key financial and environmental benefits
        2. Explains the optimization opportunity and approach
        3. Provides a clear call-to-action for implementation
        
        Requirements:
        - Use Irish context and terminology (ESB Networks, kWh, etc.)
        - Be specific about savings amounts in euros
        - Mention environmental benefits prominently
        - Keep tone professional but accessible
        - Include urgency and opportunity framing
        - Maximum 300 words
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()
    
    def _generate_detailed_analysis(self, context: Dict) -> str:
        """Generate detailed energy analysis section"""
        
        consumption_summary = context['consumption_patterns'].get('summary', {})
        
        prompt = f"""
        Write a detailed energy analysis section for an Irish household based on smart meter data analysis.
        
        Consumption Data:
        - Total annual consumption: {consumption_summary.get('total_consumption_kwh', 0):.0f} kWh
        - Average daily consumption: {consumption_summary.get('average_daily_consumption', 0):.1f} kWh
        - Peak consumption hour: {consumption_summary.get('peak_consumption_hour', 'N/A')}
        - Self-consumption rate: {consumption_summary.get('self_consumption_rate', 0):.1f}%
        
        Rate Structure Analysis:
        - Cheapest rate: {context['rate_structure'].get('cheapest', {}).get('rate', 0):.4f} €/kWh
        - Most expensive rate: {context['rate_structure'].get('most_expensive', {}).get('rate', 0):.4f} €/kWh
        - Rate differential: {(context['rate_structure'].get('most_expensive', {}).get('rate', 0) - context['rate_structure'].get('cheapest', {}).get('rate', 0)):.4f} €/kWh
        
        Write 4-5 paragraphs covering:
        1. Consumption pattern analysis and key findings
        2. Rate structure opportunities and arbitrage potential
        3. Seasonal and daily usage patterns
        4. Comparison to typical Irish household benchmarks
        5. Key optimization opportunities identified
        
        Use technical language appropriate for homeowners, include specific numbers, and maintain Irish context.
        Maximum 600 words.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=800,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()
    
    def _generate_recommendations(self, context: Dict) -> str:
        """Generate optimization recommendations section"""
        
        top_appliances = context['top_appliances'][:3]  # Top 3 recommendations
        
        appliance_details = []
        for appliance in top_appliances:
            appliance_details.append(f"""
            - {appliance['name']}: €{appliance['annual_savings_euros']:.0f}/year savings
              Current rate: €{appliance['current_rate_euros_per_kwh']:.4f}/kWh
              Optimal rate: €{appliance['optimal_rate_euros_per_kwh']:.4f}/kWh
              Implementation: {appliance['implementation_difficulty']}
            """)
        
        prompt = f"""
        Write detailed optimization recommendations for an Irish household's energy system.
        
        Top Opportunities:
        {chr(10).join(appliance_details)}
        
        Key Insights:
        {chr(10).join([f"- {insight}" for insight in context['key_insights']])}
        
        Write comprehensive recommendations covering:
        1. Priority ranking with specific savings amounts
        2. Implementation difficulty and timeline for each
        3. Required equipment and estimated costs
        4. Step-by-step action plans
        5. Risk mitigation and backup strategies
        
        For each recommendation, include:
        - Specific savings calculation
        - Implementation steps
        - Product recommendations (Irish suppliers when possible)
        - Timeline and payback period
        - Potential challenges and solutions
        
        Use actionable language with clear next steps. Maximum 800 words.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1000,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()
    
    def _generate_implementation_plan(self, context: Dict) -> str:
        """Generate implementation roadmap section"""
        
        phases = context['implementation_phases']
        
        phase_details = []
        for phase in phases:
            phase_details.append(f"""
            Phase {phase['phase']}: {phase['name']}
            - Investment: €{phase['investment_euros']}
            - Annual Savings: €{phase['annual_savings_euros']:.0f}
            - Timeline: {phase['timeline_weeks']} weeks
            - Payback: {phase.get('payback_months', 'N/A')} months
            """)
        
        prompt = f"""
        Create a detailed implementation roadmap for energy optimization based on phased approach.
        
        Implementation Phases:
        {chr(10).join(phase_details)}
        
        Write a comprehensive implementation plan covering:
        1. Phase-by-phase breakdown with timelines
        2. Investment requirements and ROI for each phase
        3. Dependencies and prerequisites
        4. Risk management and contingency planning
        5. Success metrics and monitoring approach
        
        For each phase, provide:
        - Specific actions and milestones
        - Required resources and skills
        - Expected outcomes and benefits
        - Potential challenges and mitigation strategies
        - Success criteria and measurement methods
        
        Include practical advice for Irish homeowners, supplier recommendations, and regulatory considerations.
        Maximum 700 words.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=900,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()
    
    def _generate_sustainability_section(self, context: Dict) -> str:
        """Generate environmental impact section"""
        
        co2_reduction = context['co2_reduction_kg']
        equivalent_car_km = (co2_reduction * 1000) / 120  # 120g CO2/km average
        equivalent_trees = co2_reduction / 22  # 22kg CO2/year per tree
        
        prompt = f"""
        Write a comprehensive environmental impact analysis for energy optimization measures.
        
        Environmental Benefits:
        - Annual CO₂ reduction: {co2_reduction:.0f} kg ({context['co2_reduction_tonnes']:.1f} tonnes)
        - Equivalent car driving avoided: {equivalent_car_km:.0f} km/year
        - Equivalent trees planted: {equivalent_trees:.0f} mature trees
        
        Write detailed analysis covering:
        1. Direct carbon footprint reduction from load shifting
        2. Grid system benefits and renewable energy integration
        3. Environmental equivalents and real-world comparisons
        4. Contribution to Ireland's climate goals and EU targets
        5. Long-term environmental impact and scaling potential
        
        Include:
        - Specific carbon intensity improvements by time period
        - Grid stability and peak demand reduction benefits
        - Renewable energy utilization enhancement
        - Community and national-scale impact potential
        - Connection to Ireland's Climate Action Plan
        
        Use compelling environmental messaging while maintaining technical accuracy.
        Maximum 600 words.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=800,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()
    
    def _generate_financial_projections(self, context: Dict) -> str:
        """Generate financial analysis section"""
        
        total_savings = context['total_annual_savings']
        phases = context['implementation_phases']
        
        total_investment = sum([phase['investment_euros'] for phase in phases])
        
        prompt = f"""
        Create comprehensive financial projections and ROI analysis for energy optimization investment.
        
        Financial Overview:
        - Total annual savings: €{total_savings:.0f}
        - Total investment required: €{total_investment:.0f}
        - Simple payback period: {(total_investment / total_savings * 12):.1f} months
        
        Phase Breakdown:
        {chr(10).join([f"Phase {p['phase']}: €{p['investment_euros']} investment, €{p['annual_savings_euros']:.0f} savings" for p in phases])}
        
        Write detailed financial analysis covering:
        1. Investment breakdown and financing options
        2. Cash flow projections over 5 and 10 years
        3. ROI analysis and payback calculations
        4. Risk assessment and sensitivity analysis
        5. Comparison to alternative investments
        
        Include:
        - Monthly and annual cash flow projections
        - Net present value (NPV) calculations
        - Internal rate of return (IRR) analysis
        - Break-even analysis and sensitivity scenarios
        - Tax implications and available grants/incentives
        - Financing options and payment plans
        
        Present in clear, investor-friendly language with specific numbers and realistic projections.
        Maximum 700 words.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=900,
            temperature=self.temperature
        )
        
        return response.choices[0].message.content.strip()

class ReportAssembler:
    """Assembles LLM-generated sections into final report formats"""
    
    def __init__(self):
        self.report_template = self._load_report_template()
    
    def assemble_pdf_report(self, sections: List[ReportSection], metadata: Dict) -> bytes:
        """Assemble sections into PDF report"""
        from reportlab.lib.pagesizes import A4
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        from io import BytesIO
        
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Title page
        title = Paragraph("Energy Optimization Report", styles['Title'])
        story.append(title)
        story.append(Spacer(1, 20))
        
        # Add each section
        for section in sorted(sections, key=lambda x: x.priority):
            # Section title
            section_title = Paragraph(section.title, styles['Heading1'])
            story.append(section_title)
            story.append(Spacer(1, 12))
            
            # Section content
            content = Paragraph(section.content, styles['Normal'])
            story.append(content)
            story.append(Spacer(1, 20))
        
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    
    def assemble_web_report(self, sections: List[ReportSection], metadata: Dict) -> str:
        """Assemble sections into HTML report"""
        
        html_template = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Energy Optimization Report</title>
            <style>
                body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
                .header { text-align: center; border-bottom: 2px solid #22c55e; padding-bottom: 20px; }
                .section { margin: 30px 0; }
                .section-title { color: #22c55e; border-left: 4px solid #22c55e; padding-left: 15px; }
                .metadata { background: #f9fafb; padding: 15px; border-radius: 8px; margin: 20px 0; }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🏠 EnergyOptimize Ireland</h1>
                <h2>Energy Optimization Report</h2>
                <p>Generated: {generated_at}</p>
            </div>
            
            <div class="metadata">
                <strong>Report Details:</strong><br>
                Sections: {total_sections} | Model: {model_used} | Type: {report_type}
            </div>
            
            {sections_html}
        </body>
        </html>
        """
        
        sections_html = ""
        for section in sorted(sections, key=lambda x: x.priority):
            sections_html += f"""
            <div class="section">
                <h2 class="section-title">{section.title}</h2>
                <div class="content">{section.content.replace(chr(10), '<br>')}</div>
            </div>
            """
        
        return html_template.format(
            generated_at=metadata['generated_at'],
            total_sections=metadata['total_sections'],
            model_used=metadata['model_used'],
            report_type=metadata['report_type'],
            sections_html=sections_html
        )
    
    def _load_report_template(self) -> str:
        """Load report template (placeholder for future customization)"""
        return "default_template"

# Flask API Integration
from flask import Flask, request, jsonify, send_file
import tempfile
import os

def create_llm_report_endpoints(app: Flask, llm_generator: LLMReportGenerator):
    """Add LLM report generation endpoints to Flask app"""
    
    @app.route('/api/generate-report', methods=['POST'])
    def generate_report():
        try:
            # Get analysis data from request
            analysis_data = request.json.get('analysis_data')
            report_format = request.json.get('format', 'web')  # 'web', 'pdf', 'json'
            
            if not analysis_data:
                return jsonify({'error': 'No analysis data provided'}), 400
            
            # Generate report using LLM
            report_data = llm_generator.generate_comprehensive_report(analysis_data)
            
            assembler = ReportAssembler()
            
            if report_format == 'pdf':
                # Generate PDF
                pdf_bytes = assembler.assemble_pdf_report(
                    report_data['sections'], 
                    report_data['metadata']
                )
                
                # Save to temporary file
                with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
                    tmp_file.write(pdf_bytes)
                    tmp_file_path = tmp_file.name
                
                return send_file(
                    tmp_file_path,
                    as_attachment=True,
                    download_name='energy_optimization_report.pdf',
                    mimetype='application/pdf'
                )
            
            elif report_format == 'web':
                # Generate HTML
                html_report = assembler.assemble_web_report(
                    report_data['sections'],
                    report_data['metadata']
                )
                
                return jsonify({
                    'success': True,
                    'report_html': html_report,
                    'metadata': report_data['metadata']
                })
            
            else:  # JSON format
                return jsonify({
                    'success': True,
                    'report_data': report_data
                })
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/report-status/<report_id>', methods=['GET'])
    def get_report_status(report_id):
        """Get status of report generation (for async processing)"""
        # Placeholder for async report generation status
        return jsonify({
            'report_id': report_id,
            'status': 'completed',
            'progress': 100
        })

# Usage Example
if __name__ == "__main__":
    # Initialize LLM generator
    llm_generator = LLMReportGenerator(
        api_key=os.getenv('OPENAI_API_KEY'),
        model="gpt-4"
    )
    
    # Example analysis data (from your energy analysis pipeline)
    sample_analysis_data = {
        'optimization': {
            'total_annual_savings_euros': 2332,
            'appliance_opportunities': [
                {
                    'name': 'Immersion Heater',
                    'annual_savings_euros': 669,
                    'current_rate_euros_per_kwh': 0.4673,
                    'optimal_rate_euros_per_kwh': 0.0854,
                    'implementation_difficulty': 'medium'
                }
            ],
            'key_insights': [
                'Your rate structure offers 5.5x price difference',
                'Biggest opportunity is water heating optimization'
            ]
        },
        'sustainability': {
            'carbon_reduction': {
                'total_annual_co2_reduction_kg': 1403
            }
        }
    }
    
    # Generate report
    report = llm_generator.generate_comprehensive_report(sample_analysis_data)
    print("Report generated successfully!")
    print(f"Sections: {len(report['sections'])}")
```

### 2.3 LLM Prompt Engineering Best Practices

```python
# prompt_templates.py
class PromptTemplates:
    """Optimized prompt templates for energy report generation"""
    
    EXECUTIVE_SUMMARY_TEMPLATE = """
    You are an expert energy consultant writing an executive summary for an Irish household's smart meter analysis.
    
    CONTEXT:
    - Property: Irish residential home with smart meter
    - Analysis period: {analysis_period}
    - Current annual electricity cost: €{current_cost}
    
    KEY FINDINGS:
    - Potential annual savings: €{savings_amount}
    - CO₂ reduction potential: {co2_reduction} kg/year
    - Top optimization opportunity: {top_opportunity}
    - Rate structure: {rate_type} with {rate_periods} periods
    
    REQUIREMENTS:
    1. Start with compelling headline savings figure
    2. Explain the optimization opportunity in simple terms
    3. Highlight environmental benefits
    4. Include specific Irish context (ESB Networks, kWh pricing)
    5. End with clear call-to-action
    6. Keep to 250-300 words
    7. Use professional but accessible tone
    
    STRUCTURE:
    Paragraph 1: Key benefits and opportunity size
    Paragraph 2: How the optimization works
    Paragraph 3: Next steps and implementation
    
    Write the executive summary:
    """
    
    TECHNICAL_ANALYSIS_TEMPLATE = """
    You are a technical energy analyst explaining smart meter data insights to a homeowner.
    
    DATA ANALYSIS:
    - Total consumption: {total_kwh} kWh annually
    - Peak usage hour: {peak_hour}
    - Average daily consumption: {daily_avg} kWh
    - Generation (if solar): {generation_kwh} kWh
    - Self-consumption rate: {self_consumption}%
    
    RATE STRUCTURE:
    - Cheapest rate: {min_rate}¢/kWh ({cheap_period})
    - Most expensive rate: {max_rate}¢/kWh ({expensive_period})
    - Rate differential: {rate_diff}¢/kWh ({savings_percent}% potential)
    
    WRITE ANALYSIS COVERING:
    1. Consumption pattern insights and what they reveal
    2. Rate structure opportunities and timing mismatches
    3. Seasonal variations and their impact
    4. Comparison to typical Irish household benchmarks
    5. Key technical optimization opportunities
    
    Use technical accuracy but homeowner-friendly language. Include specific numbers and percentages.
    Maximum 500 words.
    """
    
    IMPLEMENTATION_GUIDE_TEMPLATE = """
    Create a practical implementation guide for Irish homeowners to optimize their energy usage.
    
    OPTIMIZATION OPPORTUNITIES:
    {appliance_list}
    
    CONSTRAINTS:
    - Budget considerations for Irish households
    - Available products and suppliers in Ireland
    - Technical complexity and DIY vs professional installation
    - Regulatory requirements and safety considerations
    
    STRUCTURE THE GUIDE:
    1. Quick wins (0-2 weeks, minimal cost)
    2. Medium-term improvements (1-3 months, moderate investment)
    3. Long-term optimization (3-12 months, significant investment)
    
    FOR EACH RECOMMENDATION:
    - Specific savings amount and payback period
    - Required equipment with Irish supplier recommendations
    - Step-by-step implementation instructions
    - Potential challenges and solutions
    - Safety considerations and professional requirements
    
    Include realistic timelines, costs in euros, and Irish-specific product availability.
    Maximum 600 words.
    """

class PromptOptimizer:
    """Optimizes prompts based on analysis data characteristics"""
    
    def __init__(self):
        self.templates = PromptTemplates()
    
    def optimize_prompt_for_data(self, template: str, analysis_data: Dict) -> str:
        """Customize prompt based on specific analysis characteristics"""
        
        # Detect data characteristics
        has_solar = analysis_data.get('consumption_analysis', {}).get('patterns', {}).get('summary', {}).get('total_generation_kwh', 0) > 0
        has_ev_rate = any('ev' in period.lower() for period in analysis_data.get('cost_analysis', {}).get('rate_info', {}).get('rate_periods', 0))
        high_savings = analysis_data.get('optimization', {}).get('total_annual_savings_euros', 0) > 2000
        
        # Customize template based on characteristics
        customizations = []
        
        if has_solar:
            customizations.append("- Property has solar generation - emphasize self-consumption optimization")
        
        if has_ev_rate:
            customizations.append("- EV rate available - highlight overnight charging opportunities")
        
        if high_savings:
            customizations.append("- High savings potential - emphasize urgency and ROI")
        
        # Add customizations to template
        if customizations:
            template += f"\n\nSPECIAL CONSIDERATIONS:\n" + "\n".join(customizations)
        
        return template
```

### 2.4 Quality Assurance and Validation

```python
# report_validator.py
class ReportValidator:
    """Validates LLM-generated reports for accuracy and completeness"""
    
    def __init__(self):
        self.validation_rules = self._load_validation_rules()
    
    def validate_report_section(self, section: ReportSection, context: Dict) -> Dict:
        """Validate a report section for accuracy and completeness"""
        
        validation_results = {
            'is_valid': True,
            'warnings': [],
            'errors': [],
            'suggestions': []
        }
        
        # Check for required elements
        if section.section_type == 'executive':
            validation_results.update(self._validate_executive_summary(section, context))
        elif section.section_type == 'recommendations':
            validation_results.update(self._validate_recommendations(section, context))
        
        # Check for factual accuracy
        validation_results.update(self._validate_numerical_accuracy(section, context))
        
        # Check for completeness
        validation_results.update(self._validate_completeness(section))
        
        return validation_results
    
    def _validate_executive_summary(self, section: ReportSection, context: Dict) -> Dict:
        """Validate executive summary specific requirements"""
        results = {'warnings': [], 'errors': []}
        
        content = section.content.lower()
        
        # Check for required elements
        if '€' not in section.content:
            results['errors'].append("Missing savings amount in euros")
        
        if 'co₂' not in content and 'co2' not in content:
            results['warnings'].append("Environmental benefits not mentioned")
        
        if len(section.content.split()) > 350:
            results['warnings'].append("Executive summary may be too long")
        
        return results
    
    def _validate_numerical_accuracy(self, section: ReportSection, context: Dict) -> Dict:
        """Validate numerical claims against source data"""
        results = {'warnings': [], 'errors': []}
        
        import re
        
        # Extract numbers from content
        euro_amounts = re.findall(r'€([\d,]+)', section.content)
        percentages = re.findall(r'(\d+(?:\.\d+)?)%', section.content)
        
        # Validate against context data
        expected_savings = context.get('total_annual_savings', 0)
        
        for amount_str in euro_amounts:
            amount = int(amount_str.replace(',', ''))
            if amount > expected_savings * 1.1:  # 10% tolerance
                results['warnings'].append(f"Savings amount €{amount} seems high compared to analysis")
        
        return results
    
    def _validate_completeness(self, section: ReportSection) -> Dict:
        """Check section completeness"""
        results = {'warnings': [], 'errors': []}
        
        if len(section.content.strip()) < 100:
            results['errors'].append("Section content too short")
        
        if section.title.strip() == "":
            results['errors'].append("Missing section title")
        
        return results
    
    def _load_validation_rules(self) -> Dict:
        """Load validation rules configuration"""
        return {
            'min_section_length': 100,
            'max_section_length': 1000,
            'required_elements': {
                'executive': ['savings', 'environmental', 'action'],
                'recommendations': ['priority', 'cost', 'timeline'],
                'implementation': ['phases', 'investment', 'roi']
            }
        }
```

---

## 3. Implementation Strategy for Hackathon

### 3.1 MVP Feature Prioritization

**Week 1 (Days 1-7): Core Infrastructure**
```
Priority 1: Essential Features
✅ Basic LLM integration with OpenAI API
✅ Simple prompt templates for executive summary
✅ PDF report generation (basic)
✅ Web report display
✅ Error handling and fallbacks

Priority 2: Enhanced Features  
✅ Multi-section report generation
✅ Customizable report templates
✅ Report validation and quality checks
✅ Progress indicators during generation

Priority 3: Polish Features
⏳ Advanced prompt optimization
⏳ Multiple report formats
⏳ Report customization options
⏳ Async report generation
```

**Week 2 (Days 8-10): Demo Preparation**
```
Demo-Critical Features:
✅ Reliable report generation (< 60 seconds)
✅ Professional PDF output
✅ Compelling executive summary
✅ Specific savings recommendations
✅ Error recovery and fallbacks
```

### 3.2 Technical Implementation Approach

**Simplified LLM Integration for MVP:**
```python
# Minimal viable LLM integration
class SimpleLLMReportGenerator:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
    
    def generate_executive_summary(self, savings: float, co2: float, top_appliance: str) -> str:
        prompt = f"""
        Write a 2-paragraph executive summary for an Irish household energy analysis:
        - Annual savings: €{savings:.0f}
        - CO₂ reduction: {co2:.0f} kg/year  
        - Top opportunity: {top_appliance}
        
        Keep it under 200 words, professional tone, include call-to-action.
        """
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",  # Faster and cheaper for MVP
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.3
        )
        
        return response.choices[0].message.content
    
    def generate_recommendations(self, appliances: List[Dict]) -> str:
        appliance_list = "\n".join([
            f"- {a['name']}: €{a['annual_savings_euros']:.0f}/year savings"
            for a in appliances[:3]
        ])
        
        prompt = f"""
        Write 3 specific recommendations for Irish homeowners:
        {appliance_list}
        
        For each, include: savings amount, implementation steps, timeline.
        Keep under 300 words total.
        """
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=400,
            temperature=0.3
        )
        
        return response.choices[0].message.content
```

### 3.3 Fallback Strategies

**Template-Based Fallbacks:**
```python
class ReportFallbacks:
    """Fallback report generation when LLM fails"""
    
    def generate_template_summary(self, context: Dict) -> str:
        return f"""
        ## Executive Summary
        
        Your energy optimization analysis reveals significant opportunities to reduce costs and environmental impact.
        
        **Key Findings:**
        - Annual savings potential: €{context['total_savings']:.0f}
        - CO₂ reduction: {context['co2_reduction']:.0f} kg annually
        - Top opportunity: {context['top_appliance']} (€{context['top_savings']:.0f}/year)
        
        **Implementation Strategy:**
        By shifting energy consumption from expensive peak hours to low-cost periods, you can achieve substantial savings while supporting Ireland's renewable energy transition.
        
        **Next Steps:**
        Start with zero-cost manual scheduling of flexible appliances, then gradually implement smart controls for automated optimization.
        """
    
    def generate_template_recommendations(self, appliances: List[Dict]) -> str:
        recommendations = []
        for i, appliance in enumerate(appliances[:3], 1):
            recommendations.append(f"""
            **Priority {i}: {appliance['name']}**
            - Annual savings: €{appliance['annual_savings_euros']:.0f}
            - Implementation: {appliance['implementation_difficulty']}
            - Action: Install smart timer and program for optimal rate hours
            - Timeline: 2-4 weeks
            """)
        
        return "\n".join(recommendations)
```

### 3.4 Performance Optimization

**Caching Strategy:**
```python
import redis
import hashlib
import json

class ReportCache:
    def __init__(self, redis_client):
        self.redis = redis_client
        self.cache_ttl = 3600  # 1 hour
    
    def get_cached_report(self, analysis_data: Dict) -> Optional[str]:
        # Create cache key from analysis data hash
        data_hash = hashlib.md5(json.dumps(analysis_data, sort_keys=True).encode()).hexdigest()
        cache_key = f"report:{data_hash}"
        
        return self.redis.get(cache_key)
    
    def cache_report(self, analysis_data: Dict, report: str):
        data_hash = hashlib.md5(json.dumps(analysis_data, sort_keys=True).encode()).hexdigest()
        cache_key = f"report:{data_hash}"
        
        self.redis.setex(cache_key, self.cache_ttl, report)
```

**Async Processing:**
```python
from celery import Celery

app = Celery('energy_reports')

@app.task
def generate_report_async(analysis_data: Dict, user_id: str) -> str:
    """Generate report asynchronously"""
    try:
        llm_generator = LLMReportGenerator(os.getenv('OPENAI_API_KEY'))
        report = llm_generator.generate_comprehensive_report(analysis_data)
        
        # Store result in database
        store_report_result(user_id, report)
        
        return "success"
    except Exception as e:
        store_report_error(user_id, str(e))
        return "error"
```

---

## 4. Demo Strategy and Presentation

### 4.1 Demo Flow Design

**5-Minute Live Demo Script:**

1. **Landing Page (30 seconds)**
   - "This is EnergyOptimize Ireland - helping households save €2,000+ annually"
   - Show value proposition and key benefits

2. **Upload Process (90 seconds)**
   - Upload pre-prepared CSV file (instant validation)
   - Input time-of-use rates (pre-filled for speed)
   - Show processing animation with real-time updates

3. **Results Dashboard (120 seconds)**
   - Reveal savings: "€2,332 annual savings potential!"
   - Show environmental impact: "1.4 tonnes CO₂ reduction"
   - Highlight top recommendations with specific actions

4. **Report Generation (90 seconds)**
   - Click "Generate Report" button
   - Show AI processing in real-time
   - Display generated executive summary
   - Download PDF report

5. **Business Impact (30 seconds)**
   - "Scaled across Ireland's 2.1M households..."
   - "€4.9B in potential savings, 2.9M tonnes CO₂ reduction"

### 4.2 Demo Data Preparation

**Pre-loaded Demo Dataset:**
```python
# demo_data.py
DEMO_ANALYSIS_RESULTS = {
    'optimization': {
        'total_annual_savings_euros': 2332,
        'appliance_opportunities': [
            {
                'name': 'Immersion Heater',
                'annual_savings_euros': 669,
                'current_rate_euros_per_kwh': 0.4673,
                'optimal_rate_euros_per_kwh': 0.0854,
                'implementation_difficulty': 'medium'
            },
            {
                'name': 'EV Charging',
                'annual_savings_euros': 558,
                'current_rate_euros_per_kwh': 0.4673,
                'optimal_rate_euros_per_kwh': 0.0854,
                'implementation_difficulty': 'medium'
            }
        ]
    },
    'sustainability': {
        'carbon_reduction': {
            'total_annual_co2_reduction_kg': 1403
        }
    }
}

# Pre-generated report sections for instant demo
DEMO_EXECUTIVE_SUMMARY = """
Your energy optimization analysis reveals exceptional opportunities to reduce electricity costs while supporting Ireland's clean energy transition. With annual savings potential of €2,332 and CO₂ reduction of 1.4 tonnes, your household can achieve significant financial and environmental benefits through strategic load shifting.

Your time-of-use rate structure creates a 5.5x price differential between peak and EV rates, enabling substantial arbitrage opportunities. The biggest opportunity lies in water heating optimization, which alone can save €669 annually by shifting from expensive peak hours to ultra-low EV rates.

Implementation is straightforward and can begin immediately with zero-cost manual scheduling, progressing to smart automation systems over 6 months. This optimization strategy positions your household as a leader in Ireland's energy transition while delivering compelling financial returns.
"""
```

### 4.3 Risk Mitigation for Live Demo

**Backup Plans:**
1. **Pre-generated Reports:** Have complete reports ready for instant display
2. **Offline Mode:** Local processing without API calls if internet fails
3. **Static Demo:** Screenshots and pre-recorded video as ultimate fallback
4. **Multiple Datasets:** Different household profiles for variety

**Technical Safeguards:**
```python
class DemoSafetyNet:
    def __init__(self):
        self.fallback_enabled = True
        self.demo_mode = True
    
    def safe_llm_call(self, prompt: str) -> str:
        if self.demo_mode:
            # Return pre-generated content for reliability
            return self.get_demo_content(prompt)
        
        try:
            # Attempt real LLM call with short timeout
            return self.llm_generator.generate_with_timeout(prompt, timeout=10)
        except Exception:
            # Fallback to template
            return self.get_fallback_content(prompt)
```

---

## 5. Success Metrics and Validation

### 5.1 Technical Performance Metrics

**Report Generation KPIs:**
- Generation time: < 60 seconds target
- Success rate: > 95% reliability
- Content quality: Manual review scoring
- User satisfaction: Post-demo feedback

**LLM Performance Tracking:**
```python
class LLMMetrics:
    def __init__(self):
        self.metrics = {
            'generation_time': [],
            'token_usage': [],
            'success_rate': 0,
            'quality_scores': []
        }
    
    def track_generation(self, start_time: float, end_time: float, tokens: int, success: bool):
        self.metrics['generation_time'].append(end_time - start_time)
        self.metrics['token_usage'].append(tokens)
        
        # Update success rate
        total_attempts = len(self.metrics['generation_time'])
        successes = sum(1 for _ in self.metrics['generation_time'] if success)
        self.metrics['success_rate'] = successes / total_attempts
```

### 5.2 Business Validation Metrics

**Hackathon Success Criteria:**
- Demo completion rate: 100%
- Audience engagement: Positive feedback
- Technical stability: No critical failures
- Value demonstration: Clear ROI presentation
- Scalability evidence: Market size validation

**Post-Hackathon Metrics:**
- User sign-up conversion from demo
- Report download completion rate
- Implementation tracking adoption
- Customer acquisition interest

---

This comprehensive UI and LLM strategy provides you with everything needed to build a compelling, reliable demo for the hackathon while laying the foundation for a scalable SaaS product. The combination of thoughtful UI design, robust LLM integration, and practical fallback strategies ensures both demo success and future product viability.

