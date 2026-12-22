def best_speedup(parallel_share, workers):
    """Amdahl's law: the part that cannot be split sets the limit."""
    return 1 / ((1 - parallel_share) + parallel_share / workers)


for workers in (2, 4, 8, 1000):
    print(f"{workers:>4} workers: x{best_speedup(0.9, workers):.1f}")
