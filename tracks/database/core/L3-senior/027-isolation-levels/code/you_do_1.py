"""One UPDATE that reads and writes the current value cannot lose an update."""
import tempfile

from shop_db import connect, create, stock


def buy_atomic(conn, product_id, quantity):
    cursor = conn.execute(
        "UPDATE products SET stock = stock - ? WHERE id = ? AND stock >= ?",
        (quantity, product_id, quantity),
    )
    return cursor.rowcount == 1


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = create(folder)
        a, b = connect(path), connect(path)
        print(buy_atomic(a, 1, 3), buy_atomic(b, 1, 4), buy_atomic(a, 1, 4))
        print("stock left:", stock(a, 1))
        a.close()
        b.close()
