import streamlit as st
import pandas as pd

from src.analytics.analysis import load_metrics, analyze_metrics

st.set_page_config(
    page_title="Data Center Energy & Water Monitoring",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 Data Center Energy & Water Monitoring")
st.caption("Energy efficiency, water consumption and estimated CO₂ emissions")

# Load and analyze data
df = load_metrics()
df = analyze_metrics(df)

# KPI calculations
avg_pue = df["pue"].mean()
avg_wue = df["wue"].mean()
total_energy = df["total_facility_energy_kwh"].sum()
total_water = df["water_consumption_liters"].sum()
total_co2 = df["estimated_co2_kg"].sum()

# KPI cards
col1, col2, col3, col4 = st.columns(4)

col1.metric("Average PUE", f"{avg_pue:.3f}")
col2.metric("Average WUE", f"{avg_wue:.3f}")
col3.metric("Total Energy", f"{total_energy:,.1f} kWh")
col4.metric("Estimated CO₂", f"{total_co2:,.1f} kg")

st.divider()

# Energy consumption chart
st.subheader("Energy Consumption")

st.line_chart(
    df.set_index("recorded_at")[
        ["it_energy_kwh", "total_facility_energy_kwh"]
    ]
)

# Water consumption chart
st.subheader("Water Consumption")

st.line_chart(
    df.set_index("recorded_at")[["water_consumption_liters"]]
)

# PUE and WUE chart
st.subheader("Efficiency Metrics")

st.line_chart(
    df.set_index("recorded_at")[["pue", "wue"]]
)

# CO2 chart
st.subheader("Estimated CO₂ Emissions")

st.bar_chart(
    df.set_index("recorded_at")[["estimated_co2_kg"]]
)

# Raw data
with st.expander("View underlying data"):
    st.dataframe(df, use_container_width=True)

st.caption(
    "Note: All measurements are simulated. "
    "The CO₂ emission factor is illustrative (0.4 kg CO₂/kWh)."
)