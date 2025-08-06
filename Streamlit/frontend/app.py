import streamlit as st
from PIL import Image
import fitz
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from backend.utils.gemini_extractor import extract_ssi_from_files

st.set_page_config(page_title="SSI Extractor", layout="centered")

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #1e1e2f, #34314c);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}
h1, h4, h5, .stTextInput>div>input, .stTextArea>div>textarea {
    font-family: 'Segoe UI', sans-serif;
    color: white;
}
.stButton > button {
    background: linear-gradient(to right, #00c6ff, #0072ff);
    color: white;
    font-weight: bold;
    padding: 10px 24px;
    border: none;
    border-radius: 8px;
    margin-top: 25px;
    transition: 0.3s ease-in-out;
}
.stButton > button:hover {
    background: linear-gradient(to right, #0072ff, #00c6ff);
    transform: scale(1.03);
}
.container-box {
    background: rgba(255, 255, 255, 0.06);
    padding: 2.2rem;
    border-radius: 1rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 40px rgba(0,0,0,0.4);
    border: 1px solid rgba(255,255,255,0.15);
    max-width: 800px;
    margin: auto;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

st.title("📩 SSI Data Extractor – AI Powered")
st.markdown("Upload one or more files (PDF, JPG, PNG) containing SSI data. Gemini will extract all relevant fields automatically.")

with st.container():
    st.markdown('<div class="container-box">', unsafe_allow_html=True)

    subject = st.text_input("✉️ Email Subject (Optional)", placeholder="e.g. Standard Settlement Instruction – HSBC")
    uploaded_files = st.file_uploader("📁 Upload Files", accept_multiple_files=True, type=["pdf", "jpg", "jpeg", "png"])

    if st.button("🚀 Extract SSI Fields"):
        if not uploaded_files:
            st.warning("Please upload at least one file.")
        else:
            with st.spinner("Extracting with Gemini..."):
                results = extract_ssi_from_files(uploaded_files, subject)
            st.success("✅ Extraction Complete!")

            for i, res in enumerate(results, 1):
                st.subheader(f"📄 File {i}: {res.get('filename')}")
                if "ssi_fields" in res:
                    st.markdown(f"```yaml\n{res['ssi_fields']}\n```")
                else:
                    st.error(res.get("error", "Unknown error"))

    st.markdown('</div>', unsafe_allow_html=True)
