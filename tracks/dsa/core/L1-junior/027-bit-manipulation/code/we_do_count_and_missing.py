def counting_bits(n):
    ones = [0] * (n + 1)
    for i in range(1, n + 1):
        ones[i] = ones[i >> 1] + (i & 1)
    return ones


def missing_number(numbers):
    result = len(numbers)
    for i, number in enumerate(numbers):
        result ^= i ^ number
    return result


if __name__ == "__main__":
    print(counting_bits(5))
    print(missing_number([3, 0, 1]))
