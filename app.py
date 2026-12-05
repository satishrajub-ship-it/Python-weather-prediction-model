import streamlit as st

st.set_page_config(
    page_title="AI Weather Prediction Bot",
    page_icon="🌦️"
)

# Keep the existing Dusk Gradient Background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #86CFA5,
        #A78BFA,
        #1D4ED8,
        #DC2626,
        #F97316,
        #FACC15,
        #9F1239,
        #0F766E,
        #DC2626
    );
    background-attachment: fixed;
}

h1, h2, h3, p, label, .stMarkdown {
    color: #40E0D0 !important;
}

.stNumberInput input {
    background-color: rgba(255,255,255,0.92);
    color: #172033 !important;
    border-radius: 10px;
}

.stButton button {
    background: linear-gradient(
        90deg, #A78BFA, #DB2777, #F97316
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton button:hover {
    border: 2px solid white;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🌦️ AI Weather Prediction Bot")
st.write("Enter the current weather details below.")

st.subheader("🌡️ Enter Weather Details")

temperature = st.number_input(
    "🌡️ Temperature (°C)",
    min_value=-10.0,
    max_value=60.0,
    value=23.0,
    help="Enter temperature in degrees Celsius."
)

humidity = st.number_input(
    "💧 Humidity (%)",
    min_value=0,
    max_value=100,
    value=90,
    help="Enter humidity from 0% to 100%."
)

wind_speed = st.number_input(
    "💨 Wind Speed (km/h)",
    min_value=0.0,
    max_value=300.0,
    value=15.0,
    help="Enter wind speed in kilometres per hour."
)

if st.button("Predict Weather"):

    if humidity >= 85 and temperature <= 25:
        prediction = "🌧️ Rainy Weather"

    elif humidity >= 70 and temperature > 25:
        prediction = "☁️ Cloudy Weather"

    elif wind_speed >= 40:
        prediction = "💨 Windy Weather"

    elif temperature >= 35 and humidity < 60:
        prediction = "☀️ Hot and Sunny Weather"

    elif temperature >= 20 and humidity < 70:
        prediction = "🌤️ Clear Weather"

    else:
        prediction = "⛅ Partly Cloudy Weather"

    st.subheader("Prediction Result")
    st.success(prediction)

    st.write("### Input Details")
    st.write(f"🌡️ Temperature: {temperature} °C")
    st.write(f"💧 Humidity: {humidity}%")
    st.write(f"💨 Wind Speed: {wind_speed} km/h")

    st.info(
        "This is an experimental rule-based estimate, "
        "not a scientifically validated weather forecast."
    )
