# module: the same made-up log on every run.
import random


def make_lines(count, seed=1):
    rng = random.Random(seed)
    return [f"2026-01-01T10:00:00 user{rng.randrange(count // 4)} /page/{rng.randrange(150)} {rng.randrange(900)}"
            for _ in range(count)]
