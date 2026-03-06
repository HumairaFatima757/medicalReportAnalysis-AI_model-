import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os


data = pd.read_csv("Diabetes_prediction.csv")  # your diabetes CSV path

# Features and target
X = data[["Glucose","BloodPressure","BMI","Insulin","Age"]]
y = data["Diagnosis"]


# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Accuracy check
preds = model.predict(X_test)
print("Diabetes Model Accuracy:", accuracy_score(y_test, preds))


# Get folder of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Path to save the model
model_path = os.path.join(script_dir, "diabetes_model.pkl")

joblib.dump(model, model_path)
# Save model
# joblib.dump(model, "model/diabetes_model.pkl")
print("Diabetes model saved successfully.")
