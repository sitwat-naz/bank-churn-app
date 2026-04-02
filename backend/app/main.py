from fastapi import FastAPI
from pydantic import BaseModel
from app.model import predict_churn

app = FastAPI(title="Bank Churn Prediction API")

# Request schema
class CustomerFeatures(BaseModel):
    CreditScore: int
    Geography: str       # "France", "Germany", "Spain"
    Gender: str          # "Male", "Female"
    Age: int
    Tenure: int
    Balance: float
    NumOfProducts: int
    HasCrCard: int       # 0 or 1
    IsActiveMember: int  # 0 or 1
    EstimatedSalary: float

@app.get("/")
def root():
    return {"message": "Welcome to Bank Churn Prediction API 🏦"}

@app.post("/predict")
def predict(data: CustomerFeatures):
    features = data.dict()
    prediction = predict_churn(features)
    result = "Yes" if prediction == 1 else "No"
    return {
        "churn_prediction": prediction,
        "churn": result,
        "message": f"Customer is likely to churn: {result}"
    }
