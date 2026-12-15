from io import BytesIO
from pathlib import Path
import pdfplumber
from docx import Document

def extract_text(uploaded_file) -> str:
    """Extract text from a Streamlit UploadedFile (PDF, DOCX or TXT)."""
    suffix = Path(uploaded_file.name).suffix.lower()
    raw = uploaded_file.getvalue()

    if suffix == ".txt":
        return raw.decode("utf-8", errors="ignore")
    if suffix == ".pdf":
        pages = []
        with pdfplumber.open(BytesIO(raw)) as pdf:
            for page in pdf.pages:
                pages.append(page.extract_text() or "")
        return "\n".join(pages)
    if suffix == ".docx":
        doc = Document(BytesIO(raw))
        return "\n".join(p.text for p in doc.paragraphs)
    raise ValueError("Unsupported file type. Please upload PDF, DOCX, or TXT.")
