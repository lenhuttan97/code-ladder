"""How many customers must move when 4 shards become 5?"""
from shards import shard_of

CUSTOMERS = range(1, 10_001)
BUCKETS = 1000


def moved_with_modulo():
    return sum(shard_of(c, 4) != shard_of(c, 5) for c in CUSTOMERS)


def moved_with_buckets():
    """Customer -> fixed bucket -> shard. A new shard takes over a fifth of the buckets."""
    before = {bucket: bucket % 4 for bucket in range(BUCKETS)}
    after = {bucket: 4 if bucket % 5 == 0 else shard for bucket, shard in before.items()}
    buckets = [shard_of(c, BUCKETS) for c in CUSTOMERS]
    return sum(before[b] != after[b] for b in buckets)


if __name__ == "__main__":
    print(f"modulo : {moved_with_modulo() / len(CUSTOMERS):.0%} of customers move")
    print(f"buckets: {moved_with_buckets() / len(CUSTOMERS):.0%} of customers move")
