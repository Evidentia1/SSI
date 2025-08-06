# backend/utils/gemini_extractor.py

import openai
import fitz  # PyMuPDF
from PIL import Image
import io
import os
from dotenv import load_dotenv
import base64

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

MODEL_NAME = "gpt-4o"

def extract_text_from_pdf(file_bytes):
    try:
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        return f"[Error reading PDF: {str(e)}]"

def extract_base64_image(file):
    image = Image.open(file).convert("RGB")
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{img_b64}"

def query_openai(prompt):
    try:
        response = openai.ChatCompletion.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"[OpenAI API Error: {str(e)}]"

def extract_ssi_from_files(files, subject=""):
    results = []
    for file in files:
        name = file.name.lower()
        try:
            if name.endswith(".pdf"):
                pdf_bytes = file.read()
                text = extract_text_from_pdf(pdf_bytes)
                prompt = build_prompt(subject, text)
                response_text = query_openai(prompt)
                results.append({
                    "filename": name,
                    "ssi_fields": response_text
                })
            elif name.endswith((".jpg", ".jpeg", ".png")):
                image_b64 = extract_base64_image(file)
                prompt = build_prompt(subject, f"[Image below in base64 format]\n{image_b64}")
                response_text = query_openai(prompt)
                results.append({
                    "filename": name,
                    "ssi_fields": response_text
                })
            else:
                results.append({
                    "filename": name,
                    "error": "❌ Unsupported file format"
                })
        except Exception as e:
            results.append({
                "filename": name,
                "error": f"❌ Extraction failed: {str(e)}"
            })
    return results

def build_prompt(subject, content):
    return f"""
You are an expert at parsing Standard Settlement Instruction (SSI) data.

Please extract the following fields clearly:
• Beneficiary Bank Name  
• Account Number or IBAN  
• SWIFT Code / BIC  
• Beneficiary Name  
• Intermediary Bank (if present)  
• Currency  
• Notes or remarks  

Email Subject: {subject}

---  
Document Content:  
{content[:3500]}  
---

Return only structured field-value pairs.
"""
