def total(items, low, high):
    if low > high:
        return 0
    middle = (low + high) // 2
    return total(items, low, middle) + total(items, middle + 1, high)


print(total([5], 0, 0))
