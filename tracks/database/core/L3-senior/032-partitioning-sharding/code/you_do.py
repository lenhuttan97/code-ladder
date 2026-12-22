"""Solutions for the exercises."""


def average_total(store):
    """Exercise 2: add up sums and counts; an average of averages is wrong."""
    parts = [s.execute("SELECT COALESCE(SUM(total), 0), COUNT(*) FROM orders").fetchone() for s in store.shards]
    total, count = (sum(column) for column in zip(*parts))
    return total / count if count else None


def new_id(shard_index, sequence, shard_count):
    """Exercise 3: ids that never collide, without asking other shards."""
    return sequence * shard_count + shard_index
