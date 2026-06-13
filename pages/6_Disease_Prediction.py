import streamlit as st
import pandas as pd
import joblib

from database.db import engine

st.title("🧠 AI Disease Prediction Center")

disease = st.selectbox(
    "Select Disease",
    [
        "Diabetes",
        "Heart Disease"
    ]
)

# ====================================================
# DIABETES
# ====================================================

if disease == "Diabetes":

    diabetes_model = joblib.load(
        "models/diabetes_model.pkl"
    )

    st.subheader("Diabetes Prediction")

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        key="d_age"
    )

    pregnancies = st.number_input(
        "Pregnancies",
        min_value=0,
        key="d_preg"
    )

    glucose = st.number_input(
        "Glucose",
        min_value=0,
        key="d_glucose"
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        min_value=0,
        key="d_bp"
    )

    skin_thickness = st.number_input(
        "Skin Thickness",
        min_value=0,
        key="d_skin"
    )

    insulin = st.number_input(
        "Insulin",
        min_value=0,
        key="d_insulin"
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0,
        key="d_bmi"
    )

    pedigree = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0,
        key="d_pedigree"
    )

    if st.button("Predict Diabetes"):

        features = [[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            pedigree,
            age
        ]]

        prediction = diabetes_model.predict(
            features
        )[0]

        probability = (
            diabetes_model
            .predict_proba(features)[0][1]
        )

        risk = round(
            probability * 100,
            2
        )

        if prediction == 1:
            result = "Diabetes Positive"
            st.error(result)
        else:
            result = "Diabetes Negative"
            st.success(result)

        st.info(
            f"Risk Score: {risk}%"
        )

        query = f"""
        INSERT INTO disease_predictions
        (
            disease_type,
            age,
            glucose,
            blood_pressure,
            bmi,
            prediction,
            risk_percentage
        )
        VALUES
        (
            'Diabetes',
            {age},
            {glucose},
            {blood_pressure},
            {bmi},
            '{result}',
            {risk}
        )
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

# ====================================================
# HEART DISEASE
# ====================================================

elif disease == "Heart Disease":

    heart_model = joblib.load(
        "models/heart_model.pkl"
    )

    st.subheader("Heart Disease Prediction")

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        key="h_age"
    )

    sex = st.selectbox(
        "Sex",
        [0, 1],
        help="0 = Female, 1 = Male"
    )

    cp = st.selectbox(
        "Chest Pain Type",
        [0, 1, 2, 3]
    )

    trestbps = st.number_input(
        "Resting Blood Pressure",
        min_value=50,
        max_value=250
    )

    chol = st.number_input(
        "Cholesterol",
        min_value=50,
        max_value=700
    )

    fbs = st.selectbox(
        "Fasting Blood Sugar > 120",
        [0, 1]
    )

    restecg = st.selectbox(
        "Rest ECG",
        [0, 1, 2]
    )

    thalach = st.number_input(
        "Max Heart Rate",
        min_value=50,
        max_value=250
    )

    exang = st.selectbox(
        "Exercise Angina",
        [0, 1]
    )

    oldpeak = st.number_input(
        "Old Peak",
        min_value=0.0
    )

    slope = st.selectbox(
        "Slope",
        [0, 1, 2]
    )

    ca = st.selectbox(
        "CA",
        [0, 1, 2, 3, 4]
    )

    thal = st.selectbox(
        "Thal",
        [0, 1, 2, 3]
    )

    if st.button("Predict Heart Disease"):

        features = [[
            age,
            sex,
            cp,
            trestbps,
            chol,
            fbs,
            restecg,
            thalach,
            exang,
            oldpeak,
            slope,
            ca,
            thal
        ]]

        prediction = heart_model.predict(
            features
        )[0]

        probability = (
            heart_model
            .predict_proba(features)[0][1]
        )

        risk = round(
            probability * 100,
            2
        )

        if prediction == 1:
            result = "Heart Disease Positive"
            st.error(result)
        else:
            result = "Heart Disease Negative"
            st.success(result)

        st.info(
            f"Risk Score: {risk}%"
        )

        query = f"""
        INSERT INTO disease_predictions
        (
            disease_type,
            age,
            prediction,
            risk_percentage
        )
        VALUES
        (
            'Heart Disease',
            {age},
            '{result}',
            {risk}
        )
        """

        with engine.begin() as conn:
            conn.exec_driver_sql(query)

# ====================================================
# HISTORY
# ====================================================

st.divider()

st.subheader("📜 Prediction History")

history = pd.read_sql(
    """
    SELECT
        prediction_id,
        disease_type,
        age,
        prediction,
        risk_percentage,
        created_at
    FROM disease_predictions
    ORDER BY prediction_id DESC
    """,
    engine
)

st.dataframe(
    history,
    use_container_width=True
)