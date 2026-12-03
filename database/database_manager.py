import sqlite3

DATABASE_NAME = "phishing_scans.db"


def create_database():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            url TEXT NOT NULL,

            score INTEGER NOT NULL,

            risk_level TEXT NOT NULL,

            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_scan(url, score, risk_level):

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO scans
        (url, score, risk_level)

        VALUES (?, ?, ?)
    """, (url, score, risk_level))

    conn.commit()
    conn.close()


def get_scans():

    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM scans
        ORDER BY timestamp DESC
    """)

    scans = cursor.fetchall()

    conn.close()

    return scans
