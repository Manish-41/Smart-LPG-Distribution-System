import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

st.set_page_config(page_title="Smart LPG Distribution System", layout="wide")

st.title("🔥 Smart LPG Distribution & Booking Monitoring System")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

data_path = os.path.join(BASE_DIR, "C:/Users/manis/OneDrive/Desktop/LPG_Smart_Distribution_Project/lpg_smart_distribution.csv")

df = pd.read_csv(data_path)
st.subheader("Dataset Preview")
st.dataframe(df.head())
st.sidebar.header("Filter Controls")

area_filter = st.sidebar.selectbox(
    "Select Area",
    df["Area"].unique()
)

area_type_filter = st.sidebar.selectbox(
    "Area Type",
    df["Area_type"].unique()
)

household_range = st.sidebar.slider(
    "Household Members",
    int(df["Household_members"].min()),
    int(df["Household_members"].max()),
    (2,6)
)
filtered_df = df[
    (df["Area"] == area_filter) &
    (df["Area_type"] == area_type_filter) &
    (df["Household_members"].between(household_range[0], household_range[1]))
]

st.subheader("Filtered Data")
st.dataframe(filtered_df)
import matplotlib.pyplot as plt

st.subheader("📊 Household Size vs Booking Frequency")

fig = plt.figure(figsize=(5,3))

plt.scatter(
    df["Household_members"],
    df["Bookings_per_month"]
)

plt.xlabel("Household Members")
plt.ylabel("Bookings per Month")

st.pyplot(fig)
st.subheader("🚨 Suspicious LPG Booking Detection")

suspicious_users = df[df["Bookings_per_month"] > 4]

st.write("Consumers with unusually high booking frequency")

st.dataframe(suspicious_users)
st.subheader("📦 Area-wise LPG Demand")

area_demand = df.groupby("Area")["Bookings_per_month"].sum()

st.bar_chart(area_demand)
st.subheader("⚙️ Smart LPG Cylinder Distribution")

area_stock = df.groupby("Area")["Dealer_stock"].mean()

priority = area_demand / area_stock

distribution = pd.DataFrame({
    "Demand": area_demand,
    "Stock": area_stock,
    "Priority Score": priority
})

distribution = distribution.sort_values("Priority Score", ascending=False)

st.dataframe(distribution)
st.info("Areas with higher priority score should receive LPG cylinders first.")
st.subheader("🔍 Consumer Booking Pattern Analyzer")

household = st.number_input("Household Members", 1,10)

bookings = st.number_input("Bookings Per Month",1,10)

days_gap = st.number_input("Days Between Bookings",1,40)

delay = st.number_input("Delivery Delay Days",0,10)
if st.button("Analyze Booking Pattern"):

    if bookings > 5 and days_gap < 7:
        st.error("⚠ Suspicious Booking Pattern Detected")
    
    elif bookings > 3:
        st.warning("High LPG Usage Consumer")
    
    else:
        st.success("Normal Consumer Pattern")


model = joblib.load("models/demand_model.pkl")
if st.button("Predict LPG Demand"):

    input_data = [[household, days_gap, delay]]

    prediction = model.predict(input_data)

    st.success(f"Predicted Monthly LPG Demand: {prediction[0]:.2f}")
    col1, col2 = st.columns(2)

with col1:
    st.write("Demand Analysis")

with col2:
    st.write("Distribution Optimization")

    import os
import joblib
import streamlit as st

model_path = "models/demand_model.pkl"

if os.path.exists(model_path):
    model = joblib.load(model_path)
else:
    st.warning("Demand prediction model not found. Train the model first.")

    import os
import joblib
import streamlit as st

model_path = "models/demand_model.pkl"

if os.path.exists(model_path):

    try:
        model = joblib.load(model_path)
        st.success("Demand prediction model loaded")

    except Exception as e:
        st.error(f"Model loading failed: {e}")

else:
    st.warning("Demand model not found. Train the model first.")