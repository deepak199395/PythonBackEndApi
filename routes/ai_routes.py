from fastapi import APIRouter
import google.generativeai as genai
from utils.ocr_helper import extract_text_from_image, extract_text_from_pdf
router = APIRouter()

# 🔐 Add your API key
genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-pro")

@router.post("/verify-document")
def verify_document(file_path: str):
    
    # 🔍 Detect file type
    if file_path.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)
    else:
        text = extract_text_from_image(file_path)

    # 🤖 Send to Gemini
    prompt = f"""
    Analyze this legal document and determine:
    1. Is it REAL or FAKE?
    2. Give confidence %
    3. Highlight suspicious points
    
    Document:
    {text}
    """

    response = model.generate_content(prompt)

    return {
        "extracted_text": text[:1000],  # limit output
        "ai_result": response.text
    }