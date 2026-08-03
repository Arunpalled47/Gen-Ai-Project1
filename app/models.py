import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "instance" / "portfolio.db"


def get_db_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def save_contact(name, email, subject, message):
    conn = get_db_connection()
    cursor = conn.execute(
        """
        INSERT INTO contacts (name, email, subject, message, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, email, subject, message, datetime.utcnow().isoformat()),
    )
    conn.commit()
    contact_id = cursor.lastrowid
    conn.close()
    return contact_id


def get_recent_contacts(limit=5):
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT * FROM contacts ORDER BY created_at DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return rows


def get_all_contacts():
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT * FROM contacts ORDER BY created_at DESC"
    ).fetchall()
    conn.close()
    return rows

