import sqlite3
from datetime import datetime


def connect(db_path):
    """Open the SQLite database and create the table if it is not there yet."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # lets us read columns by name: row["job"]
    conn.execute("""
        CREATE TABLE IF NOT EXISTS failures (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            job          TEXT    NOT NULL,
            build_number INTEGER NOT NULL,
            build_url    TEXT,
            problems     TEXT,
            found_at     TEXT,
            UNIQUE (job, build_number)
        )
    """)
    conn.commit()
    return conn


def already_seen(conn, job, build_number):
    """True if we already handled this failed build."""
    row = conn.execute(
        "SELECT 1 FROM failures WHERE job = ? AND build_number = ?",
        (job, build_number),
    ).fetchone()
    return row is not None


def save_failure(conn, job, build_number, build_url, problems):
    """Save one failed build and the names of the problems found."""
    names = ", ".join(p["name"] for p in problems) or "Unknown"
    conn.execute(
        "INSERT INTO failures (job, build_number, build_url, problems, found_at) "
        "VALUES (?, ?, ?, ?, ?)",
        (job, build_number, build_url, names, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
    )
    conn.commit()


def recent_failures(conn, limit=20):
    """Newest failures first."""
    return conn.execute(
        "SELECT * FROM failures ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()


def total_failures(conn):
    return conn.execute("SELECT COUNT(*) FROM failures").fetchone()[0]