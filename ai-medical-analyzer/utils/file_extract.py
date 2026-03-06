import pdfplumber
import docx
from PIL import Image, ImageFile
import pytesseract

ImageFile.LOAD_TRUNCATED_IMAGES = True

# 🔴 IMPORTANT — your Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                text += t + "\n"
    return text


def extract_text_from_docx(file_path: str) -> str:
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])


def extract_text_from_image(file_path: str) -> str:
    try:
        img = Image.open(file_path)
        text = pytesseract.image_to_string(img)
        print("OCR TEXT:", text)
        return text
    except Exception as e:
        print("OCR ERROR:", e)
        return ""



