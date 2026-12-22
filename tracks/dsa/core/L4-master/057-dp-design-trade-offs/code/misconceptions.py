def knapsack_forward(weights, values, capacity):
    """Wrong for 0/1 knapsack: going up reuses the same item."""
    row = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for room in range(weight, capacity + 1):
            row[room] = max(row[room], row[room - weight] + value)
    return row[-1]


def knapsack(weights, values, capacity):
    row = [0] * (capacity + 1)
    for weight, value in zip(weights, values):
        for room in range(capacity, weight - 1, -1):
            row[room] = max(row[room], row[room - weight] + value)
    return row[-1]


if __name__ == "__main__":
    print("forward:", knapsack_forward([3], [10], 9), "backward:", knapsack([3], [10], 9))
