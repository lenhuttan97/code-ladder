"""A two-query report whose numbers must agree."""
import tempfile

from shop_db import connect, create


def stock_report(conn, between=lambda: None):
    conn.execute("BEGIN")
    total = conn.execute("SELECT SUM(stock) FROM products").fetchone()[0]
    between()
    rows = conn.execute("SELECT name, stock FROM products ORDER BY id").fetchall()
    conn.execute("COMMIT")
    return total, rows


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = create(folder)
        a, b = connect(path), connect(path)
        total, rows = stock_report(b, lambda: a.execute("UPDATE products SET stock = 0 WHERE id = 2"))
        print("total:", total, "| sum of rows:", sum(stock for _, stock in rows))
        a.close()
        b.close()
