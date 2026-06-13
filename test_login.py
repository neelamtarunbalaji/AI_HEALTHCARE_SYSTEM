import streamlit as st

st.title("🏥 AI Healthcare System")

tab1, tab2 = st.tabs(["Login", "Register"])

with tab1:
    st.text_input("Username", key="login_username")
    st.text_input("Password", type="password", key="login_password")

with tab2:
    st.text_input("Username", key="register_username")
    st.text_input("Email", key="register_email")
    st.text_input("Password", type="password", key="register_password")

st.success("Working")