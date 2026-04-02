import pickle
import pandas as pd
import os

# Load model from backend/model.pkl
MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "model.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict_churn(features_dict: dict) -> int:
    """
    Accepts a dictionary of feature values.
    Returns predicted class: 0 (No Churn) or 1 (Churn).
    """
    df = pd.DataFrame([features_dict])
    prediction = model.predict(df)
    return int(prediction[0])
