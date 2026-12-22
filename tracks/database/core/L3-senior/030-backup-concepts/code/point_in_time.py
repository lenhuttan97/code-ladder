"""Point-in-time recovery: full backup + change log, replayed up to a chosen moment."""
import sqlite3

from shop_db import summary

FULL_BACKUP_AT = "00:00"
CHANGE_LOG = [
    ("09:10", "INSERT INTO orders (total) VALUES (200)"),
    ("09:40", "INSERT INTO orders (total) VALUES (300)"),
    ("10:05", "DELETE FROM orders"),
    ("10:20", "INSERT INTO orders (total) VALUES (50)"),
]


def full_backup():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, total INTEGER NOT NULL)")
    conn.execute("INSERT INTO orders (total) VALUES (100)")
    conn.commit()
    return conn


def recover(until):
    """Replay every logged change made at or before `until`."""
    conn = full_backup()
    with conn:
        for time, statement in CHANGE_LOG:
            if time <= until:
                conn.execute(statement)
    return conn


if __name__ == "__main__":
    for until in (FULL_BACKUP_AT, "10:04", "23:59"):
        print(until, summary(recover(until)))
