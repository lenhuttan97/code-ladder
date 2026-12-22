"""A transaction that wants to write after its snapshot became old is refused."""
import sqlite3
import tempfile

from shop_db import connect, create, stock

with tempfile.TemporaryDirectory() as folder:
    path = create(folder)
    a, b = connect(path), connect(path)
    b.execute("BEGIN")
    seen = stock(b, 1)
    a.execute("UPDATE products SET stock = stock - 3 WHERE id = 1")
    try:
        b.execute("UPDATE products SET stock = ? WHERE id = 1", (seen - 4,))
    except sqlite3.OperationalError as error:
        print("ERROR:", error, "|", error.sqlite_errorname)
        b.execute("ROLLBACK")
    print("stock left:", stock(b, 1))
    a.close()
    b.close()
