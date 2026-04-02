import streamlit as st
import requests

st.set_page_config(page_title="Bank Churn Predictor", page_icon="🏦", layout="centered")

st.title("🏦 Bank Customer Churn Predictor")
st.markdown("Enter customer details below to predict whether they will churn.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=650)
    geography = st.selectbox("Geography", ["France", "Germany", "Spain"])
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", min_value=18, max_value=100, value=40)
    tenure = st.number_input("Tenure (years)", min_value=0, max_value=10, value=5)

with col2:
    balance = st.number_input("Balance", min_value=0.0, max_value=300000.0, value=50000.0)
    num_products = st.number_input("Number of Products", min_value=1, max_value=4, value=2)
    has_cr_card = st.selectbox("Has Credit Card?", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    is_active = st.selectbox("Is Active Member?", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    salary = st.number_input("Estimated Salary", min_value=0.0, max_value=250000.0, value=75000.0)

st.divider()

if st.button("🔍 Predict Churn", use_container_width=True):
    payload = {
        "CreditScore": int(credit_score),
        "Geography": geography,
        "Gender": gender,
        "Age": int(age),
        "Tenure": int(tenure),
        "Balance": float(balance),
        "NumOfProducts": int(num_products),
        "HasCrCard": int(has_cr_card),
        "IsActiveMember": int(is_active),
        "EstimatedSalary": float(salary)
    }

    try:
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()

        if result["churn_prediction"] == 1:
            st.error(f"⚠️ Prediction: **Churn = YES** — This customer is likely to leave.")
        else:
            st.success(f"✅ Prediction: **Churn = NO** — This customer is likely to stay.")

        st.json(result)

    except Exception as e:
        st.error(f"❌ Could not connect to backend. Make sure FastAPI is running.\nError: {e}")
