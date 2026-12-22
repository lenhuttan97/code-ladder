def search(numbers, target):
    low, high = 0, len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == target:
            return middle
        if numbers[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def first_true(low, high, check):
    """Smallest value in low..high with check(value); check(high) must hold."""
    while low < high:
        middle = (low + high) // 2
        if check(middle):
            high = middle
        else:
            low = middle + 1
    return low


if __name__ == "__main__":
    print(search([-3, 0, 4, 9], 9), search([-3, 0, 4, 9], 5))
    print("Bản lỗi đầu tiên:", first_true(1, 100, lambda version: version >= 37))
