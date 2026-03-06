
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil, os
from model import analyzer
from utils.file_extract import extract_text_from_pdf, extract_text_from_docx, extract_text_from_image
import uuid
import os


# from utils.file_extract import (
#     extract_text_from_pdf,
#     extract_text_from_docx,
#     extract_text_from_image,
# )

# from model.analyzer import extract_tests, analyze_tests, explain_analysis,clean_ocr_text,clean_number

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("API.PY IS RUNNING 🚀")
class Report(BaseModel):
    report: str


@app.post("/analyze")
def analyze_report(data: Report):
    text = analyzer.clean_ocr_text(data.report)
    tests = analyzer.extract_tests(text)
    lab_analysis = analyzer.analyze_tests(tests)
    disease_risks = analyzer.predict_diseases(tests)
    explanation = analyzer.explain_analysis(lab_analysis)
    return {"analysis": lab_analysis, "disease_risks": disease_risks, "explanation": explanation}


@app.post("/analyze-file")


@app.post("/analyze-file")
async def analyze_file(file: UploadFile = File(...)):
    temp_file = f"temp_{uuid.uuid4()}_{file.filename}"

    try:
        with open(temp_file, "wb") as f:
            shutil.copyfileobj(file.file, f)

        ext = file.filename.split(".")[-1].lower()

        if ext == "pdf":
            text = extract_text_from_pdf(temp_file)
        elif ext in ["docx", "doc"]:
            text = extract_text_from_docx(temp_file)
        elif ext in ["png", "jpg", "jpeg"]:
            text = extract_text_from_image(temp_file)
        else:
            return {"error": "Unsupported file type"}

        text = analyzer.clean_ocr_text(text)
        tests = analyzer.extract_tests(text)
        lab_analysis = analyzer.analyze_tests(tests)
        disease_risks = analyzer.predict_diseases(tests)
        explanation = analyzer.explain_analysis(lab_analysis)

        return {
            "analysis": lab_analysis,
            "disease_risks": disease_risks,
            "explanation": explanation
        }

    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)