import streamlit as st

# Website title
st.set_page_config(page_title="AI Weather Prediction Bot", page_icon="🌦️")

st.title("🌦️ AI Weather Prediction Bot")
st.write("Enter weather details to predict the weather.")

# User inputs
temperature = st.number_input(
    "Temperature (°C)", min_value=-50.0, max_value=60.0, value=23.0
)

humidity = st.number_input(
    "Humidity (%)", min_value=0, max_value=100, value=90
)

wind_speed = st.number_input(
    "Wind Speed (km/h)", min_value=0.0, max_value=300.0, value=15.0
)

# Prediction button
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
    st.write(f"Temperature: {temperature} °C")
    st.write(f"Humidity: {humidity}%")
    st.write(f"Wind Speed: {wind_speed} km/h")

    st.info(
        "This is an experimental rule-based estimate, "
        "not a scientifically validated weather forecast."
    )
import streamlit as st
# Custom website design
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #071A36, #123B65);
    color: white;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stNumberInput input {
    background-color: #EAF3FF;
    color: #071A36;
    border-radius: 10px;
}

.stButton button {
    background: #2196F3;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 25px;
    font-weight: 600;
}

.stButton button:hover {
    background: #00BCD4;
    color: white;
}
</style>
""", unsafe_allow_html=True)
