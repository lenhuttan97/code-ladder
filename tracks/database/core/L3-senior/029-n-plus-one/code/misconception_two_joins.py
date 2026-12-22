"""Joining two child tables at once multiplies their rows."""
from shop_db import open_db

conn = open_db()
conn.executescript("""
    CREATE TABLE addresses (customer_id INTEGER NOT NULL, city TEXT NOT NULL);
    INSERT INTO addresses VALUES (1, 'Hue'), (1, 'Hanoi'), (1, 'Da Nang');
""")
rows = conn.execute("""
    SELECT o.id, o.total, a.city
    FROM customers AS c
    JOIN orders AS o ON o.customer_id = c.id
    JOIN addresses AS a ON a.customer_id = c.id
    WHERE c.id = 1
""").fetchall()
print("rows:", len(rows))
print("sum of totals:", sum(total for _, total, _ in rows))
print("real sum:", conn.execute("SELECT SUM(total) FROM orders WHERE customer_id = 1").fetchone()[0])
