import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

model = joblib.load('../model/rf_churn_model.pkl')
data = pd.read_csv('../data/churn_data.csv')
data = pd.get_dummies(data, drop_first=True)
X = data.drop('Churn', axis=1)
y = data['Churn']
y_pred = model.predict(X)
print('Accuracy:', accuracy_score(y, y_pred))
print('Confusion Matrix:\n', confusion_matrix(y, y_pred))
print('Classification Report:\n', classification_report(y, y_pred))
