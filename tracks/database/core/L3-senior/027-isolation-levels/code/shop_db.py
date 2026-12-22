"""Create a small WAL database file and open connections to it."""
import os
import sqlite3


def connect(path):
    # isolation_level=None: only our own BEGIN and COMMIT start and end transactions.
    return sqlite3.connect(path, isolation_level=None, timeout=0.2)


def create(folder):
    path = os.path.join(folder, "shop.db")
    conn = connect(path)
    conn.execute("PRAGMA journal_mode = WAL")
    conn.executescript("""
        CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, stock INTEGER NOT NULL);
        INSERT INTO products VALUES (1, 'Pen', 10), (2, 'Book', 5);
    """)
    conn.close()
    return path


def stock(conn, product_id):
    return conn.execute("SELECT stock FROM products WHERE id = ?", (product_id,)).fetchone()[0]


def count(conn):
    return conn.execute("SELECT COUNT(*) FROM products").fetchone()[0]
