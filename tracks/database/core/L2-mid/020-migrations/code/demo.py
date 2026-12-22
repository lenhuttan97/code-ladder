import sqlite3

from migrate import current_version, migrate


def columns(conn):
    return [row[1] for row in conn.execute("PRAGMA table_info(customers)")]


conn = sqlite3.connect(":memory:", isolation_level=None)
migrate(conn, 1)
conn.execute("INSERT INTO customers (full_name) VALUES ('Lan'), ('Minh')")
migrate(conn, 3)
print(columns(conn))
print(conn.execute("SELECT * FROM customers").fetchall())

migrate(conn, 3)
print("run again: still at version", current_version(conn))

migrate(conn, 1)
print(columns(conn))
print(conn.execute("SELECT * FROM customers").fetchall())
conn.close()
