import streamlit as st
import pandas as pd

from database.db import engine
from utils.auth import hash_password
from utils.auth import verify_password

st.title("🏥 Healthcare Authentication")

tab1, tab2 = st.tabs(["Login", "Register"])

# --------------------
# LOGIN
# --------------------

with tab1:

    username = st.text_input(
        "Username",
        key="login_user"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_pass"
    )

    if st.button("Login"):

        query = f"""
        SELECT *
        FROM users
        WHERE username='{username}'
        """

        user = pd.read_sql(
            query,
            engine
        )

        if len(user) == 0:

            st.error("User not found")

        else:

            stored_password = user.iloc[0]["password"]

            if verify_password(
                password,
                stored_password
            ):

                st.success(
                    "Login Successful"
                )

                st.session_state.username = username

                st.session_state.role = (
                    user.iloc[0]["role"]
                )

            else:

                st.error(
                    "Invalid Password"
                )

# --------------------
# REGISTER
# --------------------

with tab2:

    username = st.text_input(
        "Username",
        key="reg_user"
    )

    email = st.text_input(
        "Email",
        key="reg_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="reg_pass"
    )

    role = st.selectbox(
        "Role",
        [
            "Admin",
            "Doctor",
            "Patient"
        ]
    )

    if st.button("Register"):

        existing = pd.read_sql(
            f"""
            SELECT *
            FROM users
            WHERE username='{username}'
            """,
            engine
        )

        if len(existing) > 0:

            st.error(
                "Username already exists"
            )

        else:

            hashed = hash_password(
                password
            )

            query = f"""
            INSERT INTO users
            (
                username,
                email,
                password,
                role
            )
            VALUES
            (
                '{username}',
                '{email}',
                '{hashed}',
                '{role}'
            )
            """

            with engine.begin() as conn:

                conn.exec_driver_sql(
                    query
                )

            st.success(
                "Registration Successful"
            )