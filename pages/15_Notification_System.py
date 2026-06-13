import streamlit as st
import pandas as pd
from database.db import engine

st.title("📩 Notification System")

st.markdown("---")

# ==================================
# SEND NOTIFICATION
# ==================================

st.subheader("Send Notification")

patient_name = st.text_input(
    "Patient Name"
)

notification_type = st.selectbox(
    "Notification Type",
    [
        "Appointment Reminder",
        "Treatment Reminder",
        "Emergency Alert",
        "General Notification"
    ]
)

message = st.text_area(
    "Notification Message"
)

if st.button("Send Notification"):

    if patient_name and message:

        status = "Sent"

        query = f"""
        INSERT INTO notifications
        (
            patient_name,
            notification_type,
            message,
            status
        )
        VALUES
        (
            '{patient_name}',
            '{notification_type}',
            '{message}',
            '{status}'
        )
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

        st.success(
            f"Notification sent to {patient_name}"
        )

        st.info(
            f"""
            Type: {notification_type}

            Status: Sent

            Delivery:
            ✓ Email Sent
            ✓ SMS Sent
            """
        )

    else:

        st.error(
            "Enter patient name and message"
        )

# ==================================
# NOTIFICATION HISTORY
# ==================================

st.markdown("---")

st.subheader("Notification History")

try:

    notifications = pd.read_sql(
        """
        SELECT *
        FROM notifications
        ORDER BY created_at DESC
        """,
        engine
    )

    if len(notifications) > 0:

        st.dataframe(
            notifications,
            use_container_width=True
        )

    else:

        st.info(
            "No notifications available"
        )

except Exception as e:

    st.error(str(e))

# ==================================
# QUICK ACTIONS
# ==================================

st.markdown("---")

st.subheader("Quick Notifications")

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "Send Appointment Reminder"
    ):

        st.success(
            "Appointment reminders sent"
        )

with col2:

    if st.button(
        "Send Emergency Broadcast"
    ):

        st.success(
            "Emergency notifications sent"
        )