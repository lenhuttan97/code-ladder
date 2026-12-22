import os
import sqlite3
import tempfile
from contextlib import closing

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db")
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE t (n INTEGER)")
    conn.execute("INSERT INTO t VALUES (1)")
    conn.close()
    with closing(sqlite3.connect(path)) as conn:
        print("closed without commit:", conn.execute("SELECT COUNT(*) FROM t").fetchone()[0], "rows")

    with sqlite3.connect(path) as conn:
        pass
    print("with does not close:", conn.execute("SELECT 1").fetchone())
    conn.close()

with closing(sqlite3.connect(":memory:")) as conn:
    cursor = conn.execute("SELECT 1 UNION SELECT 2")
    print("first read:", cursor.fetchall(), "| second read:", cursor.fetchall())

first, second = sqlite3.connect(":memory:"), sqlite3.connect(":memory:")
first.execute("CREATE TABLE t (n INTEGER)")
try:
    second.execute("SELECT * FROM t")
except sqlite3.OperationalError as error:
    print("two :memory: databases:", error)
first.close()
second.close()
