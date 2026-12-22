"""Sample database shared by every example in this lesson."""
import sqlite3


def open_db():
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            is_admin INTEGER NOT NULL DEFAULT 0
        );
        INSERT INTO users (name, email, is_admin) VALUES
            ('Lan', 'lan@example.com', 0),
            ('Minh', 'minh@example.com', 0),
            ('Quản trị', 'admin@example.com', 1);
    """)
    return conn
