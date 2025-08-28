# app.py
import streamlit as st
import pandas as pd
import random
import time
import json
from functions.smart_meter_analysis import save_processed_readings
from functions.statistical_analysis import *
import plotly.express as px
import openai
import os
from openai import OpenAI

# --- Streamlit Page Configuration ---
# Setting the title and layout for the entire app.
st.set_page_config(
    page_title="MPRN File Analysis Demo",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Session State Initialization ---
# This is crucial for passing data between pages/re-runs in Streamlit.
# We initialize the state variables if they don't exist.
if 'mprn_file' not in st.session_state:
    st.session_state.mprn_file = None
if 'eircode' not in st.session_state:
    st.session_state.eircode = ""
if 'page' not in st.session_state:
    # Set the default page to the upload page
    st.session_state.page = "Upload & Input"
if 'ai_insights' not in st.session_state:
    st.session_state.ai_insights = None

# --- OpenAI API Integration ---
def get_ai_insights(csv_file_path, api_key):
    """
    Calls OpenAI API with smart meter data for AI-powered insights.
    
    Args:
        csv_file_path (str): Path to the processed CSV file
        api_key (str): OpenAI API key
    
    Returns:
        str: AI-generated insights or error message
    """
    try:
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        # Verify file exists and has content before processing
        if not os.path.exists(csv_file_path):
            return "❌ Error: Processed data file not found. Please run the analysis first."
        
        # Read and prepare the data with error handling
        try:
            df = pd.read_csv(csv_file_path)
            if df.empty:
                return "❌ Error: Processed data file is empty. Please reprocess your data."
        except pd.errors.EmptyDataError:
            return "❌ Error: Processed data file appears to be corrupted or empty. Please reprocess your data."
        
        df['datetime'] = pd.to_datetime(df['datetime'])
        
        # Get summary statistics for the prompt
        total_records = len(df)
        date_range = f"{df['datetime'].min().strftime('%Y-%m-%d')} to {df['datetime'].max().strftime('%Y-%m-%d')}"
        avg_consumption = df['consumption_kwh'].mean()
        avg_generation = df['generation_kwh'].mean()
        max_consumption = df['consumption_kwh'].max()
        max_generation = df['generation_kwh'].max()
        total_consumption = df['consumption_kwh'].sum()
        total_generation = df['generation_kwh'].sum()
        
        # Create aggregated data to send more representative info with fewer tokens
        # 1. Hourly patterns (24 values instead of thousands)
        hourly_pattern = df.groupby('hour').agg({
            'consumption_kwh': 'mean',
            'generation_kwh': 'mean'
        }).round(4)
        
        # 2. Daily patterns (7 values for days of week)
        daily_pattern = df.groupby('day_of_week').agg({
            'consumption_kwh': 'mean',
            'generation_kwh': 'mean'
        }).round(4)
        day_names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        daily_pattern.index = [day_names[i] for i in daily_pattern.index]
        
        # 3. Monthly aggregation (much fewer rows)
        monthly_pattern = df.groupby(['year', 'month']).agg({
            'consumption_kwh': ['sum', 'mean'],
            'generation_kwh': ['sum', 'mean']
        }).round(2)
        monthly_pattern.columns = ['cons_total', 'cons_avg', 'gen_total', 'gen_avg']
        
        # 4. Peak consumption and generation periods (top 5 each)
        top_consumption = df.nlargest(5, 'consumption_kwh')[['datetime', 'consumption_kwh', 'hour', 'day_of_week']].copy()
        top_consumption['datetime'] = top_consumption['datetime'].dt.strftime('%Y-%m-%d %H:%M')
        
        top_generation = df.nlargest(5, 'generation_kwh')[['datetime', 'generation_kwh', 'hour', 'day_of_week']].copy()
        top_generation['datetime'] = top_generation['datetime'].dt.strftime('%Y-%m-%d %H:%M')
        
        # Convert to compact string representations
        hourly_str = hourly_pattern.to_string(max_rows=24)
        daily_str = daily_pattern.to_string()
        monthly_str = monthly_pattern.to_string(max_rows=12)
        top_cons_str = top_consumption.to_string(index=False)
        top_gen_str = top_generation.to_string(index=False)
        
        # Calculate additional quantitative insights
        peak_hour = df.groupby('hour')['consumption_kwh'].mean().idxmax()
        lowest_hour = df.groupby('hour')['consumption_kwh'].mean().idxmin()
        peak_vs_low_diff = df.groupby('hour')['consumption_kwh'].mean().max() - df.groupby('hour')['consumption_kwh'].mean().min()
        
        # Weekend vs weekday analysis
        weekend_avg = df[df['day_of_week'].isin([5, 6])]['consumption_kwh'].mean()
        weekday_avg = df[df['day_of_week'].isin([0, 1, 2, 3, 4])]['consumption_kwh'].mean()
        
        # Monthly trends
        monthly_consumption = df.groupby(['year', 'month'])['consumption_kwh'].sum()
        highest_month = monthly_consumption.idxmax()
        lowest_month = monthly_consumption.idxmin()
        seasonal_variation = ((monthly_consumption.max() - monthly_consumption.min()) / monthly_consumption.mean()) * 100
        
        # Irish electricity rates for calculations (approximate 2024 rates)
        day_rate = 0.36  # €0.36/kWh day rate
        night_rate = 0.20  # €0.20/kWh night rate (23:00-08:00)
        
        # Calculate potential savings from time shifting
        night_hours = list(range(23, 24)) + list(range(0, 8))
        current_night_usage = df[df['hour'].isin(night_hours)]['consumption_kwh'].sum()
        current_day_usage = df[~df['hour'].isin(night_hours)]['consumption_kwh'].sum()
        
        # Potential savings if 20% of day usage shifted to night
        shiftable_usage = current_day_usage * 0.20
        potential_annual_savings = shiftable_usage * (day_rate - night_rate) * (365 / len(df['date'].unique()))
        
        # Create the quantitative demo prompt
        demo_prompt = f"""
        You are an expert energy analyst. Analyze this Irish household's {total_records:,} smart meter readings from {date_range}.

        **QUANTITATIVE ANALYSIS:**
        - Total Consumption: {total_consumption:.1f} kWh | Generation: {total_generation:.1f} kWh
        - Self-sufficiency: {(total_generation/total_consumption*100):.1f}% | Net import: {total_consumption - total_generation:.1f} kWh
        - Peak hour: {peak_hour}h ({df.groupby('hour')['consumption_kwh'].mean().iloc[peak_hour]:.4f} kWh avg)
        - Lowest hour: {lowest_hour}h ({df.groupby('hour')['consumption_kwh'].mean().iloc[lowest_hour]:.4f} kWh avg)
        - Peak-to-low variation: {peak_vs_low_diff:.4f} kWh ({(peak_vs_low_diff/df.groupby('hour')['consumption_kwh'].mean().mean()*100):.1f}% difference)
        - Weekend vs weekday usage: {weekend_avg:.4f} vs {weekday_avg:.4f} kWh ({((weekend_avg-weekday_avg)/weekday_avg*100):+.1f}%)
        - Seasonal variation: {seasonal_variation:.1f}% (High: {highest_month[0]}-{highest_month[1]:02d}, Low: {lowest_month[0]}-{lowest_month[1]:02d})
        - Current night usage (23h-8h): {(current_night_usage/total_consumption*100):.1f}% of total consumption

        **HOURLY PATTERNS (kWh averages):**
        {hourly_str}

        **DAILY PATTERNS:**
        {daily_str}

        **TOP CONSUMPTION PERIODS:**
        {top_cons_str}

        **ACTIONABLE RECOMMENDATIONS WITH NUMBERS:**

        1. **IMMEDIATE COST SAVINGS (Irish rates: Day €0.36/kWh, Night €0.20/kWh):**
           - Current potential: Shifting 20% of day usage to night rate could save €{potential_annual_savings:.0f}/year
           - Target: Move {shiftable_usage:.0f} kWh annually from day to night tariff
           - Best shift hours: {peak_hour}h-{peak_hour+2}h usage → 1h-6h (save €0.16/kWh)

        2. **SPECIFIC LOAD SHIFTING ACTIONS:**
           - Schedule dishwasher/washing machine for {lowest_hour}h-{lowest_hour+3}h (lowest consumption period)
           - EV charging: Start at 1h when usage drops to {df.groupby('hour')['consumption_kwh'].mean().iloc[1]:.4f} kWh
           - Heat pump/immersion: Run during {df.groupby('hour')['generation_kwh'].mean().idxmax()}h-{df.groupby('hour')['generation_kwh'].mean().idxmax()+2}h (peak generation)

        3. **SOLAR OPTIMIZATION TARGETS:**
           - Current export potential: {max(0, total_generation - total_consumption):.1f} kWh could be self-consumed
           - Peak generation at {df.groupby('hour')['generation_kwh'].mean().idxmax()}h ({df.groupby('hour')['generation_kwh'].mean().max():.4f} kWh)
           - Consumption during peak generation: {df[df['hour'] == df.groupby('hour')['generation_kwh'].mean().idxmax()]['consumption_kwh'].mean():.4f} kWh
           - Opportunity: Increase midday consumption by {df.groupby('hour')['generation_kwh'].mean().max() - df[df['hour'] == df.groupby('hour')['generation_kwh'].mean().idxmax()]['consumption_kwh'].mean():.4f} kWh

        4. **MONTHLY EFFICIENCY TARGETS:**
           - Reduce {highest_month[0]}-{highest_month[1]:02d} consumption by 15% (currently {monthly_consumption.iloc[monthly_consumption.argmax()]:.0f} kWh)
           - Target: {monthly_consumption.iloc[monthly_consumption.argmax()] * 0.85:.0f} kWh = €{(monthly_consumption.iloc[monthly_consumption.argmax()] * 0.15 * 0.36):.0f} monthly savings

        Provide specific, measurable actions with exact times, quantities, and savings calculations.
        """

        # Make the API call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert energy efficiency consultant specializing in Irish residential energy consumption and smart meter data analysis."},
                {"role": "user", "content": demo_prompt}
            ],
            max_tokens=800,
            temperature=0.7
        )
        
        return response.choices[0].message.content
        
    except FileNotFoundError:
        return "❌ Error: Could not find the processed data file. Please ensure the analysis has been run first."
    except openai.AuthenticationError:
        return "❌ Error: Invalid OpenAI API key. Please check your API key and try again."
    except openai.RateLimitError:
        return "❌ Error: OpenAI API rate limit exceeded. Please try again later."
    except Exception as e:
        return f"❌ Error calling OpenAI API: {str(e)}"


# --- Page 1: Upload & Input ---
def page_upload():
    """Renders the file upload and Eircode input page."""
    # Use a container to center the content and add a clean border
    with st.container(border=True):
        st.title("MPRN File Uploader")
        st.markdown("Please upload your MPRN file and enter the Eircode for analysis.")
        st.info("The analysis will be generated automatically after you upload a file and start the analysis.")

        # Use columns to create a two-column layout like the screenshot
        col1, col2 = st.columns([1, 1])

        with col1:
            st.subheader("Upload Files")
            st.markdown("Upload documents you want to share with your team")

            # Create a custom-styled file upload area using Markdown and CSS
            st.markdown(
                """
                <style>
                .upload-area {
                    border: 2px dashed #90EE90;
                    border-radius: 10px;
                    padding: 50px;
                    text-align: center;
                    background-color: #F8F8F8;
                    margin-top: 20px;
                }
                .upload-icon {
                    font-size: 48px;
                    color: #90EE90;
                }
                .upload-text {
                    font-size: 18px;
                    color: #888;
                }
                </style>
                <div class="upload-area">
                    <span class="upload-icon">📁</span>
                    <div class="upload-text">Drag and drop files here</div>
                    <div class="upload-text">- OR -</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # File Uploader component
            uploaded_file = st.file_uploader(
                "Upload MPRN File (e.g., CSV, XLSX)",
                type=['csv', 'xlsx'],
                label_visibility="hidden" # Hides the default label to use our custom one
            )
            # Update the session state with the uploaded file
            if uploaded_file:
                st.session_state.mprn_file = uploaded_file
                st.success("File uploaded successfully! 🎉")

        with col2:
            st.subheader("Uploaded Files")
            # Placeholder for displaying uploaded file status (optional, you can expand this)
            if st.session_state.mprn_file:
                st.success(f"File **{st.session_state.mprn_file.name}** uploaded.")
            else:
                st.info("No file uploaded yet.")

    # Eircode Input component moved below the main upload section for better layout
    st.text_input(
        "Enter Eircode (e.g., A65 F4E2)",
        st.session_state.eircode,
        key="eircode_input"
    )
    # Update the session state with the Eircode from the input widget
    st.session_state.eircode = st.session_state.eircode_input

    # Create a new container for the button to center it
    with st.container():
        st.markdown("<div style='text-align: center;'>", unsafe_allow_html=True)
        # Use a custom-styled button with a larger size and green color
        if st.button("Start Analysis", key="start_button"):
            if st.session_state.mprn_file and st.session_state.eircode:
                st.session_state.page = "Analysis & Insights"
                st.rerun()
            else:
                st.error("Please upload a file and enter a valid Eircode to proceed.")
        st.markdown("</div>", unsafe_allow_html=True)

# --- Page 2: Analysis & Insights ---
def page_analysis():
    """Renders the analysis and visualization page."""
    
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Go to", ["Upload & Input", "Analysis & Insights"], index=["Upload & Input", "Analysis & Insights"].index(st.session_state.page))
    st.session_state.page = page
    
    st.title("MPRN Analysis & Insights")

    if st.session_state.mprn_file is None or not st.session_state.eircode:
        st.warning("Please go back to the 'Upload & Input' page to upload a file and enter an Eircode first.")
        return

    st.info(f"Analysis for Eircode: **{st.session_state.eircode}**")
    
    with st.spinner("Running statistical analysis..."):
        time.sleep(1) # Simulate processing time

        # Preprocess and save the uploaded file
        save_processed_readings("data/HDF_calckWh_10008632585_21-08-2025.csv")
        
        # Load the processed data
        df = load_and_preprocess_data("data/processed_smart_meter_data.csv")
        
        # Get data from the functions
        daily_stats_data = get_daily_stats(df)
        hourly_patterns_data = get_hourly_patterns(df)
        weekly_patterns_data = get_weekly_patterns(df)
        monthly_seasonal_data = get_monthly_and_seasonal_stats(df)
        cost_implications_data = get_cost_implications(df)
        peak_demand_data = get_peak_demand_analysis(df)
        
        # This function is now empty as data is processed in-memory
        # save_analysis_results(...)

        st.success("Analysis complete! Results have been generated.")
        
        # --- AI Insights Section ---
        st.subheader("🤖 AI-Powered Insights")
        
        # API Key Input
        col1, col2 = st.columns([2, 1])
        with col1:
            api_key = st.text_input(
                "Enter your OpenAI API Key",
                type="password",
                help="Your API key is not stored and is only used for this session"
            )
        
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)  # Add some spacing
            get_insights_btn = st.button(
                "🔮 Get AI Insights",
                type="primary",
                help="Analyze your smart meter data with AI"
            )
        
        # Handle AI insights request
        if get_insights_btn:
            if not api_key:
                st.error("Please enter your OpenAI API key to get AI insights.")
            else:
                with st.spinner("🤖 AI is analyzing your energy data..."):
                    ai_response = get_ai_insights("data/processed_smart_meter_data.csv", api_key)
                    st.session_state.ai_insights = ai_response
                    
        # Display AI insights if available
        if st.session_state.ai_insights:
            with st.container(border=True):
                st.markdown("### 🎯 AI Analysis Results")
                st.markdown(st.session_state.ai_insights)
                
                # Add a button to clear insights
                if st.button("Clear AI Insights"):
                    st.session_state.ai_insights = None
                    st.rerun()
        
        # --- Display Key Metrics as "Tiles" ---
        st.subheader("Key Energy Metrics")
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(label="Total Consumption", value=f"{cost_implications_data['total_consumption']:.2f} kWh")
        
        with col2:
            st.metric(label="Total Generation", value=f"{cost_implications_data['total_generation']:.2f} kWh")

        with col3:
            st.metric(label="Self-Sufficiency Ratio", value=f"{cost_implications_data['self_sufficiency_ratio']:.2f}%")
            
        with col4:
            st.metric(label="Estimated Annual Savings", value=f"€{cost_implications_data['annual_savings']:.2f}")

        # --- Expander for detailed stats ---
        st.subheader("Detailed Analysis")
        
        # Daily Stats
        with st.expander("Daily Energy Statistics"):
            # Use a line chart to show daily consumption and generation trends
            daily_df = daily_stats_data['daily_stats_df'].reset_index()
            daily_df['date'] = pd.to_datetime(daily_df['date'])
            fig = px.line(
                daily_df,
                x='date',
                y=['daily_consumption', 'daily_generation'],
                title='Daily Consumption vs. Generation Over Time',
                labels={'value': 'Energy (kWh)', 'variable': 'Energy Type'},
                template='plotly_dark'
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(f"**Days with Net Generation:** {daily_stats_data['net_generation_days']} out of {daily_stats_data['total_days']} days analyzed.")

        # Hourly Patterns
        with st.expander("Hourly Usage Patterns"):
            # This section already used a bar chart, so we will keep it.
            st.write("Average hourly consumption and generation:")
            st.bar_chart(hourly_patterns_data['data'][['avg_consumption', 'avg_generation']])
            st.markdown(f"**Peak Consumption Hour:** {hourly_patterns_data['peak_consumption_hour']}h ({hourly_patterns_data['peak_consumption_value']:.2f} kWh)")
            st.markdown(f"**Peak Generation Hour:** {hourly_patterns_data['peak_generation_hour']}h ({hourly_patterns_data['peak_generation_value']:.2f} kWh)")
        
        # Weekly Patterns
        with st.expander("Weekly Usage Patterns"):
            # This section already used a bar chart, so we will keep it.
            st.write("Average consumption by day of the week:")
            st.bar_chart(weekly_patterns_data['consumption_kwh'])

        # Monthly and Seasonal Stats
        with st.expander("Monthly and Seasonal Breakdown"):
            # Use a bar chart for monthly consumption and generation
            st.write("Monthly Consumption, Generation and Self-Sufficiency:")
            monthly_df = monthly_seasonal_data['monthly_stats'].reset_index()
            monthly_df['year_month'] = monthly_df['year'].astype(str) + '-' + monthly_df['month'].astype(str)
            fig_monthly = px.bar(
                monthly_df,
                x='year_month',
                y=['consumption_kwh_sum', 'generation_kwh_sum'],
                title='Monthly Consumption vs. Generation',
                labels={'value': 'Energy (kWh)', 'variable': 'Energy Type', 'year_month': 'Year-Month'},
                template='plotly_dark'
            )
            st.plotly_chart(fig_monthly, use_container_width=True)
            
            # Use a line chart for monthly self-sufficiency
            st.write("Monthly Self-Sufficiency Ratio (%):")
            monthly_ss_df = monthly_seasonal_data['monthly_self_sufficiency'].reset_index()
            monthly_ss_df['year_month'] = monthly_ss_df['year'].astype(str) + '-' + monthly_ss_df['month'].astype(str)
            fig_ss = px.line(
                monthly_ss_df,
                x='year_month',
                y='self_sufficiency_ratio', # Updated column name here
                title='Monthly Self-Sufficiency Ratio',
                labels={'self_sufficiency_ratio': 'Self-Sufficiency (%)', 'year_month': 'Year-Month'},
                template='plotly_dark'
            )
            st.plotly_chart(fig_ss, use_container_width=True)

            # Use a bar chart for seasonal stats
            st.write("Seasonal Breakdown:")
            fig_seasonal = px.bar(
                monthly_seasonal_data['seasonal_stats'].reset_index(),
                x='season',
                y=['consumption_kwh_sum', 'generation_kwh_sum'],
                title='Average Seasonal Consumption vs. Generation',
                labels={'value': 'Energy (kWh)', 'variable': 'Energy Type', 'season': 'Season'},
                template='plotly_dark'
            )
            st.plotly_chart(fig_seasonal, use_container_width=True)

        # Peak Demand Analysis
        with st.expander("Peak Demand Analysis"):
            if peak_demand_data['top_consumption'].empty:
                st.warning("No data available to display peak consumption analysis. Please ensure a valid data file has been processed.")
            else:
                # Explicitly convert datetime to string to ensure correct plotting
                top_consumption_df = peak_demand_data['top_consumption'].sort_values(by='consumption_kwh', ascending=False)
                top_consumption_df['datetime_str'] = top_consumption_df['datetime'].dt.strftime('%Y-%m-%d %H:%M')
                
                st.write("Top 10 Highest Consumption Intervals:")
                fig_top_consumption = px.bar(
                    top_consumption_df,
                    x='datetime_str',
                    y='consumption_kwh',
                    title='Top 10 Highest Consumption Intervals',
                    labels={'consumption_kwh': 'Consumption (kWh)', 'datetime_str': 'Date & Time'},
                    template='plotly_dark'
                )
                # Explicitly set the x-axis to be categorical and sorted to force correct rendering
                fig_top_consumption.update_layout(xaxis={'categoryorder':'total descending'})
                st.plotly_chart(fig_top_consumption, use_container_width=True)
            
            if peak_demand_data['top_generation'].empty:
                st.warning("No data available to display peak generation analysis. Please ensure a valid data file has been processed.")
            else:
                # Explicitly convert datetime to string to ensure correct plotting
                top_generation_df = peak_demand_data['top_generation'].sort_values(by='generation_kwh', ascending=False)
                top_generation_df['datetime_str'] = top_generation_df['datetime'].dt.strftime('%Y-%m-%d %H:%M')

                st.write("Top 10 Highest Generation Intervals:")
                fig_top_generation = px.bar(
                    top_generation_df,
                    x='datetime_str',
                    y='generation_kwh',
                    title='Top 10 Highest Generation Intervals',
                    labels={'generation_kwh': 'Generation (kWh)', 'datetime_str': 'Date & Time'},
                    template='plotly_dark'
                )
                # Explicitly set the x-axis to be categorical and sorted to force correct rendering
                fig_top_generation.update_layout(xaxis={'categoryorder':'total descending'})
                st.plotly_chart(fig_top_generation, use_container_width=True)




# --- Main App Logic ---
if st.session_state.page == "Upload & Input":
    page_upload()
elif st.session_state.page == "Analysis & Insights":
    page_analysis()