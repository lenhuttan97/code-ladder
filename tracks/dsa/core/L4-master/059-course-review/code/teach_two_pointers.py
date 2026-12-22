def pair_by_brute_force(numbers, target):
    checks = 0
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            checks += 1
            if numbers[i] + numbers[j] == target:
                return checks
    return checks


def pair_from_both_ends(numbers, target):
    left, right, checks = 0, len(numbers) - 1, 0
    while left < right:
        checks += 1
        total = numbers[left] + numbers[right]
        if total == target:
            return checks
        if total < target:
            left += 1
        else:
            right -= 1
    return checks


for size in (10, 100, 1000):
    numbers = list(range(size))
    target = 2 * size
    print(size, "numbers:", pair_by_brute_force(numbers, target), "checks vs", pair_from_both_ends(numbers, target))
