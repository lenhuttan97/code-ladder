import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conn:
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL, price INTEGER NOT NULL)")

    with conn:
        conn.executemany(
            "INSERT INTO books (title, price) VALUES (?, ?)",
            [("Học SQL", 90_000), ("Học Git", 60_000), ("Học Python", 120_000)],
        )

    for row in conn.execute("SELECT id, title, price FROM books WHERE price < ? ORDER BY price", (100_000,)):
        print(row["id"], row["title"], row["price"])

    one = conn.execute("SELECT title FROM books WHERE id = ?", (99,)).fetchone()
    print("missing row:", one)
