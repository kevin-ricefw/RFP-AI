import os
import re
from typing import List
from PyPDF2 import PdfReader
from docx import Document


def extract_text_from_pdf(file_path: str) -> str:
    """Extract plain text from a PDF file."""
    text_parts: List[str] = []
    reader = PdfReader(file_path)
    for page in reader.pages:
        text_parts.append(page.extract_text() or "")
    return "\n".join(text_parts)


def extract_text_from_docx(file_path: str) -> str:
    """Extract plain text from a DOCX file."""
    document = Document(file_path)
    paragraphs = [paragraph.text for paragraph in document.paragraphs]
    return "\n".join(paragraphs)


def split_text_into_sections(text: str) -> List[dict]:
    """Split text into simple sections using heading-like patterns."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    sections: List[dict] = []
    current_title = "Introduction"
    current_text: List[str] = []

    heading_pattern = re.compile(r"^(Section|Chapter|Article|Part|[A-Z][A-Za-z0-9 ]{2,50}):?$")

    for line in lines:
        if heading_pattern.match(line):
            if current_text:
                sections.append({
                    "section_title": current_title,
                    "section_text": " ".join(current_text).strip(),
                })
            current_title = line
            current_text = []
        else:
            current_text.append(line)

    if current_text:
        sections.append({
            "section_title": current_title,
            "section_text": " ".join(current_text).strip(),
        })

    if not sections:
        sections.append({"section_title": "Full document", "section_text": text.strip()})

    return sections


def parse_rfp_file(file_path: str) -> List[dict]:
    """Parse an uploaded RFP/RFE file and return sections."""
    _, extension = os.path.splitext(file_path.lower())
    if extension == ".pdf":
        raw_text = extract_text_from_pdf(file_path)
    elif extension == ".docx":
        raw_text = extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file type")

    return split_text_into_sections(raw_text)
