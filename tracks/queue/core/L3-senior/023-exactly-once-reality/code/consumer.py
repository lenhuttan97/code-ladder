"""Effectively once: the result and the message id are saved in one transaction."""
import sqlite3


def open_db():
    conn = sqlite3.connect(":memory:", isolation_level=None)
    conn.executescript("""
        CREATE TABLE accounts (id INTEGER PRIMARY KEY, balance INTEGER NOT NULL);
        CREATE TABLE processed_messages (id TEXT PRIMARY KEY);
        INSERT INTO accounts VALUES (1, 0);
    """)
    return conn


def handle(conn, message, crash=False):
    """Return True when the message changed something, False when it was a duplicate."""
    conn.execute("BEGIN IMMEDIATE")
    try:
        seen = conn.execute("INSERT OR IGNORE INTO processed_messages VALUES (?)", (message["id"],))
        if seen.rowcount == 0:
            conn.execute("ROLLBACK")
            return False
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = 1", (message["amount"],))
        if crash:
            raise RuntimeError("power cut before COMMIT")
        conn.execute("COMMIT")
        return True
    except BaseException:
        if conn.in_transaction:
            conn.execute("ROLLBACK")
        raise


def balance(conn):
    return conn.execute("SELECT balance FROM accounts WHERE id = 1").fetchone()[0]


if __name__ == "__main__":
    conn = open_db()
    message = {"id": "m1", "amount": 40}
    try:
        handle(conn, message, crash=True)
    except RuntimeError as error:
        print(error, "| balance:", balance(conn))
    print("delivered again:", handle(conn, message), "| balance:", balance(conn))
    print("and again:", handle(conn, message), "| balance:", balance(conn))
