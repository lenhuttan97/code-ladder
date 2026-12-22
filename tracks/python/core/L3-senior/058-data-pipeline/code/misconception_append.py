import logging
import sqlite3

from pipeline import extract, transform

logging.disable()
conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE sales (order_id INTEGER, total INTEGER)")
for _ in range(2):
    with conn:
        conn.executemany("INSERT INTO sales VALUES (?, ?)",
                         [(s.order_id, s.quantity * s.price) for s in transform(extract("sales.csv"), [])])
print("total after two runs:", conn.execute("SELECT SUM(total) FROM sales").fetchone()[0])
conn.close()
