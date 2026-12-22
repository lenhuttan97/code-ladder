import unittest

from choreography import build, run
from durable import Crash, run_saga
from orchestrator import place_order
from services import Delivery, Payment, Stock


class SagaTest(unittest.TestCase):
    def test_every_failure_leaves_nothing_behind(self):
        for quantity, amount, day in ((99, 40, "mon"), (3, 999, "mon"), (3, 40, "sun")):
            stock, payment, delivery = Stock(10), Payment(100), Delivery()
            ok, _ = place_order(1, quantity, amount, day, stock, payment, delivery)
            self.assertFalse(ok)
            self.assertEqual((stock.quantity, payment.balance, delivery.booked), (10, 100, {}))

    def test_compensation_can_run_twice(self):
        stock = Stock(10)
        stock.reserve(1, 3)
        stock.release(1)
        stock.release(1)
        self.assertEqual(stock.quantity, 10)

    def test_choreography_gives_stock_back(self):
        stock = Stock(5)
        history = run(("OrderPlaced", {"id": 1, "quantity": 5, "amount": 9}), build(stock, Payment(0)))
        self.assertEqual(history[-1], "OrderCancelled")
        self.assertEqual(stock.quantity, 5)

    def test_restart_after_any_crash_charges_once(self):
        for crash_after in ("stock", "payment"):
            stock, payment, saved = Stock(10), Payment(100), []
            steps = [("stock", lambda: stock.reserve(1, 3)), ("payment", lambda: payment.charge(1, 40))]
            with self.assertRaises(Crash):
                run_saga(steps, saved, crash_after)
            run_saga(steps, saved)
            self.assertEqual((stock.quantity, payment.balance), (7, 60))


if __name__ == "__main__":
    unittest.main()
