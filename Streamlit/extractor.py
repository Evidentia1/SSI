import fitz  # PyMuPDF

def extract_text_from_file(file):
    if file.type == "application/pdf":
        doc = fitz.open(stream=file.read(), filetype="pdf")
        return "\n".join(page.get_text() for page in doc)
    elif "image" in file.type:
        return f"[Image uploaded: {file.name}]"
    return ""

def extract_ssi_fields(subject, files):
    # Simulated Gemini LLM logic for now
    full_text = "\n\n".join([extract_text_from_file(f) for f in files])
    prompt = f"""You are an expert in finance. From the email subject: "{subject}" and content below, extract SSI fields like:
- Beneficiary Name
- Bank Name
- SWIFT Code
- Account Number
- Intermediary Bank (if any)
- Currency

Content:
{full_text}
"""
    # For now, mock Gemini reply
    return {
        "Beneficiary Name": "ABC Corp",
        "Bank Name": "JP Morgan Chase",
        "SWIFT Code": "CHASUS33",
        "Account Number": "123456789",
        "Currency": "USD",
        "Subject": subject,
        "Raw Text": full_text[:500]  # trimmed
    }
