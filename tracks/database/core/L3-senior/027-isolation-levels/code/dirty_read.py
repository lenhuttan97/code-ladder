"""Dirty read: B sees a change that A later rolls back."""
import sqlite3

URI = "file:shop?mode=memory&cache=shared"
a = sqlite3.connect(URI, uri=True, isolation_level=None)
b = sqlite3.connect(URI, uri=True, isolation_level=None)
a.executescript("CREATE TABLE products (id INTEGER PRIMARY KEY, stock INTEGER); INSERT INTO products VALUES (1, 10);")
b.execute("PRAGMA read_uncommitted = ON")

a.execute("BEGIN")
a.execute("UPDATE products SET stock = 0 WHERE id = 1")
print("B reads:", b.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0])
a.execute("ROLLBACK")
print("B reads:", b.execute("SELECT stock FROM products WHERE id = 1").fetchone()[0])
