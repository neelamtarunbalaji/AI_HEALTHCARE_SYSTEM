import streamlit as st
import pandas as pd
import plotly.express as px

from database.db import engine

st.title("📊 Healthcare Analytics Dashboard")

# ==================================
# PATIENT COUNT
# ==================================

try:
    patients = pd.read_sql(
        "SELECT * FROM patients",
        engine
    )
    total_patients = len(patients)

except Exception:
    total_patients = 0
    patients = pd.DataFrame()

# ==================================
# APPOINTMENT COUNT
# ==================================

try:
    appointments = pd.read_sql(
        "SELECT * FROM appointments",
        engine
    )
    total_appointments = len(appointments)

except Exception:
    total_appointments = 0
    appointments = pd.DataFrame()

# ==================================
# RESOURCE DATA
# ==================================

try:
    resources = pd.read_sql(
        "SELECT * FROM hospital_resources",
        engine
    )

except Exception:
    resources = pd.DataFrame()

# ==================================
# ALERT DATA
# ==================================

try:
    alerts = pd.read_sql(
        "SELECT * FROM emergency_alerts",
        engine
    )

except Exception:
    alerts = pd.DataFrame()

# ==================================
# KPI CARDS
# ==================================

st.subheader("🏥 Hospital KPIs")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Patients",
        total_patients
    )

with c2:
    st.metric(
        "Appointments",
        total_appointments
    )

with c3:
    st.metric(
        "Resources",
        len(resources)
    )

with c4:
    st.metric(
        "Emergency Alerts",
        len(alerts)
    )

# ==================================
# RESOURCE CHART
# ==================================

if not resources.empty:

    if (
        "resource_name" in resources.columns
        and "available_units" in resources.columns
    ):

        st.divider()

        st.subheader(
            "🏥 Resource Availability"
        )

        fig = px.bar(
            resources,
            x="resource_name",
            y="available_units",
            title="Available Hospital Resources"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ==================================
# ALERT SEVERITY CHART
# ==================================

if not alerts.empty:

    if "severity" in alerts.columns:

        st.divider()

        st.subheader(
            "🚨 Alert Severity Analysis"
        )

        severity_counts = (
            alerts["severity"]
            .value_counts()
            .reset_index()
        )

        severity_counts.columns = [
            "Severity",
            "Count"
        ]

        fig2 = px.pie(
            severity_counts,
            names="Severity",
            values="Count",
            title="Emergency Alert Severity"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

# ==================================
# RESOURCE TABLE
# ==================================

if not resources.empty:

    st.divider()

    st.subheader(
        "📋 Current Resource Status"
    )

    st.dataframe(
        resources,
        use_container_width=True
    )

# ==================================
# ALERT TABLE
# ==================================

if not alerts.empty:

    st.divider()

    st.subheader(
        "🚨 Recent Emergency Alerts"
    )

    st.dataframe(
        alerts.tail(10),
        use_container_width=True
    )

# ==================================
# EMPTY DATABASE MESSAGE
# ==================================

if (
    total_patients == 0
    and total_appointments == 0
    and resources.empty
    and alerts.empty
):
    st.info(
        "No analytics data available yet. Add patients, appointments, resources, or alerts to populate the dashboard."
    )