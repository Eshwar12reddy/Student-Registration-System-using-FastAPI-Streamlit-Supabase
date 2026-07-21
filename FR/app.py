import streamlit as st
import requests

st.title("Student Registration")

name = st.text_input("Enter Name")

age = st.number_input(
    "Enter Age",
    min_value=18,
    max_value=60
)

department = st.selectbox(
    "Department",
    [
        "AI&DS",
        "CSE",
        "ECE",
        "EEE"
    ]
)

if st.button("Submit"):

    data = {
        "name": name,
        "age": age,
        "department": department
    }

    response = requests.post(
        "http://127.0.0.1:8000/student",
        json=data
    )

    # Display the response from the backend
    st.write(response.json())

    if response.status_code == 200:
        st.success("Student Added Successfully")
    else:
        st.error("Failed to Add Student")