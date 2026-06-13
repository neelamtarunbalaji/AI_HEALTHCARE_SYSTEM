import streamlit as st
import pandas as pd

from database.db import engine

st.title("🩺 Doctor Management")

tab1, tab2, tab3 = st.tabs(
    [
        "Add Doctor",
        "View Doctors",
        "Delete Doctor"
    ]
)

# =====================================
# ADD DOCTOR
# =====================================

with tab1:

    doctor_name = st.text_input(
        "Doctor Name"
    )

    specialization = st.selectbox(
        "Specialization",
        [
            "Cardiology",
            "Neurology",
            "Orthopedics",
            "Dermatology",
            "Pediatrics",
            "General Medicine",
            "Oncology",
            "Psychiatry"
        ]
    )

    department = st.text_input(
        "Department"
    )

    qualification = st.text_input(
        "Qualification"
    )

    experience = st.number_input(
        "Experience (Years)",
        min_value=0
    )

    phone = st.text_input(
        "Phone"
    )

    email = st.text_input(
        "Email"
    )

    available_slots = st.text_area(
        "Available Slots"
    )

    if st.button("Add Doctor"):

        query = f"""
        INSERT INTO doctors
        (
            doctor_name,
            specialization,
            department,
            qualification,
            experience,
            phone,
            email,
            available_slots
        )
        VALUES
        (
            '{doctor_name}',
            '{specialization}',
            '{department}',
            '{qualification}',
            {experience},
            '{phone}',
            '{email}',
            '{available_slots}'
        )
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

        st.success(
            "Doctor Added Successfully"
        )

# =====================================
# VIEW DOCTORS
# =====================================

with tab2:

    doctors = pd.read_sql(
        "SELECT * FROM doctors",
        engine
    )

    st.dataframe(
        doctors,
        use_container_width=True
    )

# =====================================
# DELETE DOCTOR
# =====================================

with tab3:

    doctor_id = st.number_input(
        "Doctor ID",
        min_value=1
    )

    if st.button(
        "Delete Doctor"
    ):

        query = f"""
        DELETE FROM doctors
        WHERE doctor_id={doctor_id}
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

        st.success(
            "Doctor Deleted"
        )