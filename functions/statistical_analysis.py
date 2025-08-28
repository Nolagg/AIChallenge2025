# statistical_analysis.py

import pandas as pd
import numpy as np
import warnings

# Suppress all warnings
warnings.filterwarnings('ignore')

def load_and_preprocess_data(file_path):
    """
    Loads and preprocesses the smart meter data.

    Args:
        file_path (str): The path to the CSV file.

    Returns:
        pd.DataFrame: The preprocessed DataFrame.
    """
    # Change made here to read from the specified file path
    df = pd.read_csv(file_path)
    df['datetime'] = pd.to_datetime(df['datetime'])
    df['date'] = df['datetime'].dt.date
    df['hour'] = df['datetime'].dt.hour
    df['day_of_week'] = df['datetime'].dt.dayofweek
    df['month'] = df['datetime'].dt.month
    df['year'] = df['datetime'].dt.year
    return df

def get_daily_stats(df):
    """
    Calculates and returns daily consumption, generation, and net energy statistics.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        dict: A dictionary containing descriptive statistics.
    """
    daily_stats = df.groupby('date').agg({
        'consumption_kwh': ['sum', 'mean', 'max'],
        'generation_kwh': ['sum', 'mean', 'max'],
        'net_energy_kwh': ['sum', 'mean']
    }).round(3)
    
    daily_stats.columns = ['daily_consumption', 'avg_consumption_per_interval', 'max_consumption_interval',
                          'daily_generation', 'avg_generation_per_interval', 'max_generation_interval',
                          'daily_net_energy', 'avg_net_energy_per_interval']

    return {
        'consumption_desc': daily_stats['daily_consumption'].describe().to_dict(),
        'generation_desc': daily_stats['daily_generation'].describe().to_dict(),
        'net_energy_desc': daily_stats['daily_net_energy'].describe().to_dict(),
        'total_days': len(daily_stats),
        'net_generation_days': (daily_stats['daily_net_energy'] < 0).sum(),
        'daily_stats_df': daily_stats
    }

def get_hourly_patterns(df):
    """
    Calculates and returns average hourly patterns for consumption and generation.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        pd.DataFrame: A DataFrame with hourly patterns.
    """
    hourly_patterns = df.groupby('hour').agg({
        'consumption_kwh': ['mean', 'std'],
        'generation_kwh': ['mean', 'std'],
        'net_energy_kwh': 'mean'
    }).round(4)
    
    hourly_patterns.columns = ['avg_consumption', 'std_consumption', 'avg_generation', 'std_generation', 'avg_net_energy']
    
    peak_consumption_hour = hourly_patterns['avg_consumption'].idxmax()
    lowest_consumption_hour = hourly_patterns['avg_consumption'].idxmin()
    peak_generation_hour = hourly_patterns['avg_generation'].idxmax()
    
    return {
        'data': hourly_patterns,
        'peak_consumption_hour': int(peak_consumption_hour),
        'peak_consumption_value': hourly_patterns['avg_consumption'].max(),
        'lowest_consumption_hour': int(lowest_consumption_hour),
        'lowest_consumption_value': hourly_patterns['avg_consumption'].min(),
        'peak_generation_hour': int(peak_generation_hour),
        'peak_generation_value': hourly_patterns['avg_generation'].max()
    }

def get_weekly_patterns(df):
    """
    Calculates and returns average energy patterns by day of the week.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        pd.DataFrame: A DataFrame with weekly patterns.
    """
    day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    weekly_patterns = df.groupby('day_of_week').agg({
        'consumption_kwh': 'mean',
        'generation_kwh': 'mean',
        'net_energy_kwh': 'mean'
    }).round(4)
    
    weekly_patterns.index = day_names
    return weekly_patterns

def get_monthly_and_seasonal_stats(df):
    """
    Calculates and returns monthly and seasonal energy statistics.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        dict: A dictionary containing monthly and seasonal data.
    """
    monthly_stats = df.groupby(['year', 'month']).agg(
        consumption_kwh_sum=('consumption_kwh', 'sum'),
        generation_kwh_sum=('generation_kwh', 'sum'),
        net_energy_kwh_sum=('net_energy_kwh', 'sum')
    ).round(2)
    
    season_map = {12: 'Winter', 1: 'Winter', 2: 'Winter',
                  3: 'Spring', 4: 'Spring', 5: 'Spring',
                  6: 'Summer', 7: 'Summer', 8: 'Summer',
                  9: 'Autumn', 10: 'Autumn', 11: 'Autumn'}
    
    df['season'] = df['month'].map(season_map)
    seasonal_stats = df.groupby('season').agg(
        consumption_kwh_mean=('consumption_kwh', 'mean'),
        consumption_kwh_sum=('consumption_kwh', 'sum'),
        generation_kwh_mean=('generation_kwh', 'mean'),
        generation_kwh_sum=('generation_kwh', 'sum'),
        net_energy_kwh_mean=('net_energy_kwh', 'mean'),
        net_energy_kwh_sum=('net_energy_kwh', 'sum')
    ).round(3)
    
    # Updated to return a DataFrame with a named column for the ratio
    monthly_self_sufficiency = pd.DataFrame({
        'self_sufficiency_ratio': (monthly_stats['generation_kwh_sum'] / monthly_stats['consumption_kwh_sum'] * 100).round(1)
    })
    
    return {
        'monthly_stats': monthly_stats,
        'seasonal_stats': seasonal_stats,
        'monthly_self_sufficiency': monthly_self_sufficiency
    }

def get_cost_implications(df):
    """
    Calculates and returns estimated cost implications based on total consumption and generation.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        dict: A dictionary containing cost and savings data.
    """
    total_consumption = df['consumption_kwh'].sum()
    total_generation = df['generation_kwh'].sum()
    
    import_rate = 0.25
    export_rate = 0.15
    
    cost_without_solar = total_consumption * import_rate
    revenue_from_export = total_generation * export_rate
    actual_cost = (total_consumption - total_generation) * import_rate
    savings = cost_without_solar - actual_cost + revenue_from_export
    
    return {
        'total_consumption': total_consumption,
        'total_generation': total_generation,
        'net_total_kwh': total_consumption - total_generation,
        'self_sufficiency_ratio': (total_generation / total_consumption) * 100,
        'cost_without_solar': cost_without_solar,
        'revenue_from_export': revenue_from_export,
        'actual_net_cost': actual_cost,
        'total_savings': savings,
        'annual_savings': savings / 2
    }

def get_peak_demand_analysis(df):
    """
    Finds and returns intervals with the highest consumption and generation.

    Args:
        df (pd.DataFrame): The preprocessed DataFrame.

    Returns:
        dict: A dictionary containing top consumption and generation dataframes.
    """
    top_consumption = df.nlargest(10, 'consumption_kwh')[['datetime', 'consumption_kwh', 'hour', 'day_of_week']]
    top_generation = df.nlargest(10, 'generation_kwh')[['datetime', 'generation_kwh', 'hour', 'day_of_week']]
    
    return {
        'top_consumption': top_consumption,
        'top_generation': top_generation
    }

def save_analysis_results(daily_stats_df, hourly_patterns_df, weekly_patterns_df, monthly_stats_df, seasonal_stats_df):
    """
    Saves the aggregated data to CSV files.

    Args:
        daily_stats_df (pd.DataFrame): DataFrame with daily stats.
        hourly_patterns_df (pd.DataFrame): DataFrame with hourly patterns.
        weekly_patterns_df (pd.DataFrame): DataFrame with weekly patterns.
        monthly_stats_df (pd.DataFrame): DataFrame with monthly stats.
        seasonal_stats_df (pd.DataFrame): DataFrame with seasonal stats.
    """
    daily_stats_df.to_csv('data/daily_energy_stats.csv')
    hourly_patterns_df.to_csv('data/hourly_patterns.csv')
    weekly_patterns_df.to_csv('data/weekly_patterns.csv')
    monthly_stats_df.to_csv('data/monthly_stats.csv')
    seasonal_stats_df.to_csv('data/seasonal_stats.csv')
