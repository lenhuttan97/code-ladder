import random

from meetings import best_by_brute_force, by_end, by_length, by_start, greedy


def find_counterexample(key, attempts=20_000):
    """Try small random cases; small cases are easy to read."""
    rng = random.Random(1)
    for _ in range(attempts):
        meetings = [(start, start + rng.randint(1, 6)) for start in rng.choices(range(8), k=3)]
        if len(greedy(meetings, key)) < best_by_brute_force(meetings):
            return sorted(meetings)
    return None


for key in (by_start, by_length, by_end):
    print(key.__name__, "->", find_counterexample(key))
