# src/evaluate.py
import pandas as pd
import joblib
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# ================================
# 1. Load model, scaler, and features
# ================================
print("🔄 Loading model, scaler, and features...")
model = joblib.load("../models/churn_model.pkl")
scaler = joblib.load("../models/scaler.pkl")
features = joblib.load("../models/features.pkl")

# ================================
# 2. Load dataset
# ================================
print("📂 Loading dataset...")
data = pd.read_excel("../data/churn_data.xlsx")

# Drop ID column if exists
if "customerID" in data.columns:
    data = data.drop("customerID", axis=1)

# Encode categorical variables
data = pd.get_dummies(data, drop_first=True)

# Make sure evaluation dataset has the same columns as training
for col in features:
    if col not in data.columns:
        data[col] = 0
data = data[features + ["Churn_Yes"]]

# ================================
# 3. Preprocess features
# ================================
X = data.drop("Churn_Yes", axis=1)
y = data["Churn_Yes"]

# Scale
X_scaled = scaler.transform(X)

# ================================
# 4. Evaluate
# ================================
print("🤖 Running predictions...")
y_pred = model.predict(X_scaled)

print("\n📊 Model Evaluation Results:")
print("Accuracy:", accuracy_score(y, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y, y_pred))
print("\nClassification Report:\n", classification_report(y, y_pred))
