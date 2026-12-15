import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score , classification_report
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/loan_clean.csv")
X=df.drop(columns=["Loan_Status"])
y=df["Loan_Status"]

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42, stratify=y)





