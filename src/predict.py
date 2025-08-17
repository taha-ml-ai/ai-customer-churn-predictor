# predict.py
import pandas as pd
import numpy as np
import joblib

# Paths
MODEL_PATH = "../models/churn_model.pkl"
SCALER_PATH = "../models/scaler.pkl"
FEATURES_PATH = "../models/features.pkl"

print("🔄 Loading model, scaler, and features...")

# Load model, scaler, and feature list
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
feature_names = joblib.load(FEATURES_PATH)

print("✅ Model and preprocessing objects loaded successfully.")

# Sample input (update with your customer's data)
sample = {
    "gender": "Male",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 70.35,
    "TotalCharges": 845.5
}

# Convert to DataFrame
df = pd.DataFrame([sample])

# Load encoders if they exist
ENCODERS_PATH = "../models/encoders.pkl"
encoders = joblib.load(ENCODERS_PATH)

# Encode categorical variables
categorical_cols = [col for col in df.columns if df[col].dtype == "object"]
for col in categorical_cols:
    if col in encoders:
        df[col] = encoders[col].transform(df[col])
    else:
        # fallback: simple label encoding
        df[col] = pd.factorize(df[col])[0]

# Ensure all feature columns exist
for feat in feature_names:
    if feat not in df.columns:
        df[feat] = 0

# Keep only the columns the model expects
df_aligned = df[feature_names]

# Scale numerical columns
numerical_cols = df_aligned.select_dtypes(include=np.number).columns.tolist()
df_aligned[numerical_cols] = scaler.transform(df_aligned[numerical_cols])

# Make prediction
prediction = model.predict(df_aligned)
probability = model.predict_proba(df_aligned)[:, 1]

# Output result
print(f"Prediction: {'Churn' if prediction[0] else 'No Churn'}")
print(f"Churn Probability: {probability[0]:.2f}")
