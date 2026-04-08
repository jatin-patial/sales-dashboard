import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Sales Analytics Dashboard")

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("data/sales.csv")

# -----------------------------
# FILTERS
# -----------------------------
st.sidebar.header("🔎 Filters")

day_filter = st.sidebar.multiselect(
    "Select Day",
    options=df["day"].unique(),
    default=df["day"].unique()
)

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=df["sex"].unique(),
    default=df["sex"].unique()
)

time_filter = st.sidebar.multiselect(
    "Select Time",
    options=df["time"].unique(),
    default=df["time"].unique()
)

# Apply filters
filtered_df = df[
    (df["day"].isin(day_filter)) &
    (df["sex"].isin(gender_filter)) &
    (df["time"].isin(time_filter))
]

# -----------------------------
# KPI METRICS
# -----------------------------
total_sales = filtered_df["total_bill"].sum()
total_profit = filtered_df["tip"].sum()
avg_order = filtered_df["total_bill"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"{total_sales:.2f}")
col2.metric("📈 Total Profit", f"{total_profit:.2f}")
col3.metric("📊 Avg Order Value", f"{avg_order:.2f}")

st.markdown("---")

# -----------------------------
# CHARTS
# -----------------------------

# Revenue by Day
st.subheader("📊 Revenue by Day")
rev_day = filtered_df.groupby("day")["total_bill"].sum()

fig1, ax1 = plt.subplots()
rev_day.plot(kind="bar", ax=ax1)
ax1.set_xlabel("Day")
ax1.set_ylabel("Revenue")
st.pyplot(fig1)

# Profit Trend
st.subheader("📈 Profit Trend")
profit_day = filtered_df.groupby("day")["tip"].sum()

fig2, ax2 = plt.subplots()
profit_day.plot(kind="line", marker="o", ax=ax2)
ax2.set_xlabel("Day")
ax2.set_ylabel("Profit")
st.pyplot(fig2)

# -----------------------------
# SEGMENTATION
# -----------------------------
st.subheader("🎯 Customer Segmentation")

filtered_df["customer_type"] = filtered_df["total_bill"].apply(
    lambda x: "High Value" if x > 30 else "Low Value"
)

seg = filtered_df["customer_type"].value_counts()

fig3, ax3 = plt.subplots()
seg.plot(kind="pie", autopct="%1.1f%%", ax=ax3)
ax3.set_ylabel("")
st.pyplot(fig3)

# -----------------------------
# DATA TABLE
# -----------------------------
st.subheader("📄 Raw Data")
st.dataframe(filtered_df)