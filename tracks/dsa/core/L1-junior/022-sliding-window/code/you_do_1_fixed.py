def max_sum(numbers, k):
    window = sum(numbers[:k])
    best = window
    for right in range(k, len(numbers)):
        window += numbers[right] - numbers[right - k]
        best = max(best, window)
    return best


if __name__ == "__main__":
    print(max_sum([2, 1, 5, 1, 3], 3))
