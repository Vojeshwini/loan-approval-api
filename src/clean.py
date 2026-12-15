import pandas as pd

df= pd.read_csv("data/loan.csv")

df=df.drop(columns=["Loan_ID"])

