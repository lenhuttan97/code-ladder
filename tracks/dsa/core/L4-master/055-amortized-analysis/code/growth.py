def append_costs(count, grow):
    """Cost of each append, counted in element writes (copies included)."""
    capacity, size, costs = 1, 0, []
    for _ in range(count):
        cost = 1
        if size == capacity:
            cost += size
            capacity = grow(capacity)
        size += 1
        costs.append(cost)
    return costs


if __name__ == "__main__":
    print("first 17 costs:", append_costs(17, lambda c: c * 2))
    for count in [1_000, 10_000, 100_000]:
        doubled = sum(append_costs(count, lambda c: c * 2))
        plus_ten = sum(append_costs(count, lambda c: c + 10))
        print(f"{count:>7} appends: doubling {doubled / count:.2f} each, +10 slots {plus_ten / count:.2f} each")
