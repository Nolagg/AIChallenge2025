"""
EnergyOptimize Ireland - SaaS Backend
Modularized analysis engine for energy optimization platform
"""

import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64

class SmartMeterProcessor:
    """Handles smart meter data processing and validation"""
    
    def __init__(self):
        self.data = None
        self.processed_data = None
        
    def load_csv(self, file_path_or_buffer) -> Dict:
        """Load and validate smart meter CSV data"""
        try:
            # Handle both file paths and file buffers (for web uploads)
            if isinstance(file_path_or_buffer, str):
                df = pd.read_csv(file_path_or_buffer)
            else:
                df = pd.read_csv(file_path_or_buffer)
            
            # Detect CSV format (ESB Networks, Electric Ireland, etc.)
            format_info = self._detect_csv_format(df)
            
            # Standardize column names
            df = self._standardize_columns(df, format_info)
            
            # Validate data quality
            validation_results = self._validate_data_quality(df)
            
            self.data = df
            
            return {
                'success': True,
                'rows': len(df),
                'date_range': {
                    'start': df['datetime'].min().strftime('%Y-%m-%d'),
                    'end': df['datetime'].max().strftime('%Y-%m-%d')
                },
                'format': format_info,
                'validation': validation_results
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Failed to process smart meter data'
            }
    
    def _detect_csv_format(self, df) -> Dict:
        """Detect the format of the smart meter CSV"""
        columns = df.columns.tolist()
        
        # ESB Networks format detection
        if 'MPRN' in columns and 'Read Date and End Time' in columns:
            return {
                'provider': 'ESB Networks',
                'datetime_col': 'Read Date and End Time',
                'consumption_col': 'Read Value',
                'generation_col': 'Read Value' if 'Read Type' in columns else None
            }
        
        # Electric Ireland format detection
        elif 'Date' in columns and 'Usage' in columns:
            return {
                'provider': 'Electric Ireland',
                'datetime_col': 'Date',
                'consumption_col': 'Usage',
                'generation_col': 'Generation' if 'Generation' in columns else None
            }
        
        # Generic format
        else:
            return {
                'provider': 'Generic',
                'datetime_col': columns[0],  # Assume first column is datetime
                'consumption_col': columns[1],  # Assume second column is consumption
                'generation_col': columns[2] if len(columns) > 2 else None
            }
    
    def _standardize_columns(self, df, format_info) -> pd.DataFrame:
        """Standardize column names and data types"""
        # Create standardized dataframe
        standardized = pd.DataFrame()
        
        # Parse datetime
        standardized['datetime'] = pd.to_datetime(df[format_info['datetime_col']])
        
        # Parse consumption (handle different units)
        consumption_col = format_info['consumption_col']
        standardized['consumption_kwh'] = pd.to_numeric(df[consumption_col], errors='coerce')
        
        # Convert from Wh to kWh if needed
        if standardized['consumption_kwh'].max() > 100:  # Likely in Wh
            standardized['consumption_kwh'] = standardized['consumption_kwh'] / 1000
        
        # Parse generation if available
        if format_info['generation_col'] and format_info['generation_col'] in df.columns:
            standardized['generation_kwh'] = pd.to_numeric(df[format_info['generation_col']], errors='coerce')
            if standardized['generation_kwh'].max() > 100:  # Convert Wh to kWh
                standardized['generation_kwh'] = standardized['generation_kwh'] / 1000
        else:
            standardized['generation_kwh'] = 0
        
        # Calculate net energy
        standardized['net_energy_kwh'] = standardized['consumption_kwh'] - standardized['generation_kwh']
        
        # Add time-based features
        standardized['hour'] = standardized['datetime'].dt.hour
        standardized['day_of_week'] = standardized['datetime'].dt.dayofweek
        standardized['month'] = standardized['datetime'].dt.month
        standardized['date'] = standardized['datetime'].dt.date
        
        return standardized
    
    def _validate_data_quality(self, df) -> Dict:
        """Validate data quality and completeness"""
        validation = {
            'total_records': len(df),
            'missing_consumption': df['consumption_kwh'].isna().sum(),
            'negative_consumption': (df['consumption_kwh'] < 0).sum(),
            'extreme_values': (df['consumption_kwh'] > 10).sum(),  # >10 kWh per 30min
            'date_gaps': self._check_date_gaps(df),
            'data_quality_score': 0
        }
        
        # Calculate quality score (0-100)
        completeness = (1 - validation['missing_consumption'] / validation['total_records']) * 100
        consistency = (1 - validation['negative_consumption'] / validation['total_records']) * 100
        reasonableness = (1 - validation['extreme_values'] / validation['total_records']) * 100
        
        validation['data_quality_score'] = (completeness + consistency + reasonableness) / 3
        
        return validation
    
    def _check_date_gaps(self, df) -> int:
        """Check for gaps in the time series data"""
        df_sorted = df.sort_values('datetime')
        time_diffs = df_sorted['datetime'].diff()
        expected_interval = pd.Timedelta(minutes=30)  # Assume 30-minute intervals
        gaps = (time_diffs > expected_interval * 1.5).sum()  # Allow 50% tolerance
        return gaps
    
    def calculate_patterns(self) -> Dict:
        """Calculate consumption patterns and statistics"""
        if self.data is None:
            raise ValueError("No data loaded. Call load_csv() first.")
        
        df = self.data
        
        # Hourly patterns
        hourly_patterns = df.groupby('hour').agg({
            'consumption_kwh': ['mean', 'std', 'max', 'min'],
            'generation_kwh': ['mean', 'std', 'max'],
            'net_energy_kwh': ['mean', 'std']
        }).round(4)
        
        # Daily patterns
        daily_patterns = df.groupby('date').agg({
            'consumption_kwh': 'sum',
            'generation_kwh': 'sum',
            'net_energy_kwh': 'sum'
        }).round(4)
        
        # Monthly patterns
        monthly_patterns = df.groupby('month').agg({
            'consumption_kwh': ['mean', 'sum'],
            'generation_kwh': ['mean', 'sum'],
            'net_energy_kwh': ['mean', 'sum']
        }).round(4)
        
        # Weekly patterns
        weekly_patterns = df.groupby('day_of_week').agg({
            'consumption_kwh': 'mean',
            'generation_kwh': 'mean',
            'net_energy_kwh': 'mean'
        }).round(4)
        
        # Summary statistics
        summary_stats = {
            'total_consumption_kwh': df['consumption_kwh'].sum(),
            'total_generation_kwh': df['generation_kwh'].sum(),
            'average_daily_consumption': daily_patterns['consumption_kwh'].mean(),
            'peak_consumption_hour': df.groupby('hour')['consumption_kwh'].mean().idxmax(),
            'peak_generation_hour': df.groupby('hour')['generation_kwh'].mean().idxmax(),
            'self_consumption_rate': (df['generation_kwh'].sum() / df['consumption_kwh'].sum()) * 100 if df['consumption_kwh'].sum() > 0 else 0
        }
        
        self.processed_data = {
            'hourly': hourly_patterns,
            'daily': daily_patterns,
            'monthly': monthly_patterns,
            'weekly': weekly_patterns,
            'summary': summary_stats
        }
        
        return self.processed_data


class RateAnalyzer:
    """Analyzes electricity rate structures and calculates costs"""
    
    def __init__(self):
        self.rate_structure = None
        
    def parse_rate_table(self, rate_data) -> Dict:
        """Parse user-provided rate table into internal format"""
        try:
            if isinstance(rate_data, str):
                # Parse JSON string
                rate_data = json.loads(rate_data)
            
            # Standardize rate structure
            standardized_rates = {}
            
            for period in rate_data:
                period_name = period['period'].lower()
                time_range = period['time']
                rate_cents = float(period['rate'])
                rate_euros = rate_cents / 100
                
                # Parse time ranges
                time_hours = self._parse_time_range(time_range)
                
                standardized_rates[period_name] = {
                    'rate_euros_per_kwh': rate_euros,
                    'rate_cents_per_kwh': rate_cents,
                    'hours': time_hours,
                    'time_description': time_range
                }
            
            self.rate_structure = standardized_rates
            
            return {
                'success': True,
                'rate_periods': len(standardized_rates),
                'rate_range': {
                    'min_rate': min([r['rate_cents_per_kwh'] for r in standardized_rates.values()]),
                    'max_rate': max([r['rate_cents_per_kwh'] for r in standardized_rates.values()])
                }
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Failed to parse rate table'
            }
    
    def _parse_time_range(self, time_str) -> List[int]:
        """Parse time range string into list of hours"""
        hours = []
        
        # Handle multiple time ranges separated by '/'
        ranges = time_str.split('/')
        
        for time_range in ranges:
            time_range = time_range.strip()
            
            # Parse "8am - 5pm" format
            if ' - ' in time_range:
                start_str, end_str = time_range.split(' - ')
                start_hour = self._parse_time_string(start_str.strip())
                end_hour = self._parse_time_string(end_str.strip())
                
                if start_hour <= end_hour:
                    hours.extend(range(start_hour, end_hour))
                else:
                    # Handle overnight ranges (e.g., 11pm - 2am)
                    hours.extend(range(start_hour, 24))
                    hours.extend(range(0, end_hour))
        
        return sorted(list(set(hours)))  # Remove duplicates and sort
    
    def _parse_time_string(self, time_str) -> int:
        """Parse time string to hour (24-hour format)"""
        time_str = time_str.lower().replace(' ', '')
        
        if 'am' in time_str:
            hour = int(time_str.replace('am', ''))
            return 0 if hour == 12 else hour
        elif 'pm' in time_str:
            hour = int(time_str.replace('pm', ''))
            return hour if hour == 12 else hour + 12
        else:
            return int(time_str)  # Assume 24-hour format
    
    def get_rate_for_hour(self, hour: int) -> Tuple[float, str]:
        """Get the electricity rate for a specific hour"""
        if not self.rate_structure:
            raise ValueError("No rate structure loaded")
        
        for period_name, period_data in self.rate_structure.items():
            if hour in period_data['hours']:
                return period_data['rate_euros_per_kwh'], period_name
        
        # Default to highest rate if no match found
        max_rate_period = max(self.rate_structure.items(), 
                            key=lambda x: x[1]['rate_euros_per_kwh'])
        return max_rate_period[1]['rate_euros_per_kwh'], max_rate_period[0]
    
    def calculate_current_costs(self, consumption_data) -> Dict:
        """Calculate current electricity costs based on consumption patterns"""
        if not self.rate_structure:
            raise ValueError("No rate structure loaded")
        
        hourly_costs = []
        total_cost = 0
        
        for hour in range(24):
            if hour in consumption_data['hourly'].index:
                consumption = consumption_data['hourly'].loc[hour, ('consumption_kwh', 'mean')]
                generation = consumption_data['hourly'].loc[hour, ('generation_kwh', 'mean')]
                net_consumption = max(0, consumption - generation)
                
                rate, period = self.get_rate_for_hour(hour)
                cost = net_consumption * rate
                
                hourly_costs.append({
                    'hour': hour,
                    'consumption_kwh': consumption,
                    'generation_kwh': generation,
                    'net_consumption_kwh': net_consumption,
                    'rate_euros_per_kwh': rate,
                    'rate_period': period,
                    'cost_euros': cost
                })
                
                total_cost += cost
        
        daily_cost = sum([h['cost_euros'] for h in hourly_costs])
        annual_cost = daily_cost * 365
        
        return {
            'hourly_breakdown': hourly_costs,
            'daily_cost': daily_cost,
            'annual_cost': annual_cost,
            'cost_by_period': self._calculate_cost_by_period(hourly_costs)
        }
    
    def _calculate_cost_by_period(self, hourly_costs) -> Dict:
        """Calculate costs broken down by rate period"""
        period_costs = {}
        
        for hour_data in hourly_costs:
            period = hour_data['rate_period']
            cost = hour_data['cost_euros']
            
            if period not in period_costs:
                period_costs[period] = {
                    'cost_euros': 0,
                    'consumption_kwh': 0,
                    'hours': []
                }
            
            period_costs[period]['cost_euros'] += cost
            period_costs[period]['consumption_kwh'] += hour_data['net_consumption_kwh']
            period_costs[period]['hours'].append(hour_data['hour'])
        
        return period_costs


class LoadShiftOptimizer:
    """Optimizes load shifting opportunities and calculates savings"""
    
    def __init__(self, consumption_data, rate_analyzer):
        self.consumption_data = consumption_data
        self.rate_analyzer = rate_analyzer
        self.appliance_profiles = self._define_appliance_profiles()
    
    def _define_appliance_profiles(self) -> Dict:
        """Define standard appliance profiles for Irish households"""
        return {
            'immersion_heater': {
                'name': 'Immersion Heater (Water Heating)',
                'daily_energy_kwh': 6.0,
                'typical_schedule_hour': 18,  # 6 PM
                'runtime_hours': 2.0,
                'flexibility': 'high',
                'shiftable_percentage': 0.8
            },
            'washing_machine': {
                'name': 'Washing Machine',
                'daily_energy_kwh': 1.0,
                'typical_schedule_hour': 19,  # 7 PM
                'runtime_hours': 1.5,
                'flexibility': 'very_high',
                'shiftable_percentage': 0.9
            },
            'dishwasher': {
                'name': 'Dishwasher',
                'daily_energy_kwh': 1.2,
                'typical_schedule_hour': 20,  # 8 PM
                'runtime_hours': 2.0,
                'flexibility': 'very_high',
                'shiftable_percentage': 0.9
            },
            'tumble_dryer': {
                'name': 'Tumble Dryer',
                'daily_energy_kwh': 1.3,
                'typical_schedule_hour': 21,  # 9 PM
                'runtime_hours': 1.5,
                'flexibility': 'high',
                'shiftable_percentage': 0.8
            },
            'ev_charging': {
                'name': 'Electric Vehicle Charging',
                'daily_energy_kwh': 8.0,
                'typical_schedule_hour': 18,  # 6 PM
                'runtime_hours': 4.0,
                'flexibility': 'very_high',
                'shiftable_percentage': 1.0,
                'usage_frequency': 0.5  # 3-4 times per week
            },
            'storage_heaters': {
                'name': 'Storage Heaters',
                'daily_energy_kwh': 6.0,
                'typical_schedule_hour': 19,  # 7 PM
                'runtime_hours': 2.0,
                'flexibility': 'very_high',
                'shiftable_percentage': 1.0,
                'seasonal': True,
                'usage_frequency': 0.6  # Winter months only
            }
        }
    
    def find_optimal_rate_periods(self) -> Dict:
        """Identify the best and worst rate periods for optimization"""
        rate_periods = {}
        
        for period_name, period_data in self.rate_analyzer.rate_structure.items():
            rate_periods[period_name] = {
                'rate_euros_per_kwh': period_data['rate_euros_per_kwh'],
                'hours': period_data['hours'],
                'time_description': period_data['time_description']
            }
        
        # Sort by rate to find cheapest and most expensive
        sorted_periods = sorted(rate_periods.items(), 
                              key=lambda x: x[1]['rate_euros_per_kwh'])
        
        cheapest_period = sorted_periods[0]
        most_expensive_period = sorted_periods[-1]
        
        return {
            'cheapest': {
                'name': cheapest_period[0],
                'rate': cheapest_period[1]['rate_euros_per_kwh'],
                'hours': cheapest_period[1]['hours']
            },
            'most_expensive': {
                'name': most_expensive_period[0],
                'rate': most_expensive_period[1]['rate_euros_per_kwh'],
                'hours': most_expensive_period[1]['hours']
            },
            'all_periods': rate_periods
        }
    
    def calculate_appliance_savings(self) -> List[Dict]:
        """Calculate savings potential for each appliance"""
        optimal_periods = self.find_optimal_rate_periods()
        cheapest_rate = optimal_periods['cheapest']['rate']
        
        appliance_savings = []
        
        for appliance_id, profile in self.appliance_profiles.items():
            # Current cost calculation
            current_hour = profile['typical_schedule_hour']
            current_rate, _ = self.rate_analyzer.get_rate_for_hour(current_hour)
            
            daily_energy = profile['daily_energy_kwh']
            shiftable_portion = profile['shiftable_percentage']
            
            # Calculate current and optimized costs
            current_daily_cost = daily_energy * current_rate
            
            shifted_energy = daily_energy * shiftable_portion
            remaining_energy = daily_energy - shifted_energy
            optimized_daily_cost = shifted_energy * cheapest_rate + remaining_energy * current_rate
            
            daily_savings = current_daily_cost - optimized_daily_cost
            annual_savings = daily_savings * 365
            
            # Adjust for usage frequency
            if 'usage_frequency' in profile:
                annual_savings *= profile['usage_frequency']
            
            # Calculate implementation details
            rate_differential = current_rate - cheapest_rate
            savings_percentage = (rate_differential / current_rate) * 100 if current_rate > 0 else 0
            
            appliance_savings.append({
                'appliance_id': appliance_id,
                'name': profile['name'],
                'daily_energy_kwh': daily_energy,
                'current_rate_euros_per_kwh': current_rate,
                'optimal_rate_euros_per_kwh': cheapest_rate,
                'rate_differential_euros_per_kwh': rate_differential,
                'shiftable_percentage': shiftable_portion,
                'daily_savings_euros': daily_savings,
                'annual_savings_euros': annual_savings,
                'savings_percentage': savings_percentage,
                'current_schedule_hour': current_hour,
                'optimal_schedule_hours': optimal_periods['cheapest']['hours'],
                'flexibility': profile['flexibility'],
                'implementation_difficulty': self._assess_implementation_difficulty(profile)
            })
        
        # Sort by annual savings (descending)
        appliance_savings.sort(key=lambda x: x['annual_savings_euros'], reverse=True)
        
        return appliance_savings
    
    def _assess_implementation_difficulty(self, profile) -> str:
        """Assess implementation difficulty for an appliance"""
        if profile['flexibility'] == 'very_high':
            return 'easy'
        elif profile['flexibility'] == 'high':
            return 'medium'
        else:
            return 'difficult'
    
    def generate_optimization_summary(self) -> Dict:
        """Generate comprehensive optimization summary"""
        appliance_savings = self.calculate_appliance_savings()
        optimal_periods = self.find_optimal_rate_periods()
        
        total_annual_savings = sum([a['annual_savings_euros'] for a in appliance_savings])
        
        # Implementation phases
        phases = self._create_implementation_phases(appliance_savings)
        
        return {
            'total_annual_savings_euros': total_annual_savings,
            'appliance_opportunities': appliance_savings,
            'optimal_rate_periods': optimal_periods,
            'implementation_phases': phases,
            'key_insights': self._generate_key_insights(appliance_savings, optimal_periods)
        }
    
    def _create_implementation_phases(self, appliance_savings) -> List[Dict]:
        """Create phased implementation plan"""
        phases = [
            {
                'phase': 1,
                'name': 'Quick Wins',
                'description': 'Zero-cost manual scheduling',
                'appliances': [],
                'investment_euros': 0,
                'timeline_weeks': 1
            },
            {
                'phase': 2,
                'name': 'Smart Controls',
                'description': 'Basic automation and timers',
                'appliances': [],
                'investment_euros': 200,
                'timeline_weeks': 4
            },
            {
                'phase': 3,
                'name': 'Advanced Systems',
                'description': 'Smart home integration',
                'appliances': [],
                'investment_euros': 800,
                'timeline_weeks': 12
            }
        ]
        
        # Assign appliances to phases based on implementation difficulty and savings
        for appliance in appliance_savings:
            if appliance['implementation_difficulty'] == 'easy' and appliance['annual_savings_euros'] > 50:
                phases[0]['appliances'].append(appliance)
            elif appliance['implementation_difficulty'] == 'medium':
                phases[1]['appliances'].append(appliance)
            else:
                phases[2]['appliances'].append(appliance)
        
        # Calculate phase savings
        for phase in phases:
            phase['annual_savings_euros'] = sum([a['annual_savings_euros'] for a in phase['appliances']])
            if phase['investment_euros'] > 0:
                phase['payback_months'] = (phase['investment_euros'] / phase['annual_savings_euros']) * 12 if phase['annual_savings_euros'] > 0 else float('inf')
        
        return phases
    
    def _generate_key_insights(self, appliance_savings, optimal_periods) -> List[str]:
        """Generate key insights from the analysis"""
        insights = []
        
        if appliance_savings:
            top_opportunity = appliance_savings[0]
            insights.append(f"Your biggest opportunity is {top_opportunity['name']} with €{top_opportunity['annual_savings_euros']:.0f} annual savings")
        
        rate_diff = optimal_periods['most_expensive']['rate'] - optimal_periods['cheapest']['rate']
        rate_multiplier = optimal_periods['most_expensive']['rate'] / optimal_periods['cheapest']['rate']
        insights.append(f"Your rate structure offers {rate_multiplier:.1f}x price difference (€{rate_diff:.4f}/kWh)")
        
        total_savings = sum([a['annual_savings_euros'] for a in appliance_savings])
        insights.append(f"Total optimization potential: €{total_savings:.0f} annually")
        
        easy_wins = [a for a in appliance_savings if a['implementation_difficulty'] == 'easy']
        if easy_wins:
            easy_savings = sum([a['annual_savings_euros'] for a in easy_wins])
            insights.append(f"Quick wins available: €{easy_savings:.0f} with minimal investment")
        
        return insights


class SustainabilityAnalyzer:
    """Calculates environmental impact and sustainability benefits"""
    
    def __init__(self):
        # Ireland grid carbon intensity by hour (gCO2/kWh)
        self.carbon_intensity_by_hour = {
            0: 320, 1: 310, 2: 300, 3: 295, 4: 300, 5: 310,
            6: 350, 7: 380, 8: 400, 9: 390, 10: 370, 11: 350,
            12: 280, 13: 260, 14: 250, 15: 240, 16: 260, 17: 290,
            18: 420, 19: 450, 20: 480, 21: 470, 22: 440, 23: 380
        }
    
    def calculate_carbon_reduction(self, optimization_results) -> Dict:
        """Calculate CO2 reduction from load shifting"""
        total_co2_reduction = 0
        appliance_co2_impacts = []
        
        for appliance in optimization_results['appliance_opportunities']:
            current_hour = appliance['current_schedule_hour']
            optimal_hours = appliance['optimal_schedule_hours']
            
            # Use average optimal hour for calculation
            optimal_hour = optimal_hours[len(optimal_hours)//2] if optimal_hours else 3
            
            current_carbon_intensity = self.carbon_intensity_by_hour[current_hour]
            optimal_carbon_intensity = self.carbon_intensity_by_hour[optimal_hour]
            
            shifted_energy_kwh = appliance['daily_energy_kwh'] * appliance['shiftable_percentage']
            annual_shifted_energy = shifted_energy_kwh * 365
            
            # Adjust for usage frequency if applicable
            if appliance['appliance_id'] in ['ev_charging', 'storage_heaters']:
                annual_shifted_energy *= 0.5  # Approximate usage frequency
            
            carbon_reduction_per_kwh = current_carbon_intensity - optimal_carbon_intensity
            annual_co2_reduction = (annual_shifted_energy * carbon_reduction_per_kwh) / 1000  # Convert to kg
            
            total_co2_reduction += annual_co2_reduction
            
            appliance_co2_impacts.append({
                'appliance': appliance['name'],
                'annual_co2_reduction_kg': annual_co2_reduction,
                'carbon_intensity_reduction_g_per_kwh': carbon_reduction_per_kwh
            })
        
        # Calculate environmental equivalents
        car_emissions_per_km = 120  # gCO2/km (average car)
        tree_co2_absorption = 22    # kg CO2/year per mature tree
        
        equivalent_car_km = (total_co2_reduction * 1000) / car_emissions_per_km
        equivalent_trees = total_co2_reduction / tree_co2_absorption
        
        return {
            'total_annual_co2_reduction_kg': total_co2_reduction,
            'total_annual_co2_reduction_tonnes': total_co2_reduction / 1000,
            'appliance_breakdown': appliance_co2_impacts,
            'environmental_equivalents': {
                'car_km_avoided': equivalent_car_km,
                'trees_planted_equivalent': equivalent_trees,
                'homes_powered_carbon_free': total_co2_reduction / 3500  # Average home emissions
            }
        }
    
    def calculate_grid_benefits(self, optimization_results) -> Dict:
        """Calculate grid system benefits"""
        total_peak_reduction = 0
        total_renewable_integration = 0
        
        # Calculate peak demand reduction (assume peak hours are 17-19)
        peak_hours = [17, 18]
        for appliance in optimization_results['appliance_opportunities']:
            if appliance['current_schedule_hour'] in peak_hours:
                daily_reduction = appliance['daily_energy_kwh'] * appliance['shiftable_percentage']
                total_peak_reduction += daily_reduction
        
        # Calculate renewable integration (energy shifted to low-carbon hours)
        for appliance in optimization_results['appliance_opportunities']:
            shifted_energy = appliance['daily_energy_kwh'] * appliance['shiftable_percentage']
            total_renewable_integration += shifted_energy
        
        annual_peak_reduction = total_peak_reduction * 365
        annual_renewable_integration = total_renewable_integration * 365
        
        return {
            'daily_peak_reduction_kwh': total_peak_reduction,
            'annual_peak_reduction_kwh': annual_peak_reduction,
            'annual_renewable_integration_kwh': annual_renewable_integration,
            'grid_stability_score': min(10, total_peak_reduction * 2),  # Arbitrary scoring
            'renewable_utilization_improvement_percent': (total_renewable_integration / 20) * 100  # Assume 20 kWh baseline
        }


class ReportGenerator:
    """Generates comprehensive analysis reports"""
    
    def __init__(self, analysis_results):
        self.results = analysis_results
    
    def generate_executive_summary(self) -> str:
        """Generate executive summary text"""
        optimization = self.results['optimization']
        sustainability = self.results['sustainability']
        
        total_savings = optimization['total_annual_savings_euros']
        co2_reduction = sustainability['carbon_reduction']['total_annual_co2_reduction_kg']
        top_opportunity = optimization['appliance_opportunities'][0] if optimization['appliance_opportunities'] else None
        
        summary = f"""
        ## Executive Summary
        
        Your energy optimization analysis reveals significant opportunities to reduce electricity costs and environmental impact.
        
        **Key Findings:**
        - **Annual Savings Potential:** €{total_savings:.0f}
        - **CO₂ Reduction:** {co2_reduction:.0f} kg annually ({co2_reduction/1000:.1f} tonnes)
        - **Top Opportunity:** {top_opportunity['name'] if top_opportunity else 'N/A'} (€{top_opportunity['annual_savings_euros']:.0f}/year)
        - **Environmental Equivalent:** {sustainability['carbon_reduction']['environmental_equivalents']['car_km_avoided']:.0f} km less driving per year
        
        **Implementation Strategy:**
        Your rate structure creates exceptional arbitrage opportunities. By shifting consumption from expensive peak hours to low-cost periods, you can achieve substantial savings while supporting Ireland's renewable energy transition.
        
        **Next Steps:**
        Start with zero-cost manual scheduling of flexible appliances, then gradually implement smart controls for automated optimization. The recommended phased approach ensures quick wins while building toward comprehensive energy management.
        """
        
        return summary.strip()
    
    def create_visualizations(self) -> Dict[str, str]:
        """Create base64-encoded visualization images"""
        visualizations = {}
        
        # Savings by appliance chart
        appliances = self.results['optimization']['appliance_opportunities']
        if appliances:
            fig, ax = plt.subplots(figsize=(10, 6))
            
            names = [a['name'][:20] for a in appliances[:7]]  # Top 7 appliances, truncate names
            savings = [a['annual_savings_euros'] for a in appliances[:7]]
            
            bars = ax.bar(names, savings, color='green', alpha=0.7)
            ax.set_title('Annual Savings Potential by Appliance', fontsize=14, fontweight='bold')
            ax.set_ylabel('Annual Savings (€)')
            ax.tick_params(axis='x', rotation=45)
            ax.grid(True, alpha=0.3)
            
            # Add value labels
            for bar, value in zip(bars, savings):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + max(savings)*0.01,
                       f'€{value:.0f}', ha='center', va='bottom', fontweight='bold')
            
            plt.tight_layout()
            
            # Convert to base64
            buffer = BytesIO()
            plt.savefig(buffer, format='png', dpi=150, bbox_inches='tight')
            buffer.seek(0)
            visualizations['savings_by_appliance'] = base64.b64encode(buffer.getvalue()).decode()
            plt.close()
        
        return visualizations
    
    def compile_full_report(self) -> Dict:
        """Compile complete analysis report"""
        return {
            'executive_summary': self.generate_executive_summary(),
            'optimization_results': self.results['optimization'],
            'sustainability_analysis': self.results['sustainability'],
            'visualizations': self.create_visualizations(),
            'generated_at': datetime.now().isoformat(),
            'report_version': '1.0'
        }


class EnergyAnalysisPipeline:
    """Main analysis pipeline orchestrating all components"""
    
    def __init__(self):
        self.processor = SmartMeterProcessor()
        self.rate_analyzer = RateAnalyzer()
        self.optimizer = None
        self.sustainability = SustainabilityAnalyzer()
        self.report_generator = None
    
    def run_full_analysis(self, csv_file, rate_table_json) -> Dict:
        """Run complete energy analysis pipeline"""
        try:
            results = {}
            
            # Step 1: Process smart meter data
            processing_result = self.processor.load_csv(csv_file)
            if not processing_result['success']:
                return {'success': False, 'error': processing_result['error']}
            
            consumption_patterns = self.processor.calculate_patterns()
            results['consumption_analysis'] = {
                'data_info': processing_result,
                'patterns': consumption_patterns
            }
            
            # Step 2: Analyze rate structure
            rate_result = self.rate_analyzer.parse_rate_table(rate_table_json)
            if not rate_result['success']:
                return {'success': False, 'error': rate_result['error']}
            
            current_costs = self.rate_analyzer.calculate_current_costs(consumption_patterns)
            results['cost_analysis'] = {
                'rate_info': rate_result,
                'current_costs': current_costs
            }
            
            # Step 3: Optimize load shifting
            self.optimizer = LoadShiftOptimizer(consumption_patterns, self.rate_analyzer)
            optimization_results = self.optimizer.generate_optimization_summary()
            results['optimization'] = optimization_results
            
            # Step 4: Calculate sustainability benefits
            carbon_analysis = self.sustainability.calculate_carbon_reduction(optimization_results)
            grid_benefits = self.sustainability.calculate_grid_benefits(optimization_results)
            results['sustainability'] = {
                'carbon_reduction': carbon_analysis,
                'grid_benefits': grid_benefits
            }
            
            # Step 5: Generate report
            self.report_generator = ReportGenerator(results)
            full_report = self.report_generator.compile_full_report()
            results['report'] = full_report
            
            return {
                'success': True,
                'results': results
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'Analysis pipeline failed'
            }


# Example usage and API endpoints for Flask/FastAPI integration
def create_flask_endpoints():
    """Example Flask endpoints for the SaaS platform"""
    
    from flask import Flask, request, jsonify
    from werkzeug.utils import secure_filename
    import os
    
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
    
    @app.route('/api/analyze', methods=['POST'])
    def analyze_energy_data():
        """Main analysis endpoint"""
        try:
            # Get uploaded file
            if 'smart_meter_file' not in request.files:
                return jsonify({'error': 'No file uploaded'}), 400
            
            file = request.files['smart_meter_file']
            if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400
            
            # Get rate table
            rate_table = request.form.get('rate_table')
            if not rate_table:
                return jsonify({'error': 'No rate table provided'}), 400
            
            # Run analysis
            pipeline = EnergyAnalysisPipeline()
            results = pipeline.run_full_analysis(file, rate_table)
            
            if results['success']:
                return jsonify(results['results'])
            else:
                return jsonify({'error': results['error']}), 400
                
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/api/health', methods=['GET'])
    def health_check():
        """Health check endpoint"""
        return jsonify({'status': 'healthy', 'version': '1.0'})
    
    return app

if __name__ == "__main__":
    # Example usage
    pipeline = EnergyAnalysisPipeline()
    
    # Example rate table (your actual rates)
    rate_table = [
        {"period": "Day", "time": "8am - 5pm / 7pm - 11pm", "rate": 33.51},
        {"period": "Night", "time": "11pm - 2am / 5am - 8am", "rate": 25.27},
        {"period": "Peak", "time": "5pm - 7pm", "rate": 46.73},
        {"period": "EV", "time": "2am - 5am", "rate": 8.54}
    ]
    
    print("EnergyOptimize Ireland - Analysis Engine Ready")
    print("Use this code as the foundation for your SaaS backend!")

