import os
import re
import json
import shutil
from datetime import datetime
from typing import List, Optional
from app.database import get_connection
from app.models import ProjectModel

PROJECTS_DIR = os.path.join("data", "projects")


def normalize_project_id(name: str) -> str:
    """Convert a project name into a normalized ID."""
    cleaned = re.sub(r"[^a-zA-Z0-9\s_-]", "", name).strip().lower()
    normalized = re.sub(r"\s+", "_", cleaned)
    return normalized or "project"


def get_all_projects() -> List[ProjectModel]:
    """Read projects from the SQLite database."""
    conn = get_connection()
    rows = conn.execute("SELECT * FROM projects ORDER BY id").fetchall()
    conn.close()
    return [ProjectModel(**dict(row)) for row in rows]


def get_project_by_id(project_id: str) -> Optional[ProjectModel]:
    """Look up a project by its normalized ID."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM projects WHERE project_id = ?", (project_id,)).fetchone()
    conn.close()
    return ProjectModel(**dict(row)) if row else None


def create_project(project_name: str) -> ProjectModel:
    """Create folders and metadata for a new project."""
    base_id = normalize_project_id(project_name)
    project_id = base_id
    index = 1

    # Ensure we do not overwrite an existing project folder or ID.
    while os.path.exists(os.path.join(PROJECTS_DIR, project_id)):
        project_id = f"{base_id}_{index}"
        index += 1

    project_path = os.path.join(PROJECTS_DIR, project_id)
    categories = ["docs", "compliance", "certifications", "glossary"]
    os.makedirs(project_path, exist_ok=True)

    for category in categories:
        os.makedirs(os.path.join(project_path, category), exist_ok=True)

    metadata = {
        "project_id": project_id,
        "project_name": project_name,
        "created_at": datetime.utcnow().isoformat() + "Z",
        "folders": categories,
    }
    metadata_path = os.path.join(project_path, "metadata.json")
    with open(metadata_path, "w", encoding="utf-8") as metadata_file:
        json.dump(metadata, metadata_file, indent=2)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO projects (project_id, project_name, created_at, metadata_path) VALUES (?, ?, ?, ?)",
        (project_id, project_name, metadata["created_at"], metadata_path),
    )
    conn.commit()
    project_id_row = cursor.lastrowid
    conn.close()

    return ProjectModel(
        id=project_id_row,
        project_id=project_id,
        project_name=project_name,
        created_at=metadata["created_at"],
        metadata_path=metadata_path,
    )


def delete_project(project_id: str) -> bool:
    """Delete a project from the database and remove its folder."""
    project = get_project_by_id(project_id)
    if not project:
        return False

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM uploaded_documents WHERE project_id = ?", (project_id,))
    cursor.execute("DELETE FROM projects WHERE project_id = ?", (project_id,))
    conn.commit()
    conn.close()

    project_folder = os.path.join(PROJECTS_DIR, project_id)
    if os.path.exists(project_folder):
        shutil.rmtree(project_folder)

    return True
