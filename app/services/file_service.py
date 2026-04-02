import os
import shutil
from datetime import datetime
from typing import Optional
from fastapi import UploadFile
from app.database import get_connection
from app.services.project_service import PROJECTS_DIR
from app.services.parser_service import parse_rfp_file

UPLOADS_DIR = os.path.join("data", "uploads")


def save_file_bytes(upload_file: UploadFile, destination_path: str) -> None:
    """Save uploaded file bytes to disk."""
    with open(destination_path, "wb") as output_file:
        shutil.copyfileobj(upload_file.file, output_file)
    upload_file.file.close()


def save_project_document(project_id: str, category: str, upload_file: UploadFile) -> int:
    """Save a project document into the chosen project category."""
    if category not in ["docs", "compliance", "certifications", "glossary"]:
        raise ValueError("Unknown document category")

    project_folder = os.path.join(PROJECTS_DIR, project_id)
    if not os.path.exists(project_folder):
        raise FileNotFoundError("Project not found")

    target_folder = os.path.join(project_folder, category)
    os.makedirs(target_folder, exist_ok=True)

    filename = upload_file.filename or "uploaded_file"
    destination_path = os.path.join(target_folder, filename)
    save_file_bytes(upload_file, destination_path)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO uploaded_documents (project_id, category, filename, file_path, document_type, uploaded_at) VALUES (?, ?, ?, ?, ?, ?)",
        (project_id, category, filename, destination_path, "project_doc", datetime.utcnow().isoformat() + "Z"),
    )
    conn.commit()
    document_id = cursor.lastrowid
    conn.close()
    return document_id


def save_upload_rfp(upload_file: UploadFile) -> int:
    """Save an RFP/RFE upload and return the new document ID."""
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    filename = upload_file.filename or "rfp_upload"
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{timestamp}_{filename}"
    destination_path = os.path.join(UPLOADS_DIR, safe_filename)
    save_file_bytes(upload_file, destination_path)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO uploaded_documents (project_id, category, filename, file_path, document_type, uploaded_at) VALUES (?, ?, ?, ?, ?, ?)",
        (None, None, filename, destination_path, "rfp", datetime.utcnow().isoformat() + "Z"),
    )
    conn.commit()
    document_id = cursor.lastrowid
    conn.close()
    return document_id


def store_extracted_sections(document_id: int, sections: list[dict]) -> None:
    """Store parsed RFP sections into SQLite."""
    conn = get_connection()
    cursor = conn.cursor()
    for section in sections:
        cursor.execute(
            "INSERT INTO extracted_sections (document_id, section_title, section_text) VALUES (?, ?, ?)",
            (document_id, section["section_title"], section["section_text"]),
        )
    conn.commit()
    conn.close()


def get_sections_by_document_id(document_id: int) -> list[dict]:
    """Return stored document sections for a given document ID."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT section_title, section_text FROM extracted_sections WHERE document_id = ? ORDER BY id",
        (document_id,),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_project_documents(project_id: str) -> list[dict]:
    """Return uploaded documents for a selected project."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, filename, category, file_path, uploaded_at FROM uploaded_documents WHERE project_id = ? ORDER BY id",
        (project_id,),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_project_document(document_id: int) -> bool:
    """Remove a specific project document from storage and the database."""
    conn = get_connection()
    row = conn.execute(
        "SELECT file_path FROM uploaded_documents WHERE id = ?",
        (document_id,),
    ).fetchone()
    if not row:
        conn.close()
        return False

    file_path = row["file_path"]
    conn.execute("DELETE FROM uploaded_documents WHERE id = ?", (document_id,))
    conn.commit()
    conn.close()

    if file_path and os.path.exists(file_path):
        try:
            os.remove(file_path)
        except OSError:
            pass
    return True


def parse_and_store_rfp(upload_file: UploadFile) -> tuple[int, str, list[dict]]:
    """Save the RFP file, parse it, store sections, and return the document record."""
    document_id = save_upload_rfp(upload_file)

    conn = get_connection()
    row = conn.execute("SELECT file_path FROM uploaded_documents WHERE id = ?", (document_id,)).fetchone()
    conn.close()
    if not row:
        raise FileNotFoundError("Uploaded RFP record not found")

    file_path = row["file_path"]
    sections = parse_rfp_file(file_path)
    store_extracted_sections(document_id, sections)
    return document_id, os.path.basename(file_path), sections
