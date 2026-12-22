def count_primes(limits):
    """Count primes in [low, high). Pure CPU work."""
    low, high = limits
    return sum(n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(low, high))


def split(high, parts):
    """Cut [0, high) into many small ranges, so that no worker waits for a big one."""
    size = high // parts
    return [(i * size, high if i == parts - 1 else (i + 1) * size) for i in range(parts)]
