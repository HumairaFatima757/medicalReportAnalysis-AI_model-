import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os 

data = pd.read_csv("heart.csv") 

# Features and target
X = data[["age","chol","trestbps","thalach","fbs","restecg","exang","oldpeak","ca","thal"]]
y = data["target"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)


# Accuracy check
preds = model.predict(X_test)
print("Heart Disease Model Accuracy:", accuracy_score(y_test, preds))


# Get folder of the current script
script_dir = os.path.dirname(os.path.abspath(__file__))

# Path to save the model
model_path = os.path.join(script_dir, "heart_model.pkl")

joblib.dump(model, model_path)

# Save model
# joblib.dump(model, "model/heart_model.pkl")
print("Heart Disease model saved successfully.")