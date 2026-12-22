import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, full_name TEXT NOT NULL)")
conn.execute("INSERT INTO customers (full_name) VALUES ('Lan')")
try:
    conn.execute("ALTER TABLE customers ADD COLUMN city TEXT NOT NULL")
except sqlite3.OperationalError as error:
    print("ERROR:", error)
conn.execute("ALTER TABLE customers ADD COLUMN city TEXT NOT NULL DEFAULT 'unknown'")
print(conn.execute("SELECT full_name, city FROM customers").fetchall())
conn.close()
