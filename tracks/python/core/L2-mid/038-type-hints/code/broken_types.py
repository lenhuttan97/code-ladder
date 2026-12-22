# module: deliberate mistakes, shown to mypy
from orders import find_name, total

total("30000")
total([30_000], discount="10%")

name = find_name({1: "lan"}, 1)
print(name.upper())


def average(scores: list[float]) -> float:
    if scores:
        return sum(scores) / len(scores)
