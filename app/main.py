"""
STEP 4 EXAMPLE: the FastAPI prediction API.

How to use this file:
1. READ it and understand every line.
2. Type it yourself into app/main.py (do not just copy-paste).
3. Run from the project folder:  uvicorn app.main:app --reload
4. Open in browser:  http://127.0.0.1:8000/docs
"""

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Loan Approval API")
print("Open the API here: http://localhost:8000/docs", flush=True)

# Load the saved model and the column order from Step 3
model = joblib.load("models/loan_model.pkl")
feature_columns = joblib.load("models/feature_columns.pkl")


# The input the API expects (same numbers used in training)
class LoanApplication(BaseModel):
    Gender: int             # 1 = Male, 0 = Female
    Married: int            # 1 = Yes, 0 = No
    Dependents: int         # 0, 1, 2, 3
    Education: int          # 1 = Graduate, 0 = Not Graduate
    Self_Employed: int      # 1 = Yes, 0 = No
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float   # 1 = good history, 0 = bad
    Property_Area: int      # 0 = Rural, 1 = Semiurban, 2 = Urban


@app.get("/")
def home():
    return {"message": "Loan Approval API is running"}


@app.post("/predict")
def predict(application: LoanApplication):
    # Turn the input into a table with the same column order as training
    data = pd.DataFrame([application.model_dump()])[feature_columns]

    prediction = int(model.predict(data)[0])
    probability = float(model.predict_proba(data)[0][1])

    return {
        "prediction": "Approved" if prediction == 1 else "Rejected",
        "approval_probability": round(probability, 3),
    }