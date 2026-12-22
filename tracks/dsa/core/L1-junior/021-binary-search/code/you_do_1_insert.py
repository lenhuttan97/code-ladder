from search import first_true


def insert_position(numbers, target):
    return first_true(0, len(numbers), lambda i: i == len(numbers) or numbers[i] >= target)


if __name__ == "__main__":
    print(*[insert_position([1, 3, 5], target) for target in [3, 4, 9]])
