from io import BytesIO

from docx import Document
from pypdf import PdfReader


def extract_text(uploaded_file):
    """Uploaded PDF ya DOCX file se text nikaalta hai."""
    filename = uploaded_file.name.lower()
    content = uploaded_file.getvalue()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(content))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)

    elif filename.endswith(".docx"):
        document = Document(BytesIO(content))
        text = "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    else:
        raise ValueError("Sirf PDF aur DOCX files supported hain.")

    if not text.strip():
        raise ValueError(
            "File se text nahi mila. Agar PDF scanned image hai, toh OCR ki zaroorat hogi."
        )

    return text
