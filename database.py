import sqlite3
from contextlib import closing
from pathlib import Path
from datetime import datetime

DB_PATH = Path("data/attendance.db")


def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def init_db():
    with closing(get_conn()) as conn, conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_code TEXT NOT NULL,
                name TEXT NOT NULL,
                ts TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_code TEXT,
                note TEXT NOT NULL,
                ts TEXT NOT NULL,
                image_path TEXT
            )
            """
        )


def add_user(user_code: str, name: str):
    with closing(get_conn()) as conn, conn:
        conn.execute(
            "INSERT INTO users(user_code, name, created_at) VALUES (?, ?, ?)",
            (user_code, name, datetime.now().isoformat(timespec="seconds")),
        )


def get_users():
    with closing(get_conn()) as conn:
        return conn.execute("SELECT user_code, name FROM users ORDER BY name").fetchall()


def mark_attendance(user_code: str, name: str):
    ts = datetime.now().isoformat(timespec="seconds")
    with closing(get_conn()) as conn, conn:
        conn.execute(
            "INSERT INTO attendance(user_code, name, ts) VALUES (?, ?, ?)",
            (user_code, name, ts),
        )


def get_today_attendance():
    today = datetime.now().date().isoformat()
    with closing(get_conn()) as conn:
        return conn.execute(
            "SELECT user_code, name, ts FROM attendance WHERE date(ts)=? ORDER BY ts DESC", (today,)
        ).fetchall()


def add_alert(user_code: str | None, note: str, image_path: str | None = None):
    with closing(get_conn()) as conn, conn:
        conn.execute(
            "INSERT INTO alerts(user_code, note, ts, image_path) VALUES (?, ?, ?, ?)",
            (user_code, note, datetime.now().isoformat(timespec="seconds"), image_path),
        )


def get_alerts(limit: int = 50):
    with closing(get_conn()) as conn:
        return conn.execute(
            "SELECT user_code, note, ts, image_path FROM alerts ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
