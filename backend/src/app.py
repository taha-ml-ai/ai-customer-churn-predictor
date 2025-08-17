from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='AI Customer Churn Predictor')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])
model = joblib.load('../model/rf_churn_model.pkl')

class Customer(BaseModel):
    Gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    Tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/predict')
def predict(customer: Customer):
    df = pd.DataFrame([customer.dict()])
    df = pd.get_dummies(df, drop_first=True)
    model_cols = model.feature_names_in_
    for c in model_cols:
        if c not in df.columns:
            df[c] = 0
    df = df[model_cols]
    pred = model.predict(df)[0]
    return {'churn': bool(pred)}
