def longest_two_kinds(numbers):
    counts = {}
    left = best = 0
    for right, number in enumerate(numbers):
        counts[number] = counts.get(number, 0) + 1
        while len(counts) > 2:
            counts[numbers[left]] -= 1
            if counts[numbers[left]] == 0:
                del counts[numbers[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    print(longest_two_kinds([1, 2, 1, 3, 3]))
