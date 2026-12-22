import random

PATTERNS = {
    "hash map": 18, "two pointers": 19, "stack": 20, "binary search": 21, "sliding window": 22,
    "linked list": 23, "tree DFS": 24, "heap": 25, "backtracking": 38, "graph": 39,
    "topological sort": 40, "dynamic programming": 41, "greedy": 42, "intervals": 43,
}


def plan(weeks, per_week=4, seed=1):
    """Mixed practice: neighbours differ, and every pattern returns before any appears three times."""
    rng, order = random.Random(seed), []
    while len(order) < weeks * per_week:
        batch = rng.sample(sorted(PATTERNS), len(PATTERNS))
        if order and batch[0] == order[-1]:
            batch.append(batch.pop(0))
        order += batch
    return [order[start:start + per_week] for start in range(0, weeks * per_week, per_week)]


if __name__ == "__main__":
    for week, names in enumerate(plan(4), start=1):
        print(f"week {week}:", ", ".join(f"{name} ({PATTERNS[name]:03d})" for name in names))
