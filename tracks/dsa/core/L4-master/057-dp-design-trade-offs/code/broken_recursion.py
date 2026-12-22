from functools import cache


@cache
def ways(steps):
    if steps <= 1:
        return 1
    return ways(steps - 1) + ways(steps - 2)


ways(100_000)
