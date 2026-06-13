import streamlit as st
import pandas as pd

from database.db import engine

st.title("🏥 Patient Outcome Prediction")

age = st.number_input(
    "Age",
    min_value=1,
    max_value=120
)

severity = st.slider(
    "Disease Severity",
    1,
    10,
    5
)

oxygen = st.number_input(
    "Oxygen Level (%)",
    min_value=50.0,
    max_value=100.0,
    value=98.0
)

heart_rate = st.number_input(
    "Heart Rate",
    min_value=30,
    max_value=220,
    value=80
)

bp = st.number_input(
    "Blood Pressure",
    min_value=60,
    max_value=250,
    value=120
)

icu = st.checkbox(
    "Currently in ICU"
)

days = st.number_input(
    "Days Hospitalized",
    min_value=0,
    max_value=365,
    value=2
)

if st.button("Predict Outcome"):

    score = 100

    score -= age * 0.3
    score -= severity * 5

    if oxygen < 95:
        score -= (95 - oxygen) * 3

    if heart_rate > 120:
        score -= 10

    if bp > 160:
        score -= 10

    if icu:
        score -= 20

    score -= days * 1

    recovery_probability = max(
        5,
        min(score, 100)
    )

    if recovery_probability >= 75:
        icu_risk = "Low"
        readmission = "Low"

    elif recovery_probability >= 50:
        icu_risk = "Medium"
        readmission = "Medium"

    else:
        icu_risk = "High"
        readmission = "High"

    estimated_stay = max(
        1,
        int(
            severity * 1.5 +
            age / 20
        )
    )

    st.success(
        f"Recovery Probability: {recovery_probability:.1f}%"
    )

    st.info(
        f"ICU Risk: {icu_risk}"
    )

    st.info(
        f"Readmission Risk: {readmission}"
    )

    st.warning(
        f"Estimated Stay: {estimated_stay} days"
    )

    query = f"""
    INSERT INTO patient_outcomes
    (
        age,
        disease_severity,
        oxygen_level,
        heart_rate,
        blood_pressure,
        icu_admission,
        days_hospitalized,
        recovery_probability,
        icu_risk,
        readmission_risk,
        estimated_stay
    )
    VALUES
    (
        {age},
        {severity},
        {oxygen},
        {heart_rate},
        {bp},
        {icu},
        {days},
        {recovery_probability},
        '{icu_risk}',
        '{readmission}',
        {estimated_stay}
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

st.divider()

st.subheader("Outcome History")

history = pd.read_sql(
    """
    SELECT *
    FROM patient_outcomes
    ORDER BY outcome_id DESC
    """,
    engine
)

st.dataframe(
    history,
    use_container_width=True
)