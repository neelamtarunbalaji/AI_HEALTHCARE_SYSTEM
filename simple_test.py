import streamlit as st

st.title("Simple Test")

name = st.text_input("Name")
email = st.text_input("Email")

st.write("Name:", name)
st.write("Email:", email)