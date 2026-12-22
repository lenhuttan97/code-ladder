"""Retry the whole transaction when its snapshot is too old."""
import sqlite3
import tempfile

from shop_db import connect, create, stock


def buy(conn, product_id, quantity, attempts=3, after_read=lambda: None):
    """Return True when sold, False when there is not enough stock."""
    for attempt in range(1, attempts + 1):
        conn.execute("BEGIN")
        try:
            left = stock(conn, product_id)
            after_read()
            if left < quantity:
                conn.execute("ROLLBACK")
                return False
            conn.execute("UPDATE products SET stock = ? WHERE id = ?", (left - quantity, product_id))
            conn.execute("COMMIT")
            return True
        except sqlite3.OperationalError as error:
            conn.execute("ROLLBACK")
            if error.sqlite_errorname != "SQLITE_BUSY_SNAPSHOT" or attempt == attempts:
                raise
            print(f"attempt {attempt}: stale snapshot, read again")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = create(folder)
        a, b = connect(path), connect(path)
        rival = iter([lambda: a.execute("UPDATE products SET stock = stock - 3 WHERE id = 1")])
        sold = buy(b, 1, 4, after_read=lambda: next(rival, lambda: None)())
        print("sold:", sold, "| stock left:", stock(b, 1))
        a.close()
        b.close()
