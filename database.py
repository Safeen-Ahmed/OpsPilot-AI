
import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).parent / "opspilot.db"


def initialize_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                incident_title TEXT NOT NULL,
                affected_service TEXT,
                severity TEXT,
                summary TEXT,
                probable_root_cause TEXT,
                confidence_score INTEGER,
                report_json TEXT,
                created_at TEXT
            )
        """)


def save_incident(report):

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        cursor = conn.execute("""
            INSERT INTO incidents (
                incident_title,
                affected_service,
                severity,
                summary,
                probable_root_cause,
                confidence_score,
                report_json,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            report.incident_title,
            report.affected_service,
            report.severity,
            report.summary,
            report.probable_root_cause,
            report.confidence_score,
            report.model_dump_json(),
            datetime.now(timezone.utc).isoformat()
        ))

        return cursor.lastrowid


def get_incidents():

    initialize_database()

    with sqlite3.connect(DB_PATH) as conn:

        conn.row_factory = sqlite3.Row

        rows = conn.execute("""
            SELECT * FROM incidents
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]
