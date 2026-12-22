import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "shop.db"
    first = sqlite3.connect(path, isolation_level=None, timeout=0)
    first.execute("PRAGMA journal_mode = WAL")
    first.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY)")
    second = sqlite3.connect(path, isolation_level=None, timeout=0)

    first.execute("BEGIN IMMEDIATE")
    first.execute("INSERT INTO orders DEFAULT VALUES")
    print("second reads:", second.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
    try:
        second.execute("INSERT INTO orders DEFAULT VALUES")
    except sqlite3.OperationalError as error:
        print("second writes:", error)

    first.execute("COMMIT")
    second.execute("INSERT INTO orders DEFAULT VALUES")
    print("after the first commits:", second.execute("SELECT COUNT(*) FROM orders").fetchone()[0])
    first.close()
    second.close()
