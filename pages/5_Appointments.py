import streamlit as st
import pandas as pd

from database.db import engine

st.title("📅 Appointment Management")

tab1, tab2, tab3 = st.tabs(
    [
        "Book Appointment",
        "View Appointments",
        "Delete Appointment"
    ]
)

# ======================================
# BOOK APPOINTMENT
# ======================================

with tab1:

    patients_df = pd.read_sql(
        """
        SELECT
            patient_id,
            full_name
        FROM patients
        ORDER BY full_name
        """,
        engine
    )

    doctors_df = pd.read_sql(
        """
        SELECT
            doctor_id,
            doctor_name
        FROM doctors
        ORDER BY doctor_name
        """,
        engine
    )

    if patients_df.empty:

        st.warning(
            "No patients available."
        )

    elif doctors_df.empty:

        st.warning(
            "No doctors available."
        )

    else:

        patient_options = {
            row["full_name"]: row["patient_id"]
            for _, row in patients_df.iterrows()
        }

        doctor_options = {
            row["doctor_name"]: row["doctor_id"]
            for _, row in doctors_df.iterrows()
        }

        selected_patient = st.selectbox(
            "Select Patient",
            list(patient_options.keys())
        )

        selected_doctor = st.selectbox(
            "Select Doctor",
            list(doctor_options.keys())
        )

        appointment_date = st.date_input(
            "Appointment Date"
        )

        appointment_time = st.time_input(
            "Appointment Time"
        )

        status = st.selectbox(
            "Status",
            [
                "Pending",
                "Approved",
                "Completed",
                "Cancelled"
            ]
        )

        notes = st.text_area(
            "Notes"
        )

        if st.button(
            "Book Appointment"
        ):

            patient_id = patient_options[
                selected_patient
            ]

            doctor_id = doctor_options[
                selected_doctor
            ]

            query = f"""
            INSERT INTO appointments
            (
                patient_id,
                doctor_id,
                appointment_date,
                appointment_time,
                status,
                notes
            )
            VALUES
            (
                {patient_id},
                {doctor_id},
                '{appointment_date}',
                '{appointment_time}',
                '{status}',
                '{notes}'
            )
            """

            with engine.begin() as conn:

                conn.exec_driver_sql(
                    query
                )

            st.success(
                "Appointment Booked Successfully"
            )

# ======================================
# VIEW APPOINTMENTS
# ======================================

with tab2:

    query = """
    SELECT
        a.appointment_id,
        p.full_name AS patient_name,
        d.doctor_name,
        a.appointment_date,
        a.appointment_time,
        a.status,
        a.notes
    FROM appointments a
    JOIN patients p
        ON a.patient_id = p.patient_id
    JOIN doctors d
        ON a.doctor_id = d.doctor_id
    ORDER BY a.appointment_date
    """

    appointments = pd.read_sql(
        query,
        engine
    )

    st.dataframe(
        appointments,
        use_container_width=True
    )

# ======================================
# DELETE APPOINTMENT
# ======================================

with tab3:

    appointment_id = st.number_input(
        "Appointment ID",
        min_value=1
    )

    if st.button(
        "Delete Appointment"
    ):

        query = f"""
        DELETE FROM appointments
        WHERE appointment_id =
        {appointment_id}
        """

        with engine.begin() as conn:

            conn.exec_driver_sql(
                query
            )

        st.success(
            "Appointment Deleted"
        )