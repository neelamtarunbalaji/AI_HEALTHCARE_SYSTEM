import streamlit as st
import pandas as pd

from database.db import engine

st.title("🚨 Emergency Alert System")

st.subheader("Patient Vital Signs")

patient_name = st.text_input(
    "Patient Name"
)

oxygen_level = st.number_input(
    "Oxygen Level (%)",
    min_value=0,
    max_value=100,
    value=98
)

heart_rate = st.number_input(
    "Heart Rate (BPM)",
    min_value=20,
    max_value=250,
    value=72
)

blood_pressure = st.text_input(
    "Blood Pressure",
    value="120/80"
)

if st.button("Analyze Condition"):

    severity = "Normal"
    alert_status = "No Alert"

    # ==================================
    # CRITICAL CONDITIONS
    # ==================================

    if oxygen_level < 85:

        severity = "Critical"

        alert_status = """
Doctor Alert Sent
Nurse Alert Sent
Family Notified
Ambulance Requested
"""

        st.error(
            "🚨 CRITICAL CONDITION DETECTED"
        )

    elif oxygen_level < 92:

        severity = "High"

        alert_status = """
Doctor Alert Sent
Nurse Alert Sent
"""

        st.warning(
            "⚠️ HIGH RISK PATIENT"
        )

    elif heart_rate < 50 or heart_rate > 120:

        severity = "High"

        alert_status = """
Doctor Alert Sent
Nurse Alert Sent
"""

        st.warning(
            "⚠️ ABNORMAL HEART RATE"
        )

    else:

        st.success(
            "✅ Patient Stable"
        )

    # ==================================
    # DISPLAY ALERTS
    # ==================================

    st.subheader("Alert Result")

    st.write(
        f"Severity: {severity}"
    )

    st.text(
        alert_status
    )

    # ==================================
    # SAVE TO DATABASE
    # ==================================

    safe_status = alert_status.replace(
        "'",
        "''"
    )

    query = f"""
    INSERT INTO emergency_alerts
    (
        patient_name,
        oxygen_level,
        heart_rate,
        blood_pressure,
        severity,
        alert_status
    )
    VALUES
    (
        '{patient_name}',
        {oxygen_level},
        {heart_rate},
        '{blood_pressure}',
        '{severity}',
        $$ {safe_status} $$
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

# ==================================
# ALERT HISTORY
# ==================================

st.divider()

st.subheader("📜 Emergency Alert History")

history = pd.read_sql(
    """
    SELECT *
    FROM emergency_alerts
    ORDER BY alert_id DESC
    """,
    engine
)

if len(history) > 0:

    for _, row in history.iterrows():

        with st.expander(
            f"#{row['alert_id']} | {row['patient_name']} | {row['severity']}"
        ):

            st.write(
                f"🩺 Oxygen Level: {row['oxygen_level']}%"
            )

            st.write(
                f"❤️ Heart Rate: {row['heart_rate']} BPM"
            )

            st.write(
                f"🩸 Blood Pressure: {row['blood_pressure']}"
            )

            st.write(
                f"🚨 Severity: {row['severity']}"
            )

            st.text(
                row['alert_status']
            )

            st.caption(
                f"Created: {row['created_at']}"
            )
else:

    st.info(
        "No alerts recorded yet."
    )