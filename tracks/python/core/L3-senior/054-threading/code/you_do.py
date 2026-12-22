"""Solutions for the exercises."""
import threading


class Counter:
    """Exercise 1: a counter that many threads can use."""

    def __init__(self):
        self._counts = {}
        self._lock = threading.Lock()

    def add(self, key):
        with self._lock:
            self._counts[key] = self._counts.get(key, 0) + 1

    def snapshot(self):
        with self._lock:
            return dict(self._counts)


class OnceCache:
    """Exercise 2: compute each value once, even when many threads ask at the same time."""

    def __init__(self, compute):
        self._compute = compute
        self._values = {}
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            if key not in self._values:
                self._values[key] = self._compute(key)
            return self._values[key]


def repeat_until_stopped(work, seconds, stop):
    """Exercise 3: stop is a threading.Event; wait() returns True as soon as it is set."""
    while not stop.wait(seconds):
        work()
