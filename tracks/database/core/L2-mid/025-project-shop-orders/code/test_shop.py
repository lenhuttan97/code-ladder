import sqlite3
import unittest

from shop import (
    OrderError, best_customer_per_month, cancel_order, monthly_revenue, open_shop, place_order,
)
from you_do import best_sellers, recent_orders


class ShopTest(unittest.TestCase):
    def setUp(self):
        self.conn = open_shop()
        self.addCleanup(self.conn.close)
        self.conn.execute("INSERT INTO customers VALUES (1, 'Lan'), (2, 'Minh')")
        self.conn.execute("INSERT INTO products VALUES (1, 'Vở', 10000, 20), (2, 'Bút bi', 5000, 10)")

    def snapshot(self):
        return [
            self.conn.execute(f"SELECT * FROM {table}").fetchall()
            for table in ("products", "orders", "order_items")
        ]

    def test_order_takes_stock_and_keeps_price(self):
        order_id = place_order(self.conn, 1, "2026-01-10", {1: 5})
        self.conn.execute("UPDATE products SET price = 99000 WHERE id = 1")
        self.assertEqual(recent_orders(self.conn, 1), [(order_id, "2026-01-10", 50000)])
        self.assertEqual(self.conn.execute("SELECT stock FROM products WHERE id = 1").fetchone(), (15,))

    def test_rejected_order_changes_nothing(self):
        before = self.snapshot()
        for customer_id, items in ((1, {1: 1, 2: 99}), (1, {1: 1, 77: 1}), (9, {1: 1}), (1, {}), (1, {1: 0})):
            with self.subTest(items=items), self.assertRaises(OrderError):
                place_order(self.conn, customer_id, "2026-01-10", items)
            self.assertEqual(self.snapshot(), before)

    def test_cancel_returns_stock_once(self):
        order_id = place_order(self.conn, 1, "2026-01-10", {1: 5, 2: 2})
        cancel_order(self.conn, order_id)
        with self.assertRaises(OrderError):
            cancel_order(self.conn, order_id)
        self.assertEqual(self.conn.execute("SELECT stock FROM products").fetchall(), [(20,), (10,)])

    def test_reports_ignore_cancelled_orders(self):
        place_order(self.conn, 1, "2026-01-10", {1: 1})
        place_order(self.conn, 2, "2026-01-11", {1: 1})
        place_order(self.conn, 2, "2026-02-01", {2: 1})
        cancel_order(self.conn, place_order(self.conn, 1, "2026-02-02", {1: 9}))
        self.assertEqual(monthly_revenue(self.conn), [("2026-01", 20000, 20000), ("2026-02", 5000, 25000)])
        self.assertEqual(
            best_customer_per_month(self.conn),
            [("2026-01", "Lan", 10000), ("2026-01", "Minh", 10000), ("2026-02", "Minh", 5000)],
        )
        self.assertEqual(best_sellers(self.conn), [("Vở", 2), ("Bút bi", 1)])

    def test_customer_history_uses_the_index(self):
        plan = self.conn.execute(
            "EXPLAIN QUERY PLAN SELECT id FROM orders WHERE customer_id = 1 ORDER BY ordered_on DESC"
        ).fetchall()
        self.assertEqual(len(plan), 1)
        self.assertIn("idx_orders_customer_date", plan[0][3])

    def test_foreign_keys_are_enforced(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("INSERT INTO orders (customer_id, ordered_on) VALUES (99, '2026-01-01')")


if __name__ == "__main__":
    unittest.main()
