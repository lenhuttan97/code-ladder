def lower_bound(numbers, target):
    """First index whose value is >= target, or len(numbers)."""
    low, high = 0, len(numbers)
    while low < high:
        assert all(n < target for n in numbers[:low])
        assert all(n >= target for n in numbers[high:])
        middle = (low + high) // 2
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle
    assert low == high
    return low


if __name__ == "__main__":
    print(lower_bound([1, 3, 3, 7, 9], 3))
    print(lower_bound([1, 3, 3, 7, 9], 10))
