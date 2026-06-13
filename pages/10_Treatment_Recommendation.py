import streamlit as st
import pandas as pd

from database.db import engine

st.title("💊 Treatment Recommendation Engine")

st.subheader("Patient Information")

disease = st.selectbox(
    "Predicted Disease",
    [
        "Diabetes",
        "Heart Disease",
        "Kidney Disease",
        "Hypertension",
        "General Infection"
    ]
)

severity = st.selectbox(
    "Severity",
    [
        "Low",
        "Medium",
        "High"
    ]
)

if st.button("Generate Recommendation"):

    specialist = ""
    tests = ""
    treatment = ""

    # ==========================
    # Diabetes
    # ==========================

    if disease == "Diabetes":

        specialist = "Endocrinologist"

        tests = """
HbA1c
Fasting Blood Sugar
Postprandial Blood Sugar
Kidney Function Test
"""

        treatment = """
• Low sugar diet
• Regular exercise
• Monitor blood glucose levels
• Maintain healthy body weight
• Consult Endocrinologist
"""

    # ==========================
    # Heart Disease
    # ==========================

    elif disease == "Heart Disease":

        specialist = "Cardiologist"

        tests = """
ECG
2D Echo
Stress Test
Lipid Profile
Blood Pressure Monitoring
"""

        treatment = """
• Heart healthy diet
• Avoid smoking and alcohol
• Regular cardiac monitoring
• Daily physical activity
• Consult Cardiologist
"""

    # ==========================
    # Kidney Disease
    # ==========================

    elif disease == "Kidney Disease":

        specialist = "Nephrologist"

        tests = """
Creatinine Test
Blood Urea Test
eGFR
Urine Analysis
Electrolyte Panel
"""

        treatment = """
• Monitor kidney function regularly
• Reduce salt intake
• Stay hydrated
• Follow prescribed medications
• Consult Nephrologist
"""

    # ==========================
    # Hypertension
    # ==========================

    elif disease == "Hypertension":

        specialist = "Cardiologist"

        tests = """
Blood Pressure Monitoring
ECG
Lipid Profile
Kidney Function Test
"""

        treatment = """
• Low sodium diet
• Regular exercise
• Stress management
• Monitor blood pressure
• Consult Cardiologist
"""

    # ==========================
    # General Infection
    # ==========================

    else:

        specialist = "General Physician"

        tests = """
CBC
CRP
Blood Culture
Urine Analysis
"""

        treatment = """
• Adequate rest
• Proper hydration
• Balanced nutrition
• Follow physician guidance
"""

    # ==========================
    # Severity Adjustment
    # ==========================

    if severity == "Medium":

        treatment += """

• Schedule follow-up consultation within 7 days
"""

    elif severity == "High":

        treatment += """

🚨 Immediate medical attention recommended.
🚨 Consider hospital admission if symptoms worsen.
🚨 Close monitoring required.
"""

    # ==========================
    # DISPLAY RESULTS
    # ==========================

    st.success("Recommendation Generated Successfully")

    st.subheader("👨‍⚕️ Recommended Specialist")

    st.success(specialist)

    st.subheader("🧪 Recommended Diagnostic Tests")

    st.text(tests)

    st.subheader("💊 Treatment Plan")

    st.info(treatment)

    # ==========================
    # SAVE TO DATABASE
    # ==========================

    safe_tests = tests.replace("'", "''")
    safe_treatment = treatment.replace("'", "''")

    query = f"""
    INSERT INTO treatment_recommendations
    (
        disease_type,
        severity,
        recommended_specialist,
        recommended_tests,
        treatment_plan
    )
    VALUES
    (
        '{disease}',
        '{severity}',
        '{specialist}',
        $$ {safe_tests} $$,
        $$ {safe_treatment} $$
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

# ==========================================
# HISTORY
# ==========================================

st.divider()

st.subheader("📜 Recommendation History")

history = pd.read_sql(
    """
    SELECT *
    FROM treatment_recommendations
    ORDER BY recommendation_id DESC
    """,
    engine
)

if len(history) == 0:

    st.info("No recommendations generated yet.")

else:

    for _, row in history.iterrows():

        with st.expander(
            f"#{row['recommendation_id']} | {row['disease_type']} | {row['severity']}"
        ):

            st.write(
                f"👨‍⚕️ Specialist: {row['recommended_specialist']}"
            )

            st.write("🧪 Recommended Tests")

            st.text(
                row['recommended_tests']
            )

            st.write("💊 Treatment Plan")

            st.text(
                row['treatment_plan']
            )

            st.caption(
                f"Generated On: {row['created_at']}"
            )