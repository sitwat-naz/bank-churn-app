import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import pickle

# Load dataset
df = pd.read_csv("Churn_Modelling.csv")

# Drop irrelevant columns
df = df.drop(columns=["CustomerId", "Surname"])

# Rename columns to remove spaces
df = df.rename(columns={
    "Num Of Products": "NumOfProducts",
    "Has Credit Card": "HasCrCard",
    "Is Active Member": "IsActiveMember",
    "Estimated Salary": "EstimatedSalary"
})

# Features and target
X = df.drop(columns=["Churn"])
y = df["Churn"]

# Categorical and numerical columns
categorical_cols = ["Geography", "Gender"]
numerical_cols = [c for c in X.columns if c not in categorical_cols]

# Preprocessing pipeline
preprocessor = ColumnTransformer(transformers=[
    ("cat", OneHotEncoder(drop="first"), categorical_cols)
], remainder="passthrough")

# Full pipeline with model
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(n_estimators=100, random_state=42))
])

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred):.4f}")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Save model
with open("backend/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("\n✅ model.pkl saved to backend/")
