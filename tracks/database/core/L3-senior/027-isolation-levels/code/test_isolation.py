import tempfile
import unittest

from retry import buy
from shop_db import connect, create, stock
from we_do import stock_report
from you_do_1 import buy_atomic


class IsolationTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        path = create(folder.name)
        self.a, self.b = connect(path), connect(path)
        self.addCleanup(self.a.close)
        self.addCleanup(self.b.close)

    def sell_one(self):
        self.a.execute("UPDATE products SET stock = stock - 1 WHERE id = 1")

    def test_retry_keeps_both_sales(self):
        rival = iter([self.sell_one])
        self.assertTrue(buy(self.b, 1, 4, after_read=lambda: next(rival, lambda: None)()))
        self.assertEqual(stock(self.a, 1), 5)

    def test_retry_gives_up(self):
        with self.assertRaises(self.b.OperationalError):
            buy(self.b, 1, 4, attempts=2, after_read=self.sell_one)
        self.assertFalse(self.b.in_transaction)

    def test_not_enough_stock(self):
        self.assertFalse(buy(self.b, 1, 11))
        self.assertFalse(buy_atomic(self.b, 1, 11))
        self.assertEqual(stock(self.b, 1), 10)

    def test_report_is_consistent(self):
        total, rows = stock_report(self.b, self.sell_one)
        self.assertEqual(total, sum(stock for _, stock in rows))


if __name__ == "__main__":
    unittest.main()
