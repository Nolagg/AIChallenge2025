import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')


def save_processed_readings(filename):
# Set up plotting style
    plt.style.use('default')
    sns.set_palette("husl")

    print("Loading smart meter data...")

    # Load the data
    df = pd.read_csv(filename)

    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    print("\nFirst few rows:")
    print(df.head())

    # Data cleaning and preprocessing
    print("\n" + "="*50)
    print("DATA PREPROCESSING")
    print("="*50)

    # Convert datetime
    df['datetime'] = pd.to_datetime(df['Read Date and End Time'], format='%d-%m-%Y %H:%M')

    # Separate import and export data
    df_import = df[df['Read Type'] == 'Active Import Interval (kWh)'].copy()
    df_export = df[df['Read Type'] == 'Active Export Interval (kWh)'].copy()

    print(f"Import records: {len(df_import)}")
    print(f"Export records: {len(df_export)}")

    # Basic statistics
    print(f"\nDate range: {df['datetime'].min()} to {df['datetime'].max()}")
    print(f"Total duration: {(df['datetime'].max() - df['datetime'].min()).days} days")

    # Check for missing values
    print(f"\nMissing values:")
    print(df.isnull().sum())

    # Basic statistics for energy values
    print(f"\nEnergy consumption (Import) statistics:")
    print(df_import['Read Value'].describe())

    print(f"\nEnergy generation (Export) statistics:")
    print(df_export['Read Value'].describe())

    # Check data quality
    print(f"\nData quality checks:")
    print(f"Zero consumption readings: {(df_import['Read Value'] == 0).sum()} ({(df_import['Read Value'] == 0).mean()*100:.1f}%)")
    print(f"Zero generation readings: {(df_export['Read Value'] == 0).sum()} ({(df_export['Read Value'] == 0).mean()*100:.1f}%)")

    # Create combined dataset for analysis
    print("\nCreating combined dataset...")

    # Merge import and export data on datetime
    df_combined = pd.merge(
        df_import[['datetime', 'Read Value']].rename(columns={'Read Value': 'consumption_kwh'}),
        df_export[['datetime', 'Read Value']].rename(columns={'Read Value': 'generation_kwh'}),
        on='datetime',
        how='outer'
    ).fillna(0)

    # Calculate net energy (positive = net consumption, negative = net generation)
    df_combined['net_energy_kwh'] = df_combined['consumption_kwh'] - df_combined['generation_kwh']

    # Add time-based features
    df_combined['date'] = df_combined['datetime'].dt.date
    df_combined['hour'] = df_combined['datetime'].dt.hour
    df_combined['day_of_week'] = df_combined['datetime'].dt.dayofweek
    df_combined['month'] = df_combined['datetime'].dt.month
    df_combined['year'] = df_combined['datetime'].dt.year
    df_combined['quarter'] = df_combined['datetime'].dt.quarter

    print(f"Combined dataset shape: {df_combined.shape}")
    print(f"Date range: {df_combined['datetime'].min()} to {df_combined['datetime'].max()}")

    # Save processed data
    df_combined.to_csv('data/processed_smart_meter_data.csv', index=False)
    print("\nProcessed data saved to: data/processed_smart_meter_data.csv")

    print("\nFirst few rows of processed data:")
    print(df_combined.head(10))

