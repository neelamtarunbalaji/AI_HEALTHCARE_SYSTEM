import streamlit as st
import pandas as pd
from database.db import engine

st.set_page_config(
    page_title="Healthcare Dashboard",
    layout="wide"
)

st.title("🏥 AI Healthcare Admin Dashboard")

# =====================================
# FETCH COUNTS
# =====================================

patients_count = pd.read_sql(
    "SELECT COUNT(*) AS total FROM patients",
    engine
).iloc[0]["total"]

doctors_count = pd.read_sql(
    "SELECT COUNT(*) AS total FROM doctors",
    engine
).iloc[0]["total"]

appointments_count = pd.read_sql(
    "SELECT COUNT(*) AS total FROM appointments",
    engine
).iloc[0]["total"]

pending_count = pd.read_sql(
    """
    SELECT COUNT(*) AS total
    FROM appointments
    WHERE status='Pending'
    """,
    engine
).iloc[0]["total"]

# =====================================
# KPI CARDS
# =====================================

st.subheader("📊 Hospital Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Patients",
        patients_count
    )

with col2:
    st.metric(
        "Total Doctors",
        doctors_count
    )

with col3:
    st.metric(
        "Appointments",
        appointments_count
    )

with col4:
    st.metric(
        "Pending Appointments",
        pending_count
    )

st.divider()

# =====================================
# PATIENTS BY BLOOD GROUP
# =====================================

st.subheader("🩸 Patients by Blood Group")

blood_group_df = pd.read_sql(
    """
    SELECT
        blood_group,
        COUNT(*) AS total
    FROM patients
    GROUP BY blood_group
    ORDER BY total DESC
    """,
    engine
)

if not blood_group_df.empty:

    st.bar_chart(
        blood_group_df.set_index(
            "blood_group"
        )
    )

else:

    st.info(
        "No patient data available."
    )

st.divider()

# =====================================
# APPOINTMENT STATUS
# =====================================

st.subheader("📅 Appointment Status")

appointment_status_df = pd.read_sql(
    """
    SELECT
        status,
        COUNT(*) AS total
    FROM appointments
    GROUP BY status
    """,
    engine
)

if not appointment_status_df.empty:

    st.bar_chart(
        appointment_status_df.set_index(
            "status"
        )
    )

else:

    st.info(
        "No appointments found."
    )

st.divider()

# =====================================
# RECENT APPOINTMENTS
# =====================================

st.subheader("🕒 Recent Appointments")

recent_df = pd.read_sql(
    """
    SELECT
        a.appointment_id,
        p.full_name,
        d.doctor_name,
        a.appointment_date,
        a.status
    FROM appointments a
    JOIN patients p
        ON a.patient_id = p.patient_id
    JOIN doctors d
        ON a.doctor_id = d.doctor_id
    ORDER BY a.appointment_date DESC
    LIMIT 10
    """,
    engine
)

st.dataframe(
    recent_df,
    use_container_width=True
)

st.divider()

# =====================================
# DOCTOR DIRECTORY
# =====================================

st.subheader("👨‍⚕️ Doctors")

doctor_df = pd.read_sql(
    """
    SELECT
        doctor_name,
        specialization,
        experience
    FROM doctors
    """,
    engine
)

st.dataframe(
    doctor_df,
    use_container_width=True
)