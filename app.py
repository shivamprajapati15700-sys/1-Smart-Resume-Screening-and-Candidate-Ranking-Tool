import os
import io
import streamlit as st
from pypdf import PdfReader
from docx import Document
from openai import OpenAI

st.set_page_config(page_title="Resume Checker", page_icon="📄")
st.title("📄 Resume Checker")
st.write("PDF ya DOCX resume upload karo—main uski problems aur improvements bataunga.")

def extract_text(uploaded_file):
    data = uploaded_file.getvalue()
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif filename.endswith(".docx"):
        doc = Document(io.BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs)

    raise ValueError("Sirf PDF aur DOCX files supported hain.")

def get_api_key():
    try:
        return st.secrets["OPENAI_API_KEY"]
    except Exception:
        return os.getenv("OPENAI_API_KEY")

uploaded_file = st.file_uploader("Apna resume upload karo", type=["pdf", "docx"])

if uploaded_file:
    try:
        resume_text = extract_text(uploaded_file).strip()

        if not resume_text:
            st.error("Resume se text nahi mil paaya. Agar PDF scanned image hai, text-based PDF ya DOCX try karo.")
        elif len(resume_text) > 30000:
            st.error("Resume bahut lamba hai. Please shorter resume upload karo.")
        else:
            api_key = get_api_key()

            if not api_key:
                st.error("API key set nahi hai. Streamlit Secrets mein OPENAI_API_KEY add karo.")
            else:
                with st.spinner("Resume check ho raha hai..."):
                    client = OpenAI(api_key=api_key)
                    response = client.responses.create(
                        model="gpt-4o-mini",
                        instructions=(
                            "You are a practical resume reviewer. Review only the resume text provided. "
                            "Do not invent facts or assume a target job. Reply in simple Hindi/Hinglish. "
                            "Give: overall assessment, top problems ranked by importance, missing information "
                            "or sections (only if genuinely missing), formatting/ATS concerns, and specific "
                            "actionable improvements. Quote short examples from the resume when useful. "
                            "Be constructive and never repeat personal contact details."
                        ),
                        input=f"Review this resume:\n\n{resume_text}",
                    )
                    st.subheader("Resume review")
                    st.markdown(response.output_text)

    except Exception as e:
        st.error(f"Resume process nahi ho paaya: {e}")

