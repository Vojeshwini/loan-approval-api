"""
STEP 9 EXAMPLE: Streamlit front end for the Loan Approval API.

How to use this file:
1. READ it and understand every part (comments explain each one).
2. Create a folder named  frontend  in the project folder.
3. Create a file  frontend/streamlit_app.py  and type this code into it.
4. Make sure the Docker container is running (docker ps shows loan-api).
5. Run from the project folder:  streamlit run frontend/streamlit_app.py
"""

import requests
import streamlit as st

# Where your API (the Docker container) is listening
API_URL = "http://localhost:8000/predict"

st.title("Loan Approval Predictor")
st.write("Enter the applicant's details and click Predict.")

# Two columns to keep the form tidy
left, right = st.columns(2)

with left:
    gender = st.selectbox("Gender", ["Male", "Female"])
    married = st.selectbox("Married", ["Yes", "No"])
    dependents = st.selectbox("Dependents", [0, 1, 2, 3])
    education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    self_employed = st.selectbox("Self employed", ["No", "Yes"])
    property_area = st.selectbox("Property area", ["Rural", "Semiurban", "Urban"])

with right:
    applicant_income = st.number_input("Applicant income", min_value=0, value=5000)
    coapplicant_income = st.number_input("Coapplicant income", min_value=0, value=0)
    loan_amount = st.number_input("Loan amount (in thousands)", min_value=0, value=130)
    loan_term = st.number_input("Loan term (months)", min_value=0, value=360)
    credit_history = st.selectbox("Credit history", ["Good", "Bad"])

if st.button("Predict"):
    # Convert the form choices into the numbers the API expects
    payload = {
        "Gender": 1 if gender == "Male" else 0,
        "Married": 1 if married == "Yes" else 0,
        "Dependents": dependents,
        "Education": 1 if education == "Graduate" else 0,
        "Self_Employed": 1 if self_employed == "Yes" else 0,
        "ApplicantIncome": applicant_income,
        "CoapplicantIncome": coapplicant_income,
        "LoanAmount": loan_amount,
        "Loan_Amount_Term": loan_term,
        "Credit_History": 1 if credit_history == "Good" else 0,
        "Property_Area": {"Rural": 0, "Semiurban": 1, "Urban": 2}[property_area],
    }

    try:
        # Send the details to the API, just like Swagger did
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        result = response.json()

        if result["prediction"] == "Approved":
            st.success("Loan Approved")
        else:
            st.error("Loan Rejected")
        st.write("Approval probability:", result["approval_probability"])

    except requests.exceptions.RequestException:
        st.error("Could not reach the API. Is the Docker container running on port 8000?")