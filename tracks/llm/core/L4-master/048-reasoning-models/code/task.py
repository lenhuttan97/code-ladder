# module: add digits modulo 10, answering directly or writing the running sums first
import itertools
import random

import torch

WORDS = [*"0123456789", "?", ">", "=", "."]
TO_ID = {word: i for i, word in enumerate(WORDS)}
END = TO_ID["."]
LONG = list(itertools.product(range(10), repeat=4))
random.Random(0).shuffle(LONG)
TEST, PRACTICE = LONG[:500], LONG[500:]  # 4-digit questions for measuring and for reinforcement learning
SHORT = list(itertools.product(range(10), repeat=2))


def question(digits):
    return [TO_ID[str(d)] for d in digits] + [TO_ID["?"]]


def direct(digits):
    return [TO_ID["="], TO_ID[str(sum(digits) % 10)], END]


def stepwise(digits):
    sums = [TO_ID[str(s % 10)] for s in itertools.accumulate(digits)][1:]
    return [TO_ID[">"], *sums, TO_ID["="], sums[-1], END]


def tensor(rows):
    """Pad rows with "." to the same length."""
    width = max(len(row) for row in rows)
    return torch.tensor([row + [END] * (width - len(row)) for row in rows])
