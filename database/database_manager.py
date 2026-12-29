import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "phishing_scans.db"


def create_database():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS scans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_scan(url, score, risk_level):
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            INSERT INTO scans (url, score, risk_level)
            VALUES (?, ?, ?)
        """, (url, score, risk_level))


def get_scans():
    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.execute("""
            SELECT id, url, score, risk_level, timestamp
            FROM scans
            ORDER BY id DESC
        """)

        return cursor.fetchall()