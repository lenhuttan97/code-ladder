"""A tiny ORM: reading customer.orders runs a query, but the code does not show it."""
from shop_db import open_db, record_queries


class Customer:
    def __init__(self, conn, customer_id, name):
        self._conn = conn
        self.id = customer_id
        self.name = name

    @property
    def orders(self):
        rows = self._conn.execute("SELECT total FROM orders WHERE customer_id = ? ORDER BY id", (self.id,))
        return [total for (total,) in rows]


def all_customers(conn):
    rows = conn.execute("SELECT id, name FROM customers ORDER BY id").fetchall()
    return [Customer(conn, *row) for row in rows]


if __name__ == "__main__":
    for size in (5, 50, 500):
        conn = open_db(size)
        log = record_queries(conn)
        report = {customer.name: sum(customer.orders) for customer in all_customers(conn)}
        print(f"{size} customers: {len(log)} queries")
