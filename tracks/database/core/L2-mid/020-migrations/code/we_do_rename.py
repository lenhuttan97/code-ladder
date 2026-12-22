"""Rename full_name to name without breaking code that still uses the old column."""
import sqlite3

EXPAND = """
ALTER TABLE customers ADD COLUMN name TEXT;
UPDATE customers SET name = full_name;
"""
CONTRACT = "ALTER TABLE customers DROP COLUMN full_name;"

conn = sqlite3.connect(":memory:", isolation_level=None)
conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, full_name TEXT)")
conn.execute("INSERT INTO customers VALUES (1, 'Lan')")

conn.executescript(EXPAND)
print("old code:", conn.execute("SELECT full_name FROM customers").fetchall())
print("new code:", conn.execute("SELECT name FROM customers").fetchall())

conn.executescript(CONTRACT)
print("after contract:", conn.execute("SELECT * FROM customers").fetchall())
conn.close()
