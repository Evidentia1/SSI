import streamlit as st
from extractor import extract_ssi_fields

st.set_page_config(page_title="SSI Extractor", layout="centered")

st.title("📄 SSI Data Extractor (AI-Powered)")

uploaded_files = st.file_uploader("Upload PDF/Image(s)", type=["pdf", "jpg", "jpeg", "png"], accept_multiple_files=True)
email_subject = st.text_input("Email Subject")

if st.button("Extract SSI Fields"):
    if not uploaded_files or not email_subject:
        st.warning("Please upload files and enter subject.")
    else:
        with st.spinner("Extracting via Gemini..."):
            result = extract_ssi_fields(email_subject, uploaded_files)
            st.success("Extraction complete!")
            st.json(result)
