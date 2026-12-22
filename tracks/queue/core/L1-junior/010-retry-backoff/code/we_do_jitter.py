import random
from collections import Counter

from retry import backoff


def busiest_second(delays):
    counts = Counter(int(delay) for delay in delays)
    return max(counts.values())


rng = random.Random(10)
same = [backoff(5) for _ in range(1000)]
spread = [rng.uniform(0, backoff(5)) for _ in range(1000)]
print("Không jitter:", busiest_second(same))
print("Có jitter dưới 100:", busiest_second(spread) < 100)
