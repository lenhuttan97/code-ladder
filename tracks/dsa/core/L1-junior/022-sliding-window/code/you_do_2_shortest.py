def shortest(numbers, target):
    left = total = 0
    best = len(numbers) + 1
    for right, number in enumerate(numbers):
        total += number
        while total >= target:
            best = min(best, right - left + 1)
            total -= numbers[left]
            left += 1
    return best if best <= len(numbers) else 0


if __name__ == "__main__":
    print(shortest([2, 3, 1, 2, 4, 3], 7))
