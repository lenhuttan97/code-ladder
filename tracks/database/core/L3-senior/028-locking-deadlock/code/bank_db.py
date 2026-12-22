"""Two account files. SQLite locks a whole file, so each file plays the role of one row."""
import os
import sqlite3


def create(folder):
    for name in ("lan", "minh"):
        conn = sqlite3.connect(os.path.join(folder, f"{name}.db"))
        conn.executescript("""
            PRAGMA journal_mode = WAL;
            CREATE TABLE account (balance INTEGER NOT NULL CHECK (balance >= 0));
            INSERT INTO account VALUES (500);
        """)
        conn.close()


def connect(folder, timeout):
    """timeout: how many seconds a statement waits for a lock before it fails."""
    conn = sqlite3.connect(":memory:", isolation_level=None, timeout=timeout)
    for name in ("lan", "minh"):
        conn.execute(f"ATTACH ? AS {name}", (os.path.join(folder, f"{name}.db"),))
    return conn


def add(conn, name, amount):
    conn.execute(f"UPDATE {name}.account SET balance = balance + ?", (amount,))


def balances(folder):
    conn = connect(folder, timeout=1)
    result = {n: conn.execute(f"SELECT balance FROM {n}.account").fetchone()[0] for n in ("lan", "minh")}
    conn.close()
    return result
