# src/train.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import joblib

# ================================
# 1. Load dataset
# ================================
print("📂 Loading dataset...")
data = pd.read_excel("../data/churn_data.xlsx")

# Drop ID column if exists
if "customerID" in data.columns:
    data = data.drop("customerID", axis=1)

# ================================
# 2. Encode categorical variables
# ================================
print("🔤 Encoding categorical variables...")
data = pd.get_dummies(data, drop_first=True)

# ================================
# 3. Split features/labels
# ================================
X = data.drop("Churn_Yes", axis=1)  # after encoding, target becomes "Churn_Yes"
y = data["Churn_Yes"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# ================================
# 4. Scale features
# ================================
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ================================
# 5. Train model
# ================================
print("🤖 Training model...")
model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

# ================================
# 6. Save artifacts
# ================================
joblib.dump(model, "../models/churn_model.pkl")
joblib.dump(scaler, "../models/scaler.pkl")
joblib.dump(X.columns.tolist(), "../models/features.pkl")  # save feature list

print("✅ Training complete. Model, scaler, and features saved!")
