import unittest

import broken_n_plus_one
import we_do_batch
import with_join
from shop_db import open_db
from you_do import latest_order, max_queries, spending


class QueryCountTest(unittest.TestCase):
    def setUp(self):
        self.conn = open_db(20)
        self.addCleanup(self.conn.close)
        self.expected = broken_n_plus_one.customers_with_orders(self.conn)

    def test_join_uses_one_query(self):
        with max_queries(self.conn, 1):
            self.assertEqual(with_join.customers_with_orders(self.conn), self.expected)

    def test_batch_uses_two_queries(self):
        with max_queries(self.conn, 2):
            self.assertEqual(we_do_batch.customers_with_orders(self.conn), self.expected)

    def test_guard_catches_n_plus_one(self):
        with self.assertRaisesRegex(AssertionError, "21 queries"):
            with max_queries(self.conn, 2):
                broken_n_plus_one.customers_with_orders(self.conn)

    def test_no_customers(self):
        empty = open_db(0)
        self.addCleanup(empty.close)
        self.assertEqual(we_do_batch.customers_with_orders(empty), {})

    def test_exercises(self):
        self.assertEqual(spending(self.conn), {n: sum(t) for n, t in self.expected.items()})
        self.assertEqual(latest_order(self.conn, 2), [("C1", 2), ("C2", 4)])


if __name__ == "__main__":
    unittest.main()
