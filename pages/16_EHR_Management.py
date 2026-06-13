import streamlit as st
import pandas as pd
from database.db import engine

st.title("📋 Electronic Health Records (EHR)")

st.subheader("Add Patient Record")

patient_name = st.text_input("Patient Name")
age = st.number_input("Age", min_value=0, max_value=120)
gender = st.selectbox("Gender", ["Male", "Female", "Other"])
blood_group = st.text_input("Blood Group")

address = st.text_area("Address")
allergies = st.text_area("Allergies")
medical_history = st.text_area("Medical History")
family_history = st.text_area("Family History")

insurance_provider = st.text_input("Insurance Provider")
insurance_number = st.text_input("Insurance Number")

diagnosis = st.text_area("Diagnosis")
prescription = st.text_area("Prescription")
doctor_notes = st.text_area("Doctor Notes")

if st.button("Save EHR Record"):

    query = f"""
    INSERT INTO ehr_records
    (
        patient_name,
        age,
        gender,
        blood_group,
        address,
        allergies,
        medical_history,
        family_history,
        insurance_provider,
        insurance_number,
        diagnosis,
        prescription,
        doctor_notes
    )
    VALUES
    (
        '{patient_name}',
        {age},
        '{gender}',
        '{blood_group}',
        '{address}',
        '{allergies}',
        '{medical_history}',
        '{family_history}',
        '{insurance_provider}',
        '{insurance_number}',
        '{diagnosis}',
        '{prescription}',
        '{doctor_notes}'
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

    st.success("EHR Record Saved Successfully")

st.divider()

st.subheader("Patient EHR Records")

try:
    records = pd.read_sql(
        "SELECT * FROM ehr_records ORDER BY id DESC",
        engine
    )

    st.dataframe(
        records,
        use_container_width=True
    )

except Exception as e:
    st.error(str(e))