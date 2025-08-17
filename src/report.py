# report.py
import os
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, roc_curve, auc
import pandas as pd

# Paths
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "../models/churn_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "../models/scaler.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "../models/features.pkl")
DATA_PATH = os.path.join(BASE_DIR, "../data/churn_data.csv")

# Load model, scaler, and features
model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
features = joblib.load(FEATURES_PATH)

# Load dataset
df = pd.read_csv(DATA_PATH)
if "customerID" in df.columns:
    df.drop("customerID", axis=1, inplace=True)
df = df.dropna()

X = df.drop("Churn", axis=1)
y = df["Churn"]

# Scale features
X_scaled = scaler.transform(X)

# Predictions
y_pred = model.predict(X_scaled)
y_prob = model.predict_proba(X_scaled)[:, 1]

# 1. Classification Report
print("\n[REPORT] Classification Report:\n")
print(classification_report(y, y_pred))

# 2. Confusion Matrix Heatmap
cm = confusion_matrix(y, y_pred)
plt.figure(figsize=(6, 4))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=[0, 1], yticklabels=[0, 1])
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# 3. ROC Curve
fpr, tpr, _ = roc_curve(y, y_prob)
roc_auc = auc(fpr, tpr)
plt.figure(figsize=(6, 4))
plt.plot(fpr, tpr, color="blue", lw=2, label=f"AUC = {roc_auc:.2f}")
plt.plot([0, 1], [0, 1], color="red", linestyle="--")
plt.title("ROC Curve")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend(loc="lower right")
plt.show()

# 4. Feature Importance (Logistic Coefficients)
importance = model.coef_[0]
feat_importance = pd.DataFrame({"Feature": features, "Importance": importance})
feat_importance = feat_importance.sort_values(by="Importance", ascending=False)

plt.figure(figsize=(8, 6))
sns.barplot(x="Importance", y="Feature", data=feat_importance)
plt.title("Feature Importance (Logistic Regression Coefficients)")
plt.show()
