class HashMap:
    MAX_LOAD = 0.75

    def __init__(self, bucket_count=8):
        self._buckets = [[] for _ in range(bucket_count)]
        self._size = 0

    def __len__(self):
        return self._size

    def _bucket(self, key):
        return self._buckets[hash(key) % len(self._buckets)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (existing, _) in enumerate(bucket):
            if existing == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1
        if self._size > self.MAX_LOAD * len(self._buckets):
            self._resize(2 * len(self._buckets))

    def get(self, key, default=None):
        for existing, value in self._bucket(key):
            if existing == key:
                return value
        return default

    def _resize(self, bucket_count):
        pairs = [pair for bucket in self._buckets for pair in bucket]
        self._buckets = [[] for _ in range(bucket_count)]
        for key, value in pairs:
            self._bucket(key).append((key, value))

    def longest_bucket(self):
        return max(len(bucket) for bucket in self._buckets)


if __name__ == "__main__":
    prices = HashMap(bucket_count=4)
    prices.put(1, "bút")
    prices.put(5, "vở")
    prices.put(1, "bút chì")
    print(prices._buckets)
    print(prices.get(5), prices.get(9, "không có"), len(prices))

    big = HashMap()
    for i in range(10_000):
        big.put(i * 7, i)
    print("10000 cặp, ngăn dài nhất:", big.longest_bucket())
