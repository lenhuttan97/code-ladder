from solutions import subarray_sum


def window_sum(numbers, target):
    """Wrong when numbers may be negative: shrinking the window no longer lowers the sum."""
    start = total = found = 0
    for end, number in enumerate(numbers):
        total += number
        while total > target and start <= end:
            total -= numbers[start]
            start += 1
        found += total == target
    return found


for numbers in ([1, 2, 3], [3, -1, 1, 2]):
    print(numbers, "window:", window_sum(numbers, 3), "prefix + map:", subarray_sum(numbers, 3))
