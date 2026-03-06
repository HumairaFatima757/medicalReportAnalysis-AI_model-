import joblib
import os
import re
import numpy as np
# diabetes_model = joblib.load("model/trained_models/diabetes_model.pkl")
# heart_model = joblib.load("model/trained_models/heart_model.pkl")

# Load models (paths relative to this file)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
diabetes_model = joblib.load(os.path.join(BASE_DIR, "trained_models", "diabetes_model.pkl"))
heart_model = joblib.load(os.path.join(BASE_DIR, "trained_models", "heart_model.pkl"))

# Reference ranges
REFERENCE_RANGES = {
    "Glucose": (70, 140),
    "Cholesterol": (0, 200),
}
# def predict_diseases(test_dict):
#     results = {}

#      # Diabetes Prediction
#     diabetes_features = np.array([[
#         test_dict.get("Glucose",0),
#         test_dict.get("BloodPressure",0),
#         test_dict.get("BMI",0),
#         test_dict.get("Insulin",0),
#         test_dict.get("Age",0)
#     ]])

#     diabetes_prob = diabetes_model.predict_proba(diabetes_features)[0][1]
#     results["diabetes_risk"] = round(float(diabetes_prob)*100,2)


#      # Heart Prediction
#     heart_features = np.array([[
#         test_dict.get("age",0),
#         test_dict.get("chol",0),
#         test_dict.get("trestbps",0),
#         test_dict.get("thalach",0),
#         test_dict.get("fbs",0),
#         test_dict.get("restecg",0),
#         test_dict.get("exang",0),
#         test_dict.get("oldpeak",0),
#         test_dict.get("ca",0),
#         test_dict.get("thal",0)
#     ]])
#     heart_prob = heart_model.predict_proba(heart_features)[0][1]
#     results["heart_risk"] = round(float(heart_prob)*100,2)
    

#       # Overall Health Score
#     overall_score = (results["diabetes_risk"] + results["heart_risk"])/2
#     if overall_score < 30:
#         results["overall_condition"] = "Healthy"
#     elif overall_score < 60:
#         results["overall_condition"] = "Moderate Risk"
#     else:
#         results["overall_condition"] = "High Risk"

#     return results




def predict_diseases(tests: dict) -> dict:
    results = {}
    # Dummy feature extraction example
    diabetes_features = np.array([[tests.get("Glucose",0), 0, 0, 0, 0]])
    heart_features = np.array([[tests.get("Cholesterol",0), 0, 0, 0, 0, 0, 0, 0, 0, 0]])

    results["diabetes_risk"] = round(float(diabetes_model.predict_proba(diabetes_features)[0][1])*100,2)
    results["heart_risk"] = round(float(heart_model.predict_proba(heart_features)[0][1])*100,2)

    overall = (results["diabetes_risk"] + results["heart_risk"])/2
    results["overall_condition"] = "Healthy" if overall<30 else "Moderate Risk" if overall<60 else "High Risk"
    return results




# ✅ Reference ranges
REFERENCE_RANGES = {
    "Glucose": (70, 140),
    "Cholesterol": (0, 200),
    "Urea": (2.5, 7.1),
    "Creatinine": (53, 115),
}


# 🧹 STEP 1 — Clean OCR Garbage
def clean_ocr_text(text: str) -> str:
    text = text.lower()

    replacements = {
        "seruim": "serum",
        "se srum": "serum",
        "srum": "serum",
        "cholesteroi": "cholesterol",
        "gluc0se": "glucose",
        "creatinin": "creatinine",
        "}": "",
        ")": "",
        "|": "",
        ":": ".",
    }

    for wrong, correct in replacements.items():
        text = text.replace(wrong, correct)

    return text


# 🔢 STEP 2 — Fix Broken OCR Numbers
def clean_number(raw: str):
    raw = raw.replace(":", ".")
    raw = re.sub(r"[^\d.]", "", raw)
    try:
        return float(raw)
    except:
        return None


# 🧠 STEP 3 — Extract Tests Intelligently
def extract_tests(text: str):
    lines = [l.strip() for l in text.split("\n") if l.strip()]
    tests = {}

    keyword_map = {
        "glucose": "Glucose",
        "cholesterol": "Cholesterol",
        "urea": "Urea",
        "creatinine": "Creatinine",
    }

    for i, line in enumerate(lines):
        for keyword, test_name in keyword_map.items():
            if keyword in line.lower():

                # Only look DOWN for the value
                for j in range(1, 8):  # check next 7 lines
                    if i + j < len(lines):
                        nums = re.findall(r"\d+[:\.]?\d*", lines[i + j])
                        if nums:
                            val = clean_number(nums[0])
                            if val is not None:
                                tests[test_name] = val
                                break

    return tests

# 📊 STEP 4 — Analyze Values
def analyze_tests(test_dict: dict):
    analysis = {}

    for test, value in test_dict.items():
        low, high = REFERENCE_RANGES.get(test, (0, 999))

        if value < low:
            status = "Low"
        elif value > high:
            status = "High"
        else:
            status = "Normal"

        analysis[test] = {
            "value": value,
            "status": status,
        }

    return analysis


# 🗣️ STEP 5 — Human Explanation
def explain_analysis(analysis: dict) -> str:
    explanation = []

    for test, data in analysis.items():
        if data["status"] == "High":
            explanation.append(f"{test} is HIGH. Please consult a doctor.")
        elif data["status"] == "Low":
            explanation.append(f"{test} is LOW. Medical attention recommended.")
        else:
            explanation.append(f"{test} is within normal range.")

    return "\n".join(explanation)
