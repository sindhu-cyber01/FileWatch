
import sqlite3
from datetime import datetime

DATABASE_FILE = "filewatch.db"


def initialize_database():
    """Create the events table if it does not already exist."""
    try:
        with sqlite3.connect(DATABASE_FILE) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    event_type TEXT NOT NULL,
                    filename TEXT NOT NULL
                )
            """)
    except sqlite3.Error as error:
        print(f"Database initialization error: {error}")


def record_event(event_type, filename):
    """Store a file-change event in the SQLite database."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with sqlite3.connect(DATABASE_FILE) as connection:
            connection.execute(
                """
                INSERT INTO events (timestamp, event_type, filename)
                VALUES (?, ?, ?)
                """,
                (timestamp, event_type, filename)
            )
    except sqlite3.Error as error:
        print(f"Database recording error: {error}")


def get_events():
    """Return all stored events, newest first."""
    try:
        with sqlite3.connect(DATABASE_FILE) as connection:
            cursor = connection.execute(
                """
                SELECT timestamp, event_type, filename
                FROM events
                ORDER BY timestamp DESC, id DESC
                """
            )
            return cursor.fetchall()
    except sqlite3.Error as error:
        print(f"Database reading error: {error}")
        return []
