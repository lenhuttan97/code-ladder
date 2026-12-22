import threading
import time
import unittest

from stock import Stock
from worker_queue import run_workers
from you_do import Counter, OnceCache, repeat_until_stopped


def together(target, count):
    threads = [threading.Thread(target=target) for _ in range(count)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


class ThreadsTest(unittest.TestCase):
    def test_stock_never_goes_negative(self):
        stock = Stock(7)
        together(lambda: stock.buy(2), 10)
        self.assertEqual(stock.quantity, 1)

    def test_workers_handle_every_job(self):
        results, errors = run_workers(range(50), lambda n: 100 // (n - 7))
        self.assertEqual(len(results), 49)
        self.assertEqual(list(errors), [7])

    def test_counter(self):
        counter = Counter()
        together(lambda: [counter.add("x") for _ in range(500)], 8)
        self.assertEqual(counter.snapshot(), {"x": 4000})

    def test_cache_computes_once(self):
        calls = []
        cache = OnceCache(lambda key: (time.sleep(0.01), calls.append(key), key * 2)[-1])
        together(lambda: cache.get(4), 8)
        self.assertEqual((calls, cache.get(4)), ([4], 8))

    def test_stop_wakes_the_loop(self):
        stop, calls = threading.Event(), []
        thread = threading.Thread(target=repeat_until_stopped, args=(lambda: calls.append(1), 30, stop))
        thread.start()
        stop.set()
        thread.join(timeout=2)
        self.assertFalse(thread.is_alive())
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
