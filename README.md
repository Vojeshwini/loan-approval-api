# Loan Approval Prediction API

A machine learning API that predicts whether a loan application will be **Approved** or **Rejected**. Built with Python, scikit-learn and FastAPI, and packaged in a Docker container.

## Tech stack
Python, pandas, scikit-learn (Random Forest), FastAPI, Uvicorn, Docker, GitHub, Docker Hub

## Dataset
Loan Prediction Problem Dataset from Kaggle (614 rows, 13 columns). Missing values were filled with the median (numbers) or the most common value (text), and text columns were converted to numbers.

## Model results
A Random Forest classifier trained on 80% of the data and tested on the remaining 20%:
- Accuracy: **83.7%**
- The model finds approved loans well (recall 0.93) but misses some rejected ones (recall 0.63), because the dataset has more approvals than rejections.

## Project structure

    app/          FastAPI application (main.py)
    src/          data cleaning and model training scripts
    data/         dataset
    models/       saved model and feature list
    Dockerfile    container instructions
    requirements.txt

## Run with Docker

    docker run -p 8000:8000 vojeshwini/loan-approval-api:v1

Then open **http://localhost:8000/docs** in your browser and use the Swagger page to test `POST /predict`.

## Example request

    {
      "Gender": 1,
      "Married": 1,
      "Dependents": 0,
      "Education": 1,
      "Self_Employed": 0,
      "ApplicantIncome": 5000,
      "CoapplicantIncome": 1500,
      "LoanAmount": 130,
      "Loan_Amount_Term": 360,
      "Credit_History": 1,
      "Property_Area": 2
    }

## Example response

    {
      "prediction": "Approved",
      "approval_probability": 0.9
    }

## Input encoding

| Field | Values |
|---|---|
| Gender | 1 = Male, 0 = Female |
| Married | 1 = Yes, 0 = No |
| Dependents | 0, 1, 2, 3 (3 means 3 or more) |
| Education | 1 = Graduate, 0 = Not Graduate |
| Self_Employed | 1 = Yes, 0 = No |
| Credit_History | 1 = good, 0 = bad |
| Property_Area | 0 = Rural, 1 = Semiurban, 2 = Urban |

## Run locally without Docker

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python src/clean.py
    python src/train.py
    uvicorn app.main:app --reload

## Links
- Docker Hub: https://hub.docker.com/r/vojeshwini/loan-approval-api
- GitHub: https://github.com/Vojeshwini/loan-approval-api

## Note
This is a learning project. It should not be used to make real lending decisions.
