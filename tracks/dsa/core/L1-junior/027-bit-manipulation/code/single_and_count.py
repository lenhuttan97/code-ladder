def single_number(numbers):
    result = 0
    for number in numbers:
        result ^= number
    return result


def count_ones(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


if __name__ == "__main__":
    print(single_number([4, 1, 2, 1, 2]))
    print(count_ones(0b1011), count_ones(128), count_ones(0))
