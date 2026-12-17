"""
STEP 3 EXAMPLE: training the Random Forest model.

How to use this file:
1. READ it and understand every line.
2. Type it yourself into src/train.py (do not just copy-paste).
3. Run it from the project folder:  python src/train.py
"""

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

# 1. Load the CLEAN data made in Step 2
df = pd.read_csv("data/loan_clean.csv")

# 2. Split into inputs (X) and output (y)
X = df.drop(columns=["Loan_Status"])  # everything except the answer
y = df["Loan_Status"]                 # the answer: 1 = approved, 0 = rejected

# 3. Split into training data (80%) and test data (20%)
#    The model learns from the training part and is checked on the test part.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Create and train the Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Test the model on data it has never seen
predictions = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# 6. Save the model and the column order (the API will need both)
joblib.dump(model, "models/loan_model.pkl")
joblib.dump(list(X.columns), "models/feature_columns.pkl")
print("Saved models/loan_model.pkl")