import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_KEY = "e8f8cb82156985648db25bcbac9957b4"

st.title("🌍 Real-Time Air Quality Monitor")
st.write("Enter a city name to check its current Air Quality Index (AQI).")

city = st.text_input("Enter City Name")
st.subheader(f"Air Quality in {city.title()}")

if city:

    # Step 1: Get latitude and longitude of the city
    geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    geo_data = requests.get(geo_url).json()

    if len(geo_data) > 0:
        lat = geo_data[0]["lat"]
        lon = geo_data[0]["lon"]

        # Step 2: Get AQI data
        aqi_url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={API_KEY}"
        aqi_data = requests.get(aqi_url).json()

        aqi = aqi_data["list"][0]["main"]["aqi"]
        components = aqi_data["list"][0]["components"]

        st.subheader(f"AQI Level: {aqi}")

        # AQI Status
        if aqi == 1:
            st.success("Good Air Quality")
        elif aqi == 2:
            st.info("Fair Air Quality")
        elif aqi == 3:
            st.warning("Moderate Pollution")
        elif aqi == 4:
            st.error("Poor Air Quality")
        else:
            st.error("Very Poor Air Quality")

        # Display pollutant table
        st.write("### Pollutant Levels")
        df = pd.DataFrame(components.items(), columns=["Pollutant", "Value"])
        st.dataframe(df)

        # Graph visualization
        fig, ax = plt.subplots()
        ax.bar(df["Pollutant"], df["Value"])
        ax.set_ylabel("Concentration")
        ax.set_title("Air Pollution Components")

        st.pyplot(fig)

    else:
        st.error("City not found. Please try another city.")