import random


def find_by_scanning(rows, wanted):
    looks = 0
    for row in rows:
        looks += 1
        if row == wanted:
            return looks
    return looks


def find_in_sorted(rows, wanted):
    looks, low, high = 0, 0, len(rows) - 1
    while low <= high:
        looks += 1
        middle = (low + high) // 2
        if rows[middle] == wanted:
            return looks
        if rows[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return looks


if __name__ == "__main__":
    for size in [10, 1_000, 100_000]:
        phones = list(range(size))
        random.Random(1).shuffle(phones)
        wanted = phones[-1]
        print(f"{size:>7} rows: scan {find_by_scanning(phones, wanted):>6} looks, "
              f"sorted {find_in_sorted(sorted(phones), wanted)} looks")
