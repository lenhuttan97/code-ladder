from math import log


def solve(a, b, d):
    """T(n) = a T(n/b) + n^d"""
    critical = log(a, b)
    if abs(critical - d) < 1e-9:
        power = "" if d == 0 else "n " if d == 1 else f"n^{d:g} "
        return power + "log n"
    return f"n^{max(critical, d):.3g}"


def count_work(n, a, b, d):
    if n < 1:
        return 0
    return n**d + a * count_work(n // b, a, b, d)


if __name__ == "__main__":
    for name, a, b, d in [("merge sort", 2, 2, 1), ("binary search", 1, 2, 0),
                          ("Karatsuba", 3, 2, 1), ("two halves, n^2 merge", 2, 2, 2)]:
        ratio = count_work(4096, a, b, d) / count_work(2048, a, b, d)
        print(f"{name}: {solve(a, b, d)}, doubling n multiplies the work by {ratio:.2f}")
