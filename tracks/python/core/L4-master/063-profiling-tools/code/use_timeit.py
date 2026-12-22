from timeit import repeat

setup = "numbers = list(range(1000)); wanted = set(numbers)"
for statement in ("999 in numbers", "999 in wanted"):
    best = min(repeat(statement, setup, number=10_000, repeat=5))
    print(f"{statement}: {best / 10_000 * 1e9:.0f} ns")
