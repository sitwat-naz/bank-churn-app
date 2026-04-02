# Bank Churn Prediction App

## How to Run

### 1. Train the model
```bash
cd bank_churn_app
python train_model.py
```

### 2. Run Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 3. Run Frontend (new terminal)
```bash
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

## Example Prediction
**Input:** Age: 40, Balance: 50000, Tenure: 5, Geography: France, Gender: Male  
**Output:** `{"churn_prediction": 0, "churn": "No"}`

## Preprocessing
- Dropped: RowNumber, CustomerId, Surname
- OneHotEncoded: Geography, Gender (drop first)
- Model: RandomForestClassifier (100 estimators)