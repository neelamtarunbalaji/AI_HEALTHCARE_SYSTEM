import streamlit as st
import pandas as pd

from database.db import engine

st.title("🏥 Bed & Resource Management")

# ==========================
# CURRENT RESOURCE STATUS
# ==========================

resources = pd.read_sql(
    """
    SELECT *
    FROM hospital_resources
    ORDER BY resource_id
    """,
    engine
)

st.subheader("Current Resource Availability")

st.dataframe(
    resources,
    use_container_width=True
)

# ==========================
# UPDATE RESOURCE
# ==========================

st.divider()

st.subheader("Update Resource")

resource_names = resources[
    "resource_name"
].tolist()

selected_resource = st.selectbox(
    "Resource",
    resource_names
)

new_available = st.number_input(
    "Available Units",
    min_value=0,
    step=1
)

if st.button("Update Resource"):

    query = f"""
    UPDATE hospital_resources
    SET
        available_units = {new_available},
        last_updated = CURRENT_TIMESTAMP
    WHERE resource_name = '{selected_resource}'
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

    st.success("Resource Updated")

    st.rerun()

# ==========================
# RESOURCE UTILIZATION
# ==========================

st.divider()

st.subheader("Resource Utilization")

for _, row in resources.iterrows():

    used = row["total_units"] - row["available_units"]

    utilization = (
        used / row["total_units"]
    ) * 100

    st.write(
        f"### {row['resource_name']}"
    )

    st.progress(
        int(utilization)
    )

    st.write(
        f"Utilization: {utilization:.1f}%"
    )

# ==========================
# ALERTS
# ==========================

st.divider()

st.subheader("Resource Alerts")

for _, row in resources.iterrows():

    if row["available_units"] <= 5:

        st.error(
            f"🚨 Low Availability: {row['resource_name']}"
        )

    elif row["available_units"] <= 10:

        st.warning(
            f"⚠️ Limited Availability: {row['resource_name']}"
        )

    else:

        st.success(
            f"✅ Sufficient Availability: {row['resource_name']}"
        )