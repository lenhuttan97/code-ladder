import threading


class Cache:
    """Exercise 2: compute each key once, even when many threads ask together."""

    def __init__(self, load):
        self._load, self._lock, self._values = load, threading.Lock(), {}

    def get(self, key):
        with self._lock:
            if key not in self._values:
                self._values[key] = self._load(key)
            return self._values[key]


if __name__ == "__main__":
    calls = []
    cache = Cache(lambda key: calls.append(key) or key.upper())
    threads = [threading.Thread(target=cache.get, args=("tea",)) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(cache.get("tea"), "loaded", len(calls), "time")
