def count_less(items, limit, low, high):
    if low > high:
        return 0
    if low == high:
        return 1 if items[low] < limit else 0
    middle = (low + high) // 2
    return count_less(items, limit, low, middle) + count_less(items, limit, middle + 1, high)


assert count_less([], 5, 0, -1) == 0
print(count_less([4, 9, 1, 7], 5, 0, 3))
