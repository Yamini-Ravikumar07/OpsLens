import sqlite3
from pathlib import Path
import uuid
from datetime import datetime
def get_connection():
    db_path = Path("database/opslens.db")
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            document_id TEXT PRIMARY KEY,
            filename TEXT NOT NULL,
            file_path TEXT NOT NULL,
            file_format TEXT NOT NULL,
            file_size INTEGER NOT NULL,
            version INTEGER NOT NULL,
            status TEXT NOT NULL,
            processing_status TEXT NOT NULL,
            uploaded_at TEXT NOT NULL
        )
    """)

def insert_document(filename, file_path, file_format, file_size):
    conn = get_connection()
    cursor = conn.cursor()
    document_id = str(uuid.uuid4())
    uploaded_at = datetime.now().isoformat()

    cursor.execute("""
        INSERT INTO documents (
            document_id, filename, file_path, file_format,
            file_size, version, status, processing_status, uploaded_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (document_id,filename,str(file_path),file_format,file_size,1,"active","completed",uploaded_at))

    conn.commit()
    conn.close()

    return document_id
