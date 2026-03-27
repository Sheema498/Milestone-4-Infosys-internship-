import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_loader import load_logs

# Page config
st.set_page_config(
    page_title="Log Monitoring Dashboard",
    layout="wide"
)

# Title
st.title("🚀 High-Throughput Log Monitoring Dashboard")

# Load Data
@st.cache_data
def get_data():
    return load_logs("data/logs.csv")

df = get_data()

# Sidebar Filters
st.sidebar.header("🔍 Filters")

log_levels = st.sidebar.multiselect(
    "Select Log Level",
    options=df["level"].unique(),
    default=df["level"].unique()
)

services = st.sidebar.multiselect(
    "Select Service",
    options=df["service"].unique(),
    default=df["service"].unique()
)

# Apply Filters
filtered_df = df[
    (df["level"].isin(log_levels)) &
    (df["service"].isin(services))
]

# KPIs
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Logs", len(filtered_df))
col2.metric("Errors", len(filtered_df[filtered_df["level"] == "ERROR"]))
col3.metric("Warnings", len(filtered_df[filtered_df["level"] == "WARN"]))
col4.metric("Avg Response Time", f"{filtered_df['response_time'].mean():.2f} ms")

st.divider()

# Log Level Distribution
fig1 = px.pie(
    filtered_df,
    names="level",
    title="Log Level Distribution"
)
st.plotly_chart(fig1, use_container_width=True)

# Logs Over Time
fig2 = px.line(
    filtered_df,
    x="timestamp",
    y="response_time",
    color="service",
    title="Response Time Over Time"
)
st.plotly_chart(fig2, use_container_width=True)

# Errors Table
st.subheader("⚠️ Error Logs")

error_df = filtered_df[filtered_df["level"] == "ERROR"]

st.dataframe(error_df, use_container_width=True)

# Raw Data
with st.expander("📄 View Raw Logs"):
    st.dataframe(filtered_df, use_container_width=True)