import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://localhost:8000"

st.set_page_config(page_title="AgriPulse", page_icon="🌾", layout="wide")

# --- SESSION STATE ---
if "token" not in st.session_state:
    st.session_state.token = None

# --- AUTHENTICATION UI ---
if not st.session_state.token:
    st.title("🌾 AgriPulse Intelligence System")
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    
    with tab1:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            res = requests.post(f"{API_URL}/auth/login", data={"username": email, "password": password})
            if res.status_code == 200:
                st.session_state.token = res.json().get("access_token")
                st.success("Logged in successfully!")
                st.rerun()
            else:
                st.error("Invalid credentials")
                
    with tab2:
        reg_name = st.text_input("Full Name")
        reg_email = st.text_input("New Email")
        reg_pass = st.text_input("New Password", type="password")
        if st.button("Register"):
            res = requests.post(f"{API_URL}/auth/register", json={"name": reg_name, "email": reg_email, "password": reg_pass})
            if res.status_code == 200: st.success("Registration successful! Please login.")
            else: st.error(res.json().get("detail"))

# --- MAIN DASHBOARD ---
if st.session_state.token:
    headers = {"Authorization": f"Bearer {st.session_state.token}"}
    user_info = requests.get(f"{API_URL}/auth/me", headers=headers).json()
    
    st.sidebar.title(f"Welcome, {user_info['name']}")
    if st.sidebar.button("Logout"):
        st.session_state.token = None
        st.rerun()

    menu = st.sidebar.radio("Navigation", ["Dashboard", "My Plots", "Intelligence & Predictions"])

    if menu == "Dashboard":
        st.header("🏠 Global Dashboard")
        st.markdown("Monitor your overall farm health and historical trends.")
        
        # Dummy Historical Data Visualization
        df = pd.DataFrame({
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "Average Soil pH": [6.5, 6.4, 6.6, 6.8, 6.7, 6.5],
            "Yield (tons)": [4.2, 4.3, 4.1, 4.5, 4.8, 5.0]
        })
        col1, col2 = st.columns(2)
        with col1:
            fig1 = px.line(df, x="Month", y="Average Soil pH", title="Soil pH Trends")
            st.plotly_chart(fig1, use_container_width=True)
        with col2:
            fig2 = px.bar(df, x="Month", y="Yield (tons)", title="Historical Yield Analysis")
            st.plotly_chart(fig2, use_container_width=True)

    elif menu == "My Plots":
        st.header("📍 Manage Plots")
        st.info("Direct Database Integration would fetch plots here. (Mocked for UI display)")
        
        with st.form("add_plot_form"):
            st.subheader("Add New Plot")
            name = st.text_input("Plot Name (e.g., North Field)")
            col1, col2, col3 = st.columns(3)
            lat = col1.number_input("Latitude", format="%.6f")
            lon = col2.number_input("Longitude", format="%.6f")
            area = col3.number_input("Area (Hectares)", min_value=0.1)
            if st.form_submit_button("Save Plot"):
                st.success(f"Plot '{name}' added successfully!")

    elif menu == "Intelligence & Predictions":
        st.header("🧠 Hyper-Local Intelligence")
        
        # Assuming Plot ID 1 exists for demonstration
        plot_id = st.number_input("Enter Plot ID to analyze", min_value=1, value=1)
        
        if st.button("Generate Intelligence Report"):
            with st.spinner("Analyzing soil, weather, and historical data..."):
                res = requests.get(f"{API_URL}/predict/dashboard/{plot_id}", headers=headers)
                
                if res.status_code == 200:
                    data = res.json()
                    
                    st.subheader(f"📅 Season: {data['current_season']}")
                    
                    # Top Metrics
                    c1, c2, c3 = st.columns(3)
                    c1.metric("Predicted Yield", f"{data['yield_prediction_tons_per_ha']} tons/ha")
                    c2.metric("Disease Risk", f"{data['disease_risk_percentage']}%")
                    c3.metric("Recommended Crop", f"🌾 {data['recommended_crop']}")

                    # Alert System
                    if data['disease_risk_percentage'] > 70:
                        st.error("🚨 HIGH DISEASE RISK DETECTED. Immediate fungicide application recommended.")
                    elif data['disease_risk_percentage'] > 40:
                        st.warning("⚠️ Moderate disease risk. Monitor crop closely.")
                    else:
                        st.success("✅ Crop health looks optimal.")

                    # Details
                    st.divider()
                    col_w, col_s = st.columns(2)
                    with col_w:
                        st.markdown("### 🌦️ Live Weather Data")
                        st.write(f"**Temperature:** {data['weather_data']['temp']} °C")
                        st.write(f"**Humidity:** {data['weather_data']['humidity']} %")
                        st.write(f"**Rainfall (est):** {data['weather_data']['rainfall']} mm")
                    
                    with col_s:
                        st.markdown("### 🟤 Latest Soil Metrics")
                        st.write(f"**Nitrogen (N):** {data['soil_data']['N']}")
                        st.write(f"**Phosphorus (P):** {data['soil_data']['P']}")
                        st.write(f"**Potassium (K):** {data['soil_data']['K']}")
                        st.write(f"**pH Level:** {data['soil_data']['pH']}")

                else:
                    st.error(f"Error: {res.json().get('detail', 'Unknown error')}")