
import os
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HimaGuard AI Dashboard",
    page_icon="🏔️",
    layout="wide"
)

# Local development and online deployment support
API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .stApp {
        background-color: #071426;
        color: white;
    }

    h1, h2, h3, p, label {
        color: white !important;
    }

    div[data-testid="stMetric"] {
        background-color: #10243d;
        border: 1px solid #17618a;
        padding: 18px;
        border-radius: 12px;
    }

    .risk-card {
        background-color: #10243d;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #17618a;
        text-align: center;
    }

    .footer {
        text-align: center;
        color: #9bb0c8;
        padding: 20px;
        font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

if "risk_history" not in st.session_state:
    st.session_state.risk_history = []


# ==========================================
# API FUNCTIONS
# ==========================================

def check_api():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.RequestException:
        return False


def get_prediction(scenario):
    response = requests.get(
        f"{API_URL}/predict",
        params={"scenario": scenario},
        timeout=15
    )

    response.raise_for_status()

    return response.json()


def get_saved_alerts():
    response = requests.get(
        f"{API_URL}/alerts",
        timeout=10
    )

    response.raise_for_status()

    return response.json()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🏔️ HimaGuard AI")

st.sidebar.caption(
    "Mountain Landslide Early Warning System"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Sensor Data",
        "Risk Analytics"
    ]
)

st.sidebar.divider()

api_online = check_api()

if api_online:
    st.sidebar.success("API System Online")
else:
    st.sidebar.error("API Offline")

st.sidebar.caption(
    "Monitoring Region: Rasuwa / Bhote Koshi, Nepal"
)

st.sidebar.caption("Data Mode: SIMULATED")


# ==========================================
# HEADER
# ==========================================

st.title("🏔️ HimaGuard AI Dashboard")

st.caption("Monitor • Analyze • Early Warning")

st.markdown(
    "**Monitoring Region:** Rasuwa / Bhote Koshi, Nepal"
)

st.divider()


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.subheader("Scenario Simulation")

    col1, col2 = st.columns([2, 1])

    with col1:
        scenario = st.selectbox(
            "Select Monitoring Scenario",
            ["low", "moderate", "high", "critical"],
            index=1
        )

    with col2:
        st.write("")
        st.write("")

        run_button = st.button(
            "▶ Run Simulation",
            use_container_width=True
        )

    if run_button:

        if not api_online:
            st.error(
                "FastAPI backend is offline. "
                "Please check the backend service."
            )

        else:
            try:
                with st.spinner("Analyzing sensor readings..."):

                    result = get_prediction(scenario)

                    st.session_state.latest_result = result

                    assessment = result["risk_assessment"]

                    st.session_state.risk_history.append({
                        "time": datetime.now().strftime("%H:%M:%S"),
                        "risk_score": assessment["risk_score"],
                        "risk_level": assessment["risk_level"]
                    })

                    st.success("Risk assessment completed!")

            except requests.RequestException as error:
                st.error(f"API Request Failed: {error}")

            except (KeyError, ValueError, TypeError) as error:
                st.error(f"Invalid API response: {error}")


    # ======================================
    # DISPLAY RESULTS
    # ======================================

    if st.session_state.latest_result is not None:

        result = st.session_state.latest_result

        sensor_data = result["sensor_data"]
        assessment = result["risk_assessment"]
        alert = result.get("alert", {})

        sensors = sensor_data["sensors"]

        score = assessment["risk_score"]
        risk_level = assessment["risk_level"]
        component_scores = assessment["component_scores"]


        # ==================================
        # AUTOMATIC ALERT PANEL
        # ==================================

        st.subheader("🚨 Automatic Warning System")

        alert_status = alert.get(
            "alert_status",
            "NO_ALERT"
        )

        alert_message = alert.get(
            "message",
            "No alert information available."
        )

        if alert_status == "CRITICAL_ALERT":
            st.error(
                f"🚨 CRITICAL ALERT\n\n{alert_message}",
                icon="🚨"
            )

        elif alert_status == "HIGH_ALERT":
            st.warning(
                f"⚠️ HIGH RISK ALERT\n\n{alert_message}",
                icon="⚠️"
            )

        elif alert_status == "MODERATE_ALERT":
            st.info(
                f"MODERATE RISK NOTICE\n\n{alert_message}"
            )

        elif alert_status == "LOW_RISK":
            st.success(
                f"LOW RISK\n\n{alert_message}"
            )

        else:
            st.info(alert_message)

        st.caption(
            f"Alert status: {alert_status} | "
            f"Alert data: {alert.get('data_type', 'UNKNOWN')}"
        )


        # ==================================
        # RISK SCORE
        # ==================================

        st.subheader("Landslide Risk Assessment")

        col1, col2 = st.columns(2)

        with col1:

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                title={"text": "Landslide Risk Score"},
                number={"suffix": " / 100"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#00b4d8"},
                    "steps": [
                        {"range": [0, 25], "color": "#1b9e77"},
                        {"range": [25, 50], "color": "#f1c40f"},
                        {"range": [50, 75], "color": "#e67e22"},
                        {"range": [75, 100], "color": "#e74c3c"}
                    ]
                }
            ))

            fig.update_layout(
                height=300,
                paper_bgcolor="#10243d",
                font_color="white"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with col2:

            colors = {
                "LOW": "#1b9e77",
                "MODERATE": "#f1c40f",
                "HIGH": "#e67e22",
                "CRITICAL": "#e74c3c"
            }

            st.markdown(
                f"""
                <div class="risk-card">
                    <h3>Current Risk Level</h3>
                    <h1 style="color:{colors.get(risk_level, 'white')};">
                        {risk_level}
                    </h1>
                    <h2>{score} / 100</h2>
                    <p>{assessment['explanation']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            st.info(
                f"Main Contributing Factor: "
                f"{assessment['main_contributing_factor']}"
            )


        # ==================================
        # SENSOR METRICS
        # ==================================

        st.divider()

        st.subheader("Current Sensor Readings")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "🌧️ Rainfall",
            f"{sensors['rainfall_mm_hr']} mm/hr"
        )

        c2.metric(
            "💧 Soil Moisture",
            f"{sensors['soil_moisture_percent']}%"
        )

        c3.metric(
            "⛰️ Ground Movement",
            f"{sensors['ground_movement_mm_hr']} mm/hr"
        )

        c4.metric(
            "〰️ Vibration",
            f"{sensors['vibration_level']}"
        )


        # ==================================
        # SENSOR COMPONENT CHART
        # ==================================

        st.divider()

        st.subheader("Risk Component Analysis")

        component_df = pd.DataFrame({
            "Sensor": list(component_scores.keys()),
            "Score": list(component_scores.values())
        })

        fig = px.bar(
            component_df,
            x="Sensor",
            y="Score",
            color="Score",
            color_continuous_scale="RdYlGn_r",
            range_y=[0, 100],
            title="Normalized Sensor Component Scores"
        )

        fig.update_layout(
            paper_bgcolor="#071426",
            plot_bgcolor="#10243d",
            font_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


        # ==================================
        # RISK HISTORY
        # ==================================

        st.divider()

        st.subheader("Risk Level History")

        history_df = pd.DataFrame(
            st.session_state.risk_history
        )

        if not history_df.empty:

            fig = px.line(
                history_df,
                x="time",
                y="risk_score",
                markers=True,
                title="Risk Score During This Session"
            )

            fig.update_layout(
                paper_bgcolor="#071426",
                plot_bgcolor="#10243d",
                font_color="white",
                yaxis_range=[0, 100]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


        # ==================================
        # RISK DETAILS
        # ==================================

        st.divider()

        st.subheader("Risk Assessment Details")

        st.write("**Region:**", assessment["region"])

        st.write(
            "**Main Factor:**",
            assessment["main_contributing_factor"]
        )

        st.write(
            "**Explanation:**",
            assessment["explanation"]
        )

        st.write(
            "**Model Type:**",
            assessment["model_type"]
        )

        st.write(
            "**Data Type:**",
            sensor_data["data_type"]
        )

        st.write(
            "**Timestamp:**",
            sensor_data["timestamp"]
        )

        st.warning(assessment["warning"])

    else:

        st.info(
            "Select a scenario and click Run Simulation "
            "to generate your first risk assessment."
        )


# ==========================================
# SENSOR DATA PAGE
# ==========================================

elif page == "Sensor Data":

    st.subheader("Sensor Data")

    if st.session_state.latest_result:

        st.json(
            st.session_state.latest_result["sensor_data"]
        )

    else:
        st.info(
            "Run a simulation to view sensor data."
        )


# ==========================================
# RISK ANALYTICS PAGE
# ==========================================

elif page == "Risk Analytics":

    st.subheader("Risk Analytics")

    if st.session_state.risk_history:

        st.dataframe(
            pd.DataFrame(st.session_state.risk_history),
            use_container_width=True
        )

    else:
        st.info(
            "No risk assessment history available in this session."
        )


    # ======================================
    # PERSISTENT ALERT HISTORY
    # ======================================

    st.divider()

    st.subheader("🚨 Persistent Alert History")

    if api_online:

        try:
            alert_data = get_saved_alerts()

            total_alerts = alert_data.get(
                "total_alerts",
                0
            )

            saved_alerts = alert_data.get(
                "alerts",
                []
            )

            st.metric(
                "Total Saved Alerts",
                total_alerts
            )

            if saved_alerts:

                alert_df = pd.DataFrame(saved_alerts)

                st.dataframe(
                    alert_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.success(
                    "Saved alert history retrieved successfully."
                )

            else:
                st.info(
                    "No saved alerts available yet."
                )

        except requests.RequestException as error:
            st.error(
                f"Could not retrieve saved alerts: {error}"
            )

        except (ValueError, TypeError) as error:
            st.error(
                f"Invalid alert history response: {error}"
            )

    else:

        st.warning(
            "Backend is offline. "
            "Start FastAPI to retrieve saved alerts."
        )


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
<div class="footer">
    HimaGuard AI | Experimental Demonstration Prototype
    <br>
    Not validated for real-world emergency decisions.
</div>
""", unsafe_allow_html=True)
