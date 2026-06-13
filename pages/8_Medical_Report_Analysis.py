import streamlit as st
import pdfplumber
import pandas as pd
import re

from database.db import engine

st.title("📄 Medical Report Analysis")

uploaded_file = st.file_uploader(
    "Upload Medical Report (PDF)",
    type=["pdf"]
)

# =====================================
# PDF ANALYSIS
# =====================================

if uploaded_file is not None:

    extracted_text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

    st.subheader("Extracted Report")

    st.text_area(
        "Report Text",
        extracted_text,
        height=300
    )

    alerts = []

    risk_score = 0

    # =====================================
    # HEMOGLOBIN
    # =====================================

    hb_match = re.search(
        r"Hemoglobin\s*[:\-]?\s*(\d+\.?\d*)",
        extracted_text,
        re.IGNORECASE
    )

    if hb_match:

        hb = float(hb_match.group(1))

        if hb < 12:

            alerts.append(
                f"Low Hemoglobin ({hb})"
            )

            risk_score += 2

    # =====================================
    # GLUCOSE
    # =====================================

    glucose_match = re.search(
        r"Glucose\s*[:\-]?\s*(\d+\.?\d*)",
        extracted_text,
        re.IGNORECASE
    )

    if glucose_match:

        glucose = float(
            glucose_match.group(1)
        )

        if glucose > 140:

            alerts.append(
                f"High Glucose ({glucose})"
            )

            risk_score += 3

    # =====================================
    # WBC
    # =====================================

    wbc_match = re.search(
        r"WBC\s*[:\-]?\s*(\d+\.?\d*)",
        extracted_text,
        re.IGNORECASE
    )

    if wbc_match:

        wbc = float(
            wbc_match.group(1)
        )

        if wbc > 11000:

            alerts.append(
                f"High WBC ({wbc})"
            )

            risk_score += 2

    # =====================================
    # RISK LEVEL
    # =====================================

    if risk_score >= 5:

        risk_level = "High"

    elif risk_score >= 3:

        risk_level = "Medium"

    else:

        risk_level = "Low"

    st.subheader("🚨 Analysis Results")

    if alerts:

        for alert in alerts:

            st.warning(alert)

    else:

        st.success(
            "No major abnormalities detected."
        )

    st.info(
        f"Risk Level: {risk_level}"
    )

    # =====================================
    # SAVE REPORT
    # =====================================

    if st.button("Save Analysis"):

        alert_text = ", ".join(alerts)

        query = f"""
        INSERT INTO medical_reports
        (
            file_name,
            extracted_text,
            risk_level,
            alerts
        )
        VALUES
        (
            '{uploaded_file.name}',
            $$ {extracted_text} $$,
            '{risk_level}',
            $$ {alert_text} $$
        )
        """

        with engine.begin() as conn:

            conn.exec_driver_sql(query)

        st.success(
            "Report Saved Successfully"
        )

# =====================================
# HISTORY
# =====================================

st.divider()

st.subheader("📜 Previous Reports")

history = pd.read_sql(
    """
    SELECT
        report_id,
        file_name,
        risk_level,
        created_at
    FROM medical_reports
    ORDER BY report_id DESC
    """,
    engine
)

st.dataframe(
    history,
    use_container_width=True
)