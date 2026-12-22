import random
import unittest

from consumer import balance, handle, open_db
from gateway import PaymentGateway


class OnceTest(unittest.TestCase):
    def test_any_mix_of_crashes_and_duplicates(self):
        rng = random.Random(23)
        for _ in range(100):
            conn = open_db()
            waiting = [{"id": f"m{i}", "amount": i} for i in range(1, 6)]
            while waiting:
                message = rng.choice(waiting)
                try:
                    handle(conn, message, crash=rng.random() < 0.4)
                except RuntimeError:
                    continue
                if rng.random() < 0.6:
                    waiting.remove(message)
            self.assertEqual(balance(conn), 15)
            conn.close()

    def test_gateway_key(self):
        gateway = PaymentGateway()
        first = gateway.charge(40, "order-1")
        self.assertEqual(gateway.charge(40, "order-1"), first)
        self.assertEqual(gateway.total, 40)
        with self.assertRaises(ValueError):
            gateway.charge(50, "order-1")


if __name__ == "__main__":
    unittest.main()
