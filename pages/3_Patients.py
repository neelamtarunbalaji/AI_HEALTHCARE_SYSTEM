import streamlit as st
import pandas as pd

from database.db import engine

st.title("👨‍⚕️ Patient Management")

tab1, tab2, tab3 = st.tabs(
    [
        "Add Patient",
        "View Patients",
        "Delete Patient"
    ]
)

# =====================================
# ADD PATIENT
# =====================================

with tab1:

    full_name = st.text_input("Full Name")

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=120
    )

    gender = st.selectbox(
        "Gender",
        [
            "Male",
            "Female",
            "Other"
        ]
    )

    weight = st.number_input(
        "Weight (kg)"
    )

    height = st.number_input(
        "Height (cm)"
    )

    blood_group = st.selectbox(
        "Blood Group",
        [
            "A+","A-",
            "B+","B-",
            "AB+","AB-",
            "O+","O-"
        ]
    )

    phone = st.text_input(
        "Phone"
    )

    email = st.text_input(
        "Email"
    )

    address = st.text_area(
        "Address"
    )

    allergies = st.text_area(
        "Allergies"
    )

    medical_history = st.text_area(
        "Medical History"
    )

    family_history = st.text_area(
        "Family History"
    )

    insurance_provider = st.text_input(
        "Insurance Provider"
    )

    insurance_number = st.text_input(
        "Insurance Number"
    )

    if st.button("Add Patient"):

        query = f"""
        INSERT INTO patients
        (
            full_name,
            age,
            gender,
            weight,
            height,
            blood_group,
            phone,
            email,
            address,
            allergies,
            medical_history,
            family_history,
            insurance_provider,
            insurance_number
        )
        VALUES
        (
            '{full_name}',
            {age},
            '{gender}',
            {weight},
            {height},
            '{blood_group}',
            '{phone}',
            '{email}',
            '{address}',
            '{allergies}',
            '{medical_history}',
            '{family_history}',
            '{insurance_provider}',
            '{insurance_number}'
        )
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

        st.success(
            "Patient Added Successfully"
        )

# =====================================
# VIEW PATIENTS
# =====================================

with tab2:

    patients = pd.read_sql(
        "SELECT * FROM patients",
        engine
    )

    st.dataframe(
        patients,
        use_container_width=True
    )

# =====================================
# DELETE PATIENT
# =====================================

with tab3:

    patient_id = st.number_input(
        "Patient ID",
        min_value=1
    )

    if st.button(
        "Delete Patient"
    ):

        query = f"""
        DELETE FROM patients
        WHERE patient_id={patient_id}
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

        st.success(
            "Patient Deleted"
        )