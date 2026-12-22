import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.execute("CREATE TABLE stock (name TEXT PRIMARY KEY, quantity INTEGER CHECK (quantity >= 0))")
    with conn:
        conn.execute("INSERT INTO stock VALUES ('tea', 5), ('cake', 1)")

    try:
        with conn:
            conn.execute("UPDATE stock SET quantity = quantity - 2 WHERE name = 'tea'")
            conn.execute("UPDATE stock SET quantity = quantity - 2 WHERE name = 'cake'")
    except sqlite3.IntegrityError as error:
        print("rolled back:", error)

    print(conn.execute("SELECT * FROM stock").fetchall())
    print("connection still open:", conn.execute("SELECT 1").fetchone())
