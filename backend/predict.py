import os
import joblib
import pandas as pd
import numpy as np

# Make paths relative to project root
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'models'))

# Load model, scaler, and feature list
model = joblib.load(os.path.join(BASE_DIR, "churn_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "scaler.pkl"))
feature_names = joblib.load(os.path.join(BASE_DIR, "features.pkl"))

def predict_churn(input_dict):
    """
    input_dict: dict with keys matching original features (Gender, Tenure, MonthlyCharges, etc.)
    Returns: dict with prediction and probability
    """
    df = pd.DataFrame([input_dict])

    # One-hot encoding for categorical features
    df_encoded = pd.get_dummies(df)

    # Align to training features
    df_aligned = df_encoded.reindex(columns=feature_names, fill_value=0)

    # Scale numerical columns (assuming original scaler was fitted on numerical columns only)
    num_cols = ['Tenure', 'MonthlyCharges', 'TotalCharges', 'SeniorCitizen']
    df_aligned[num_cols] = scaler.transform(df_aligned[num_cols])

    # Make prediction
    pred = model.predict(df_aligned)[0]
    prob = model.predict_proba(df_aligned)[0][1]

    return {"churn": bool(pred), "probability": float(prob)}
