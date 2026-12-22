"""Create the live database used by every example."""
import os
import sqlite3


def create(folder, order_count=3):
    path = os.path.join(folder, "live.db")
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA journal_mode = WAL")
    with conn:
        conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
        conn.executemany("INSERT INTO orders (total) VALUES (?)", [(100,)] * order_count)
    return path, conn


def summary(conn):
    """Return (number of orders, sum of totals)."""
    return conn.execute("SELECT COUNT(*), COALESCE(SUM(total), 0) FROM orders").fetchone()
