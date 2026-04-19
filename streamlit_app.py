import sys
import os

# ✅ FIX: allow importing from src/
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd

from src.preprocessing import load_and_clean, add_features
from src.visualization import plot_temperature, plot_heatmap, plot_correlation
from src.anomaly_detection import zscore_anomaly

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(layout="wide", page_title="Climate Trend Analyzer")

st.title("🌍 Climate Trend Analyzer")

# -------------------------
# LOAD DATA
# -------------------------
df = load_and_clean("data/raw/climate_data.csv")
df = add_features(df)
df = zscore_anomaly(df)

# -------------------------
# SIDEBAR FILTERS
# -------------------------
st.sidebar.header("Filters")

year_range = st.sidebar.slider(
    "Select Year Range",
    int(df['Year'].min()),
    int(df['Year'].max()),
    (2005, 2015)
)

season = st.sidebar.multiselect(
    "Select Season",
    options=df['Season'].unique(),
    default=df['Season'].unique()
)

# Apply filters
filtered_df = df[
    (df['Year'] >= year_range[0]) &
    (df['Year'] <= year_range[1]) &
    (df['Season'].isin(season))
]

# -------------------------
# KPI SECTION
# -------------------------
st.subheader("Key Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg Temp", f"{filtered_df['Temperature'].mean():.2f} °C")
col2.metric("Max Temp", f"{filtered_df['Temperature'].max():.2f} °C")
col3.metric("Avg Rainfall", f"{filtered_df['Rainfall'].mean():.2f} mm")
col4.metric("Anomalies", int(filtered_df['anomaly_z'].sum()))

# -------------------------
# TEMPERATURE TREND
# -------------------------
st.subheader("Temperature Trend")
st.plotly_chart(plot_temperature(filtered_df), use_container_width=True)

# -------------------------
# HEATMAP
# -------------------------
st.subheader("Monthly Heatmap")
st.plotly_chart(plot_heatmap(filtered_df), use_container_width=True)

# -------------------------
# CORRELATION MATRIX
# -------------------------
st.subheader("Feature Correlation")
st.plotly_chart(plot_correlation(filtered_df), use_container_width=True)

# -------------------------
# ANOMALY VISUALIZATION
# -------------------------
st.subheader("Anomaly Detection")

st.line_chart(filtered_df[['Temperature', 'Temp_Rolling']])