def overall_speedup(share, factor):
    """`share` of the time becomes `factor` times faster; the rest stays."""
    return 1 / ((1 - share) + share / factor)


if __name__ == "__main__":
    print(f"5% of the time, 100x faster:  {overall_speedup(0.05, 100):.2f}x")
    print(f"80% of the time, 2x faster:   {overall_speedup(0.80, 2):.2f}x")
    print(f"80% of the time, 100x faster: {overall_speedup(0.80, 100):.2f}x")
