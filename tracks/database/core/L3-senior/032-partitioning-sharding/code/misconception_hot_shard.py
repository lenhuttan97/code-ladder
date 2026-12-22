"""Sharding by a skewed key: most rows land on one shard."""
from collections import Counter

from shards import shard_of

orders = [("Vietnam", n) for n in range(900)] + [("Laos", n) for n in range(60)] + [("Japan", n) for n in range(40)]
by_country = Counter(shard_of(country, 4) for country, _ in orders)
by_customer = Counter(shard_of(f"{country}-{n}", 4) for country, n in orders)
print("by country :", [by_country[i] for i in range(4)])
print("by customer:", [by_customer[i] for i in range(4)])
