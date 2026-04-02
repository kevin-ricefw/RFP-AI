import os
from typing import List
from app.services.parser_service import extract_text_from_pdf, extract_text_from_docx

PROJECTS_DIR = os.path.join("data", "projects")
SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def _extract_text(file_path: str) -> str:
    _, extension = os.path.splitext(file_path.lower())
    if extension == ".pdf":
        return extract_text_from_pdf(file_path)
    if extension == ".docx":
        return extract_text_from_docx(file_path)
    return ""


def get_project_document_paths(project_id: str) -> List[str]:
    project_folder = os.path.join(PROJECTS_DIR, project_id)
    if not os.path.exists(project_folder):
        return []

    paths: List[str] = []
    for root, _, files in os.walk(project_folder):
        for filename in files:
            if os.path.splitext(filename.lower())[1] in SUPPORTED_EXTENSIONS:
                paths.append(os.path.join(root, filename))
    return paths


def get_project_context(project_id: str) -> str:
    paths = get_project_document_paths(project_id)
    if not paths:
        return "No project document text is available for this project."

    chunks: List[str] = []
    for path in paths:
        text = _extract_text(path)
        if not text:
            continue
        filename = os.path.basename(path)
        chunks.append(f"File: {filename}\n{text.strip()}")

    if not chunks:
        return "No readable PDF or DOCX content was found for this project."

    joined = "\n\n".join(chunks)
    return joined[:15000]
