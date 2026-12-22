"""A second writer waits for the lock; a reader does not."""
import sqlite3
import tempfile

from bank_db import add, connect, create

with tempfile.TemporaryDirectory() as folder:
    create(folder)
    a, b = connect(folder, timeout=0.1), connect(folder, timeout=0.1)
    a.execute("BEGIN")
    add(a, "lan", -100)
    print("B reads lan:", b.execute("SELECT balance FROM lan.account").fetchone()[0])
    add(b, "minh", 1)
    print("B writes minh: ok")
    try:
        add(b, "lan", 1)
    except sqlite3.OperationalError as error:
        print("B writes lan:", error)
    a.execute("COMMIT")
    add(b, "lan", 1)
    print("after A commits, B writes lan: ok")
    a.close()
    b.close()
