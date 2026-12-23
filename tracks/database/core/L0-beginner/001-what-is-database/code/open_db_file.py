import os
import sqlite3
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "library.db")

    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE books (id INTEGER, title TEXT, price INTEGER)")
    conn.execute("INSERT INTO books VALUES (1, 'Lập trình Python', 120000)")
    conn.commit()
    conn.close()

    conn = sqlite3.connect(path)
    for row in conn.execute("SELECT * FROM books"):
        print(row)
    conn.close()
