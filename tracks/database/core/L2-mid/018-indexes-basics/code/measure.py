"""Measure what indexes give to reads and what they cost on writes."""
import os
import sqlite3
import tempfile
import time

ROWS = [(n, n % 5000 + 1, "done", f"2026-01-{n % 28 + 1:02d}") for n in range(1, 100_001)]
INDEXES = [
    "CREATE INDEX idx_customer ON orders (customer_id)",
    "CREATE INDEX idx_status ON orders (status)",
    "CREATE INDEX idx_date ON orders (created_on)",
]


def build(path, indexes):
    """Insert all rows with the given indexes in place; return seconds spent."""
    conn = sqlite3.connect(path)
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, created_on TEXT)"
    )
    for sql in indexes:
        conn.execute(sql)
    start = time.perf_counter()
    with conn:
        conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", ROWS)
    elapsed = time.perf_counter() - start
    conn.close()
    return elapsed


def read_time(path):
    conn = sqlite3.connect(path)
    start = time.perf_counter()
    for customer_id in range(1, 101):
        conn.execute("SELECT * FROM orders WHERE customer_id = ?", (customer_id,)).fetchall()
    elapsed = time.perf_counter() - start
    conn.close()
    return elapsed


with tempfile.TemporaryDirectory() as folder:
    plain, indexed = os.path.join(folder, "plain.db"), os.path.join(folder, "indexed.db")
    write_plain, write_indexed = build(plain, []), build(indexed, INDEXES)
    read_plain, read_indexed = read_time(plain), read_time(indexed)
    size_plain, size_indexed = os.path.getsize(plain), os.path.getsize(indexed)

print(f"insert 100000 rows: no index {write_plain:.3f}s, 3 indexes {write_indexed:.3f}s")
print(f"100 lookups:        no index {read_plain:.3f}s, 3 indexes {read_indexed:.4f}s")
print(f"file size:          no index {size_plain // 1024} KB, 3 indexes {size_indexed // 1024} KB")

assert size_indexed > size_plain
assert read_indexed < read_plain
