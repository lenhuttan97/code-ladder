"""Hash sharding: every shard is a separate database that knows nothing about the others."""
import hashlib
import sqlite3


def shard_of(customer_id, shard_count):
    """Same customer, same shard, on every machine and in every run."""
    digest = hashlib.sha256(str(customer_id).encode()).digest()
    return int.from_bytes(digest[:8]) % shard_count


class ShardedOrders:
    def __init__(self, shard_count):
        self.shards = [sqlite3.connect(":memory:") for _ in range(shard_count)]
        self.queries = 0
        for shard in self.shards:
            shard.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total INTEGER)")

    def add(self, order_id, customer_id, total):
        shard = self.shards[shard_of(customer_id, len(self.shards))]
        shard.execute("INSERT INTO orders VALUES (?, ?, ?)", (order_id, customer_id, total))

    def _read(self, shard, sql, args=()):
        self.queries += 1
        return shard.execute(sql, args).fetchall()

    def of_customer(self, customer_id):
        """The shard key is known: ask one shard."""
        shard = self.shards[shard_of(customer_id, len(self.shards))]
        return self._read(shard, "SELECT id, total FROM orders WHERE customer_id = ? ORDER BY id", (customer_id,))

    def biggest(self, limit):
        """No shard key: ask every shard, then merge the partial answers."""
        rows = []
        for shard in self.shards:
            rows += self._read(shard, "SELECT total, id FROM orders ORDER BY total DESC, id LIMIT ?", (limit,))
        return sorted(rows, key=lambda row: (-row[0], row[1]))[:limit]


def sample(shard_count=4):
    store = ShardedOrders(shard_count)
    for order_id in range(1, 1001):
        store.add(order_id, customer_id=order_id % 200 + 1, total=order_id * 7 % 1000)
    return store


if __name__ == "__main__":
    store = sample()
    print("rows per shard:", [s.execute("SELECT COUNT(*) FROM orders").fetchone()[0] for s in store.shards])
    print("customer 7:", store.of_customer(7), "| queries:", store.queries)
    store.queries = 0
    print("top 3:", store.biggest(3), "| queries:", store.queries)
