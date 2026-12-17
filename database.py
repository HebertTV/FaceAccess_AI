import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "faceaccess.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def initialize_database():

    conn = get_connection()

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            reference_image TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS access_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT NOT NULL,
            access_granted INTEGER NOT NULL
                CHECK (access_granted IN (0, 1)),
            distance REAL,
            threshold REAL,
            attempted_at TEXT DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (user_id) REFERENCES users(id)
        );
    """)

    conn.commit()
    conn.close()


def create_user(username, reference_image):

    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO users (username, reference_image)
            VALUES (?, ?)
        """, (username.strip(), reference_image))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


def get_user(username):

    conn = get_connection()

    try:
        user = conn.execute("""
            SELECT *
            FROM users
            WHERE username = ?
        """, (username.strip(),)).fetchone()

        return dict(user) if user else None

    finally:
        conn.close()



def record_access(username, granted,
                  distance=None, threshold=None):

    user = get_user(username)
    user_id = user["id"] if user else None

    conn = get_connection()

    try:
        conn.execute("""
            INSERT INTO access_logs (
                user_id,
                username,
                access_granted,
                distance,
                threshold
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            user_id,
            username,
            int(granted),
            distance,
            threshold
        ))

        conn.commit()

    finally:
        conn.close()


def get_access_logs():

    conn = get_connection()

    try:
        rows = conn.execute("""
            SELECT *
            FROM access_logs
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]

    finally:
        conn.close()