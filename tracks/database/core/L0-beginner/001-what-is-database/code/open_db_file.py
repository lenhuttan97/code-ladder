import os
import sqlite3
import tempfile

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "thuvien.db")

    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE sach (id INTEGER, tieu_de TEXT, gia INTEGER)")
    conn.execute("INSERT INTO sach VALUES (1, 'Lập trình Python', 120000)")
    conn.commit()
    conn.close()

    conn = sqlite3.connect(path)
    for row in conn.execute("SELECT * FROM sach"):
        print(row)
    conn.close()
