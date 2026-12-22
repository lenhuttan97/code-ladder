from search import first_true


def rotated_min(numbers):
    return numbers[first_true(0, len(numbers) - 1, lambda i: numbers[i] <= numbers[-1])]


if __name__ == "__main__":
    print(rotated_min([4, 5, 1, 2, 3]))
