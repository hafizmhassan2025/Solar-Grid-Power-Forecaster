
import streamlit as st

# Main Dashboard
st.title("☀️ Solar & Grid Power Generation Forecaster")
st.write("Smarter Energy. A Greener Tomorrow.")

user_name = st.session_state.get("user_name", "User")

st.info(f"Welcome, {user_name}! Here's your energy overview.")

st.divider()


# 1. Energy Overview
st.header("Energy Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("☀️ Solar Generation","450 MW","12%")

col2.metric("⚡ Grid Generation","720 MW","8%")

col3.metric("🔋 Total Generation","1,170 MW","10%")

col4.metric("🌡️ Average Temperature","24 °C","2%")

st.divider()


# 2. Energy Analytics
st.header("Energy Analytics")

tab1, tab2, tab3 = st.tabs([
    "Generation Comparison",
    "Power Trends",
    "Weather Analysis"
])

with tab1:
    st.subheader("Solar vs Grid Generation")

    generation_data = {
        "Solar": [350, 370, 410, 470, 550],
        "Grid": [550, 530, 580, 680, 770]
    }

    st.bar_chart(generation_data)

with tab2:
    st.subheader("Total Power Generation Trends")

    trend_data = {
        "Total Generation": [900, 950, 1080, 1180, 1320]
    }

    st.line_chart(trend_data)

with tab3:
    st.subheader("Weather Conditions")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Temperature Trends")

        temperature_data = {
            "Temperature": [22, 24, 26, 25, 28]
        }

        st.line_chart(temperature_data)

    with col2:
        st.write("Solar Irradiance")

        irradiance_data = {
            "Irradiance": [400, 500, 650, 530, 600]
        }

        st.area_chart(irradiance_data)


st.divider()


# 3. Power Generation Prediction
st.header("⚡ Power Generation Prediction")

st.write("Enter weather conditions to estimate power generation.")

col1, col2, col3 = st.columns(3)

with col1:
    temperature = st.slider(
        "Temperature (°C)",
        0, 50, 25
    )

with col2:
    irradiance = st.slider(
        "Solar Irradiance",
        0, 1000, 500
    )

with col3:
    wind_speed = st.slider(
        "Wind Speed (m/s)",
        0, 50, 10
    )


if st.button("Predict Power Generation", type="primary"):

    # Temporary simulated prediction
    prediction = (
        irradiance * 0.8
        - temperature * 2
        + wind_speed * 3
    )

    prediction = max(0, prediction)

    st.success("Prediction generated successfully!")

    st.metric(
        label="Predicted Power Generation",
        value=f"{prediction:.2f} MW"
    )

    st.warning(
        "This is a simulated prediction. "
        "A trained ML model will be integrated later."
    )


st.divider()

st.caption("Solar & Grid Power Generation Forecaster")
st.caption("Programming for AI - Semester Project")

#logout
if st.button("Logout"):
    st.session_state["logged_in"] = False
    st.session_state.pop("user_name", None)
    st.rerun()