import os
import sqlite3

DATA_DIR = os.path.join("data")
DB_PATH = os.path.join(DATA_DIR, "app.db")


def get_connection() -> sqlite3.Connection:
    """Return a sqlite3 connection for the local database."""
    connection = sqlite3.connect(DB_PATH, check_same_thread=False)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    """Ensure the data folders exist and create database tables if needed."""
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(os.path.join(DATA_DIR, "projects"), exist_ok=True)
    os.makedirs(os.path.join(DATA_DIR, "uploads"), exist_ok=True)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY,
            project_id TEXT UNIQUE,
            project_name TEXT,
            created_at TEXT,
            metadata_path TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS uploaded_documents (
            id INTEGER PRIMARY KEY,
            project_id TEXT,
            category TEXT,
            filename TEXT,
            file_path TEXT,
            document_type TEXT,
            uploaded_at TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS extracted_sections (
            id INTEGER PRIMARY KEY,
            document_id INTEGER,
            section_title TEXT,
            section_text TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS rfe_requests (
            id INTEGER PRIMARY KEY,
            rfe_id TEXT UNIQUE,
            client_name TEXT,
            rfe_name TEXT,
            rfe_date TEXT,
            created_at TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS rfe_documents (
            id INTEGER PRIMARY KEY,
            rfe_id TEXT,
            filename TEXT,
            s3_address TEXT,
            file_path TEXT,
            uploaded_at TEXT
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS communication_history (
            id INTEGER PRIMARY KEY,
            rfe_id TEXT,
            project_id TEXT,
            question TEXT,
            answer TEXT,
            created_at TEXT
        )
        """
    )

    cursor.execute("PRAGMA table_info(communication_history)")
    existing_columns = [row[1] for row in cursor.fetchall()]
    if "project_id" not in existing_columns:
        cursor.execute("ALTER TABLE communication_history ADD COLUMN project_id TEXT")

    conn.commit()
    conn.close()


# Initialize the database immediately when the module is imported.
init_db()
