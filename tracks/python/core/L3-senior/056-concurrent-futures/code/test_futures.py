import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

from fetcher import run_all
from you_do import all_or_nothing, first_answer


def failing():
    raise ConnectionError("down")


class FuturesTest(unittest.TestCase):
    def setUp(self):
        self.pool = ThreadPoolExecutor(max_workers=2)
        self.addCleanup(self.pool.shutdown)

    def test_report(self):
        report = run_all(self.pool, lambda n: 10 // n, [1, 0, 5])
        self.assertEqual(report.results, {1: 10, 5: 2})
        self.assertIsInstance(report.errors[0], ZeroDivisionError)

    def test_first_answer_skips_failures(self):
        self.assertEqual(first_answer(self.pool, [failing, lambda: (time.sleep(0.02), "ok")[1]]), "ok")
        with self.assertRaises(ExceptionGroup):
            first_answer(self.pool, [failing, failing])

    def test_all_or_nothing(self):
        self.assertEqual(all_or_nothing(self.pool, lambda n: n * 2, range(5)), [0, 2, 4, 6, 8])
        started, lock = [], threading.Lock()

        def work(n):
            with lock:
                started.append(n)
            time.sleep(0.01)
            if n == 0:
                raise ValueError("job 0")

        with self.assertRaisesRegex(ValueError, "job 0"):
            all_or_nothing(self.pool, work, range(100))
        self.assertLess(len(started), 50)


if __name__ == "__main__":
    unittest.main()
