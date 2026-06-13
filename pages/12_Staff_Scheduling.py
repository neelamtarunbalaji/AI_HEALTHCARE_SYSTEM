import streamlit as st
import pandas as pd

from database.db import engine

st.title("👨‍⚕️ Staff Scheduling Optimization")

# ==================================
# ADD NEW SCHEDULE
# ==================================

st.subheader("Create Staff Schedule")

staff_name = st.text_input("Staff Name")

staff_role = st.selectbox(
    "Role",
    [
        "Doctor",
        "Nurse",
        "Technician",
        "Support Staff"
    ]
)

shift_date = st.date_input(
    "Shift Date"
)

shift_type = st.selectbox(
    "Shift Type",
    [
        "Morning",
        "Evening",
        "Night"
    ]
)

department = st.text_input(
    "Department"
)

if st.button("Assign Shift"):

    query = f"""
    INSERT INTO staff_schedules
    (
        staff_name,
        staff_role,
        shift_date,
        shift_type,
        department
    )
    VALUES
    (
        '{staff_name}',
        '{staff_role}',
        '{shift_date}',
        '{shift_type}',
        '{department}'
    )
    """

    with engine.begin() as conn:
        conn.exec_driver_sql(query)

    st.success("Shift Assigned Successfully")

    st.rerun()

# ==================================
# CURRENT SCHEDULES
# ==================================

st.divider()

st.subheader("📅 Staff Schedule")

schedule = pd.read_sql(
    """
    SELECT *
    FROM staff_schedules
    ORDER BY shift_date DESC
    """,
    engine
)

st.dataframe(
    schedule,
    use_container_width=True
)

# ==================================
# SHIFT ANALYTICS
# ==================================

st.divider()

st.subheader("📊 Shift Summary")

morning_count = len(
    schedule[
        schedule["shift_type"] == "Morning"
    ]
)

evening_count = len(
    schedule[
        schedule["shift_type"] == "Evening"
    ]
)

night_count = len(
    schedule[
        schedule["shift_type"] == "Night"
    ]
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Morning Shifts",
        morning_count
    )

with col2:
    st.metric(
        "Evening Shifts",
        evening_count
    )

with col3:
    st.metric(
        "Night Shifts",
        night_count
    )

# ==================================
# STAFF WORKLOAD
# ==================================

st.divider()

st.subheader("⚙️ Staff Workload Analysis")

workload = (
    schedule.groupby(
        "staff_name"
    )
    .size()
    .reset_index(
        name="Assigned Shifts"
    )
)

st.dataframe(
    workload,
    use_container_width=True
)

# ==================================
# OVERLOADED STAFF ALERT
# ==================================

st.divider()

st.subheader("🚨 Workload Alerts")

overloaded = workload[
    workload["Assigned Shifts"] > 5
]

if len(overloaded) > 0:

    for _, row in overloaded.iterrows():

        st.warning(
            f"{row['staff_name']} has "
            f"{row['Assigned Shifts']} shifts assigned."
        )

else:

    st.success(
        "No overloaded staff detected."
    )