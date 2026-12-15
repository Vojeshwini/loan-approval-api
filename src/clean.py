"""
STEP 2 EXAMPLE: cleaning the loan data.


"""

import pandas as pd

# 1. Load the data
df = pd.read_csv("data/loan.csv")

# 2. Remove the ID column (it is only a label, not useful for prediction)
df = df.drop(columns=["Loan_ID"])

# 3. Fill missing NUMBER columns with the median (middle value)
for col in ["LoanAmount", "Loan_Amount_Term", "Credit_History"]:
    df[col] = df[col].fillna(df[col].median())

# 4. Fill missing TEXT columns with the most common value
for col in ["Gender", "Married", "Dependents", "Self_Employed"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# 5. Convert text to numbers (models only understand numbers)
df["Dependents"] = df["Dependents"].replace("3+", "3").astype(int)
df["Gender"] = df["Gender"].map({"Male": 1, "Female": 0})
df["Married"] = df["Married"].map({"Yes": 1, "No": 0})
df["Education"] = df["Education"].map({"Graduate": 1, "Not Graduate": 0})
df["Self_Employed"] = df["Self_Employed"].map({"Yes": 1, "No": 0})
df["Property_Area"] = df["Property_Area"].map({"Rural": 0, "Semiurban": 1, "Urban": 2})

# 6. Convert the output column: Y = approved (1), N = rejected (0)
df["Loan_Status"] = df["Loan_Status"].map({"Y": 1, "N": 0})

# 7. Check the result and save a clean copy
print(df.isnull().sum())
print(df.head())
df.to_csv("data/loan_clean.csv", index=False)
print("Saved data/loan_clean.csv")