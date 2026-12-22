def off_by_one(numbers, target):
    """Wrong: `high = middle - 1` may throw away the answer."""
    low, high = 0, len(numbers)
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return low


def coins_greedy(coins, amount):
    """Wrong for some coin sets: always take the largest coin."""
    used = []
    for coin in sorted(coins, reverse=True):
        while amount >= coin:
            amount -= coin
            used.append(coin)
    return used


print("off_by_one:", off_by_one([1, 3, 5], 3), "expected 1;", off_by_one([1, 3], 3), "expected 1")
print("coins for 6:", coins_greedy([1, 3, 4], 6), "but 3 + 3 uses two")
