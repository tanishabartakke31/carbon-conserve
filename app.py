# Carbon Conserve 🌍
# Streamlit Carbon Footprint Tracker

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Always initialize session_state right after imports
if "data" not in st.session_state:
    st.session_state["data"] = []

# Define emission factors
EMISSION_FACTORS = {
    "India": {
        "Transportation": {
            "Air (Economy)": 0.15,   # kgCO2/km
            "Air (Business)": 0.4,   # kgCO2/km
            "Train": 0.03,           # kgCO2/km
            "Car": 0.11,             # kgCO2/km
            "Bus": 0.05              # kgCO2/km
        },
        "Electricity": 0.716,         # kgCO2/kWh
        "Diet": 3.75,                 # kgCO2/meal
        "Waste": 1.9375,              # kgCO2/kg
        "Clothing": 1.67,             # kgCO2/item
        "Plastic_Bottles": 0.05,      # kgCO2/bottle
        "Data_Center": 0.82,          # kgCO2/kWh
        "Methane_Food_Waste": 0.5,
        "Paper": 4.64 / 1000
    }
}

# Page Config
st.set_page_config(layout="wide", page_title="🌍 Carbon Conserve")

# Title
st.title("🌍 Carbon Conserve")

st.markdown("""
Welcome to **Carbon Conserve**!

Use this tool to calculate and track your personal carbon footprint.

Together, let's take steps toward sustainability!
""")

# Sidebar Recommendations
st.sidebar.subheader("♻ Recommendations")

st.sidebar.markdown("""
### Tips to Reduce Your Carbon Footprint

1. Use public transport or carpool.
2. Reduce electricity consumption.
3. Choose more plant-based meals.
4. Recycle and compost waste.
5. Avoid fast fashion.
6. Reduce single-use plastics.
7. Delete unused digital files regularly.
""")

# Step 1
st.subheader("Step 1: Enter Your Name and Month")

name = st.text_input(
    "Enter Your Name",
    placeholder="Type your name here"
)

month = st.selectbox(
    "Select Month",
    [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]
)

# Delete Data Button
if st.button("Delete Data for Selected Month"):

    before = len(st.session_state["data"])

    st.session_state["data"] = [
        entry for entry in st.session_state["data"]
        if entry["Month"] != month
    ]

    after = len(st.session_state["data"])

    if before > after:
        st.success(f"Data for {month} deleted successfully.")
    else:
        st.info(f"No data found for {month}.")

# Step 2
st.subheader("Step 2: Enter Your Data")

with st.form(key="input_form"):

    col1, col2 = st.columns(2)

    with col1:

        travel_mode = st.selectbox(
            "🚶 Travel Mode",
            [
                "Select",
                "Air (Economy)",
                "Air (Business)",
                "Train",
                "Car",
                "Bus"
            ]
        )

        travel_distance = st.slider(
            "🛤 Travel Distance (km)",
            0.0,
            5000.0
        )

        electricity = st.slider(
            "💡 Monthly Electricity Consumption (kWh)",
            0.0,
            1000.0
        )

        plastic_bottles = st.number_input(
            "🍼 Plastic bottles/cups used per month",
            min_value=0,
            step=1
        )

    with col2:

        clothing_items = st.number_input(
            "🛍 Clothing items purchased per month",
            min_value=0,
            step=1
        )

        meals_per_day = st.number_input(
            "🍽 Meals per day",
            min_value=1,
            step=1
        )

        waste = st.slider(
            "🗑 Weekly waste generated (kg)",
            0.0,
            100.0
        )

        gb_deleted = st.number_input(
            "📂 GB of unused files deleted",
            min_value=0.0,
            step=0.1
        )

    submitted = st.form_submit_button(
        "Calculate CO2 Emissions"
    )

# Calculations
if submitted:

    if not name:
        st.error("Please enter your name!")

    elif travel_mode == "Select":
        st.error("Please select a travel mode!")

    else:

        # Monthly conversions
        waste_monthly = waste * 4

        # Digital clean-up savings
        energy_saved = gb_deleted * 0.3

        co2_savings = round(
            energy_saved *
            EMISSION_FACTORS["India"]["Data_Center"] / 1000,
            3
        )

        # Emission Calculations
        travel_emissions = round(
            travel_distance *
            EMISSION_FACTORS["India"]["Transportation"][travel_mode] / 1000,
            3
        )

        electricity_emissions = round(
            electricity *
            EMISSION_FACTORS["India"]["Electricity"] / 1000,
            3
        )

        diet_emissions = round(
            meals_per_day *
            30 *
            EMISSION_FACTORS["India"]["Diet"] / 1000,
            3
        )

        waste_emissions = round(
            waste_monthly *
            EMISSION_FACTORS["India"]["Waste"] / 1000,
            3
        )

        clothing_emissions = round(
            clothing_items *
            EMISSION_FACTORS["India"]["Clothing"] / 1000,
            3
        )

        plastic_emissions = round(
            plastic_bottles *
            EMISSION_FACTORS["India"]["Plastic_Bottles"] / 1000,
            3
        )

        total_emissions = round(
            travel_emissions +
            electricity_emissions +
            diet_emissions +
            waste_emissions +
            clothing_emissions +
            plastic_emissions -
            co2_savings,
            3
        )

        # Check if entry exists
        existing = [
            entry for entry in st.session_state["data"]
            if entry["Month"] == month and entry["Name"] == name
        ]

        if not existing:

            st.session_state["data"].append({
                "Name": name,
                "Month": month,
                "Travel": travel_emissions,
                "Electricity": electricity_emissions,
                "Diet": diet_emissions,
                "Waste": waste_emissions,
                "Clothing": clothing_emissions,
                "Plastic": plastic_emissions,
                "Digital Clean-Up Savings": -co2_savings,
                "Total Emissions": total_emissions
            })

            st.success(
                f"🌍 Total Carbon Footprint for {name} in {month}: "
                f"{total_emissions} tonnes CO2/month"
            )

        else:
            st.warning(
                f"Data for {month} already exists for {name}. "
                f"Delete old data to add new data."
            )

        # Emissions Breakdown
        st.subheader("Breakdown of Your Emissions")

        col1, col2 = st.columns(2)

        with col1:
            st.info(f"🚶 Travel: {travel_emissions} tonnes CO2/month")
            st.info(f"💡 Electricity: {electricity_emissions} tonnes CO2/month")
            st.info(f"🍽 Diet: {diet_emissions} tonnes CO2/month")
            st.info(f"🗑 Waste: {waste_emissions} tonnes CO2/month")

        with col2:
            st.info(f"🛍 Clothing: {clothing_emissions} tonnes CO2/month")
            st.info(f"🍼 Plastic: {plastic_emissions} tonnes CO2/month")
            st.info(f"📂 Digital Savings: -{co2_savings} tonnes CO2/month")

        # Bar Chart
        labels = [
            "Travel",
            "Electricity",
            "Diet",
            "Waste",
            "Clothing",
            "Plastic",
            "Digital Savings"
        ]

        values = [
            travel_emissions,
            electricity_emissions,
            diet_emissions,
            waste_emissions,
            clothing_emissions,
            plastic_emissions,
            -co2_savings
        ]

        fig, ax = plt.subplots()

        ax.bar(labels, values)

        ax.set_ylabel("Emissions (tonnes CO2)")
        ax.set_title("Carbon Emissions Breakdown")

        plt.xticks(rotation=45)

        st.pyplot(fig)

# Dashboard
st.subheader("📊 Your Carbon Footprint Dashboard")

if st.session_state["data"]:

    df = pd.DataFrame(st.session_state["data"])

    st.dataframe(df)

    emission_cols = [
        "Travel",
        "Electricity",
        "Diet",
        "Waste",
        "Clothing",
        "Plastic",
        "Digital Clean-Up Savings"
    ]

    if "Month" in df and "Name" in df:
        df = df.set_index(["Month", "Name"])

    fig, ax = plt.subplots(figsize=(10, 6))

    df[emission_cols].plot(
        kind="bar",
        stacked=True,
        ax=ax
    )

    plt.title("Monthly Carbon Footprint Breakdown")
    plt.ylabel("Emissions (tonnes CO2/month)")
    plt.xticks(rotation=45)

    st.pyplot(fig)

else:
    st.info(
        "No carbon footprint data available yet."
    )