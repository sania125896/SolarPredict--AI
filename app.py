import streamlit as st
import pandas as pd
from auth import authentication_page

st.set_page_config(
    page_title="SolarPredict AI",
    page_icon="☀️",
    layout="wide"
)

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:

    authentication_page()
else:

    st.title("☀️ SolarPredict AI")
 # Load Solar Power Generation Dataset
generation_data = pd.read_csv("Plant_1_Generation_Data.csv")
weather_data = pd.read_csv("Plant_1_Weather_Sensor_Data.csv")

st.success("Solar datasets loaded successfully!")
st.write(generation_data.head())
st.write(weather_data.head())
st.subheader("AI-Based Solar Energy Production Prediction System")
st.success("You are successfully logged in!")

st.header("Solar Weather Data Input")

temperature = st.number_input(
        "Temperature (°C)",
        min_value=-10.0,
        max_value=60.0,
        value=25.0
    )

sunlight = st.number_input(
        "Solar Irradiance (W/m²)",
        min_value=0.0,
        max_value=1500.0,
        value=800.0
    )

humidity = st.slider(
        "Humidity (%)",
        min_value=0,
        max_value=100,
        value=50
    )

cloud_cover = st.slider(
        "Cloud Cover (%)",
        min_value=0,
        max_value=100,
        value=20
    )

if st.button("Submit Solar Data"):

        st.write("Entered Solar Data:")
        st.write("Temperature:", temperature, "°C")
        st.write("Solar Irradiance:", sunlight, "W/m²")
        st.write("Humidity:", humidity, "%")
        st.write("Cloud Cover:", cloud_cover, "%")

st.header("Solar Energy Production")
if "prediction_history" not in st.session_state:
    st.session_state["prediction_history"] = []
    st.session_state["temperature_history"] = st.session_state.get("temperature_history", [])
if st.button("Predict Solar Energy"):

        energy = sunlight * (1 - cloud_cover / 100) * 0.0002
        st.session_state["last_prediction"] = energy
        st.session_state["prediction_history"].append(energy)
        st.session_state["temperature_history"].append(temperature)
        st.success(
            f"Estimated Solar Energy Production: {energy:.2f} kWh"
        )
if "last_prediction" in st.session_state:
    st.subheader("Prediction History")
    st.write("Last Predicted Energy:", 
    st.session_state["last_prediction"], "kWh")
    for i, prediction in enumerate(st.session_state["prediction_history"], 1):
        st.write(f"Prediction {i}: {prediction:.3f} kWh")
    if st.session_state["prediction_history"]:
        chart_data = pd.DataFrame({
            "Temperature": st.session_state["temperature_history"],
            "Energy": st.session_state["prediction_history"]
        })

        st.subheader("Solar Energy Prediction Graph")
        st.line_chart(chart_data.set_index("Temperature"))
        if st.session_state["prediction_history"]:
         average_energy = sum(st.session_state["prediction_history"]) / len(st.session_state["prediction_history"])
         maximum_energy = max(st.session_state["prediction_history"])
        col1, col2, =st.columns(2) 
        col1.metric("Average Energy", f"{average_energy:.3f} kWh")
        col2.metric("Maximum Energy", f"{maximum_energy:.3f} kWh")
    if st.button("Clear Prediction History"):
         st.session_state["prediction_history"] = []
         st.session_state["temperature_history"] = []
         st.success("Prediction history cleared successfully!")
    if st.sidebar.button("Logout"):

        st.session_state["logged_in"] = False
        st.rerun()