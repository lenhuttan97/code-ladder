# module: the same result with one transaction, a product cache and batched inserts.
import csv
import sqlite3
from datetime import datetime
from itertools import batched

from slow_pipeline import SCHEMA


class Loader:
    def __init__(self, conn):
        self._conn, self._products = conn, {}
        self.rejected = 0

    def product_id(self, name):
        if name not in self._products:
            cursor = self._conn.execute("INSERT INTO products (name) VALUES (?)", (name,))
            self._products[name] = cursor.lastrowid
        return self._products[name]

    def clean(self, rows):
        for sold_at, shop, product, amount in rows:
            try:
                amount = int(amount)
            except ValueError:
                self.rejected += 1
                continue
            month = f"{datetime.fromisoformat(sold_at):%Y-%m}"
            yield month, shop, self.product_id(product), amount


def load(csv_path, db_path, batch_size=5000):
    """Return (rows loaded, rows rejected). All rows are saved, or none."""
    conn = sqlite3.connect(db_path)
    conn.executescript(SCHEMA)
    loader, loaded = Loader(conn), 0
    try:
        with conn, open(csv_path, encoding="utf-8", newline="") as file:
            rows = csv.reader(file)
            next(rows)
            for batch in batched(loader.clean(rows), batch_size):
                conn.executemany("INSERT INTO sales VALUES (?, ?, ?, ?)", batch)
                loaded += len(batch)
    finally:
        conn.close()
    return loaded, loader.rejected
