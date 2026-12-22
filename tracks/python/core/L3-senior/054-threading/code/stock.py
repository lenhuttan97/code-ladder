import threading
import time


class Stock:
    def __init__(self, quantity):
        self._quantity = quantity
        self._lock = threading.Lock()

    def buy(self, quantity):
        with self._lock:
            if self._quantity < quantity:
                return False
            left = self._quantity
            time.sleep(0.001)
            self._quantity = left - quantity
            return True

    @property
    def quantity(self):
        with self._lock:
            return self._quantity
