import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "shop.db"
    writer = sqlite3.connect(path, isolation_level=None)
    print("journal mode:", writer.execute("PRAGMA journal_mode = WAL").fetchone()[0])
    writer.execute("CREATE TABLE stock (amount INTEGER NOT NULL)")
    writer.execute("INSERT INTO stock VALUES (10)")

    reader = sqlite3.connect(path, isolation_level=None)
    reader.execute("BEGIN")
    print("reader:", reader.execute("SELECT amount FROM stock").fetchone()[0])

    writer.execute("UPDATE stock SET amount = 9")
    print("writer committed 9")
    print("reader, same transaction:", reader.execute("SELECT amount FROM stock").fetchone()[0])
    reader.execute("COMMIT")
    print("reader, new transaction:", reader.execute("SELECT amount FROM stock").fetchone()[0])
    print("files:", sorted(p.name for p in Path(folder).iterdir()))
    reader.close()
    writer.close()
