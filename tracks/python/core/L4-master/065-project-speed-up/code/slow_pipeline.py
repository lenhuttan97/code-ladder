# module: version 0, correct and slow.
import csv
import sqlite3
from datetime import datetime

SCHEMA = """
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE sales (month TEXT NOT NULL, shop TEXT NOT NULL, product_id INTEGER NOT NULL, amount INTEGER NOT NULL);
"""


def product_id(conn, name):
    row = conn.execute("SELECT id FROM products WHERE name = ?", (name,)).fetchone()
    if row:
        return row[0]
    return conn.execute("INSERT INTO products (name) VALUES (?)", (name,)).lastrowid


def load(csv_path, db_path):
    """Return (rows loaded, rows rejected)."""
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    loaded = rejected = 0
    with open(csv_path, encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                amount = int(row["amount"])
            except ValueError:
                rejected += 1
                continue
            month = datetime.strptime(row["sold_at"], "%Y-%m-%d %H:%M:%S").strftime("%Y-%m")
            conn.execute("INSERT INTO sales VALUES (?, ?, ?, ?)",
                         (month, row["shop"], product_id(conn, row["product"]), amount))
            conn.commit()
            loaded += 1
    conn.close()
    return loaded, rejected
