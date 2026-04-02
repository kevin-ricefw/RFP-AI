import os
import re
from datetime import datetime
from typing import List, Optional
from fastapi import UploadFile
from app.database import get_connection

DATA_DIR = os.path.join("data")
UPLOADS_DIR = os.path.join(DATA_DIR, "uploads")


def normalize_rfe_id(name: str) -> str:
    """Convert an RFE name into a normalized identifier."""
    cleaned = re.sub(r"[^a-zA-Z0-9\s_-]", "", name).strip().lower()
    normalized = re.sub(r"\s+", "_", cleaned)
    return normalized or "rfe"


def _ensure_unique_rfe_id(base_rfe_id: str) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    rfe_id = base_rfe_id
    index = 1
    while True:
        cursor.execute("SELECT 1 FROM rfe_requests WHERE rfe_id = ?", (rfe_id,))
        if not cursor.fetchone():
            break
        rfe_id = f"{base_rfe_id}_{index}"
        index += 1
    conn.close()
    return rfe_id


def get_all_rfes() -> List[dict]:
    conn = get_connection()
    rows = conn.execute("SELECT * FROM rfe_requests ORDER BY id").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_rfe_by_id(rfe_id: str) -> Optional[dict]:
    conn = get_connection()
    row = conn.execute("SELECT * FROM rfe_requests WHERE rfe_id = ?", (rfe_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def create_rfe(client_name: str, rfe_name: str, rfe_date: str) -> dict:
    if not client_name.strip() or not rfe_name.strip() or not rfe_date.strip():
        raise ValueError("Client name, RFE name, and date are all required.")

    base_rfe_id = normalize_rfe_id(rfe_name)
    rfe_id = _ensure_unique_rfe_id(base_rfe_id)
    created_at = datetime.utcnow().isoformat() + "Z"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO rfe_requests (rfe_id, client_name, rfe_name, rfe_date, created_at) VALUES (?, ?, ?, ?, ?)",
        (rfe_id, client_name.strip(), rfe_name.strip(), rfe_date.strip(), created_at),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {
        "id": new_id,
        "rfe_id": rfe_id,
        "client_name": client_name.strip(),
        "rfe_name": rfe_name.strip(),
        "rfe_date": rfe_date.strip(),
        "created_at": created_at,
    }


def delete_rfe(rfe_id: str) -> bool:
    existing = get_rfe_by_id(rfe_id)
    if not existing:
        return False

    conn = get_connection()
    cursor = conn.cursor()

    docs = cursor.execute("SELECT file_path FROM rfe_documents WHERE rfe_id = ?", (rfe_id,)).fetchall()
    cursor.execute("DELETE FROM communication_history WHERE rfe_id = ?", (rfe_id,))
    cursor.execute("DELETE FROM rfe_documents WHERE rfe_id = ?", (rfe_id,))
    cursor.execute("DELETE FROM rfe_requests WHERE rfe_id = ?", (rfe_id,))
    conn.commit()
    conn.close()

    for row in docs:
        file_path = row[0]
        if file_path and os.path.exists(file_path):
            try:
                os.remove(file_path)
            except OSError:
                pass
    return True


def add_rfe_document(rfe_id: str, upload_file: UploadFile) -> dict:
    selected = get_rfe_by_id(rfe_id)
    if not selected:
        raise ValueError("RFE not found.")
    if not upload_file.filename:
        raise ValueError("Choose a file to upload.")

    os.makedirs(UPLOADS_DIR, exist_ok=True)
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    safe_filename = f"{rfe_id}_{timestamp}_{upload_file.filename}"
    destination_path = os.path.join(UPLOADS_DIR, safe_filename)

    with open(destination_path, "wb") as output_file:
        upload_file.file.seek(0)
        output_file.write(upload_file.file.read())
    upload_file.file.close()

    s3_address = f"/files/uploads/{safe_filename}"
    uploaded_at = datetime.utcnow().isoformat() + "Z"

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO rfe_documents (rfe_id, filename, s3_address, file_path, uploaded_at) VALUES (?, ?, ?, ?, ?)",
        (rfe_id, upload_file.filename, s3_address, destination_path, uploaded_at),
    )
    conn.commit()
    document_id = cursor.lastrowid
    conn.close()
    return {
        "id": document_id,
        "rfe_id": rfe_id,
        "filename": upload_file.filename,
        "s3_address": s3_address,
        "file_path": destination_path,
        "uploaded_at": uploaded_at,
    }


def get_rfe_documents(rfe_id: str) -> List[dict]:
    conn = get_connection()
    rows = conn.execute(
        "SELECT id, rfe_id, filename, s3_address, uploaded_at FROM rfe_documents WHERE rfe_id = ? ORDER BY id",
        (rfe_id,),
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_rfe_document(document_id: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    row = cursor.execute(
        "SELECT file_path FROM rfe_documents WHERE id = ?",
        (document_id,),
    ).fetchone()
    if not row:
        conn.close()
        return False

    file_path = row[0]
    cursor.execute("DELETE FROM rfe_documents WHERE id = ?", (document_id,))
    conn.commit()
    conn.close()

    if file_path and os.path.exists(file_path):
        try:
            os.remove(file_path)
        except OSError:
            pass

    return True


def add_communication(rfe_id: Optional[str], question: str, answer: str, project_id: Optional[str] = None) -> dict:
    if rfe_id:
        selected = get_rfe_by_id(rfe_id)
        if not selected:
            raise ValueError("RFE not found.")
    if not question.strip() or not answer.strip():
        raise ValueError("Question and answer are required.")

    created_at = datetime.utcnow().isoformat() + "Z"
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO communication_history (rfe_id, project_id, question, answer, created_at) VALUES (?, ?, ?, ?, ?)",
        (rfe_id, project_id, question.strip(), answer.strip(), created_at),
    )
    conn.commit()
    history_id = cursor.lastrowid
    conn.close()
    return {
        "id": history_id,
        "rfe_id": rfe_id,
        "project_id": project_id,
        "question": question.strip(),
        "answer": answer.strip(),
        "created_at": created_at,
    }


def get_communication_history(rfe_id: Optional[str] = None, project_id: Optional[str] = None) -> List[dict]:
    conn = get_connection()
    if rfe_id:
        rows = conn.execute(
            "SELECT id, rfe_id, project_id, question, answer, created_at FROM communication_history WHERE rfe_id = ? ORDER BY id",
            (rfe_id,),
        ).fetchall()
    elif project_id:
        rows = conn.execute(
            "SELECT id, rfe_id, project_id, question, answer, created_at FROM communication_history WHERE project_id = ? ORDER BY id",
            (project_id,),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT id, rfe_id, project_id, question, answer, created_at FROM communication_history ORDER BY id"
        ).fetchall()
    conn.close()
    return [dict(row) for row in rows]
