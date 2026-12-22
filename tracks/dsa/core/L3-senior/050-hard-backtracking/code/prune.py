"""Count the boards visited with and without early pruning."""


def visited(n, prune_early):
    count = 0

    def safe(queens):
        return all(a != b and abs(a - b) != j - i
                   for i, a in enumerate(queens) for j, b in enumerate(queens) if i < j)

    def place(queens):
        nonlocal count
        count += 1
        if len(queens) == n:
            return int(safe(queens))
        return sum(place(queens + [column]) for column in range(n)
                   if not prune_early or safe(queens + [column]))

    return place([]), count


for n in (4, 6):
    print(f"n = {n}: check at the end {visited(n, False)}, check every queen {visited(n, True)}")
