def sorted_squares(numbers):
    left, right = 0, len(numbers) - 1
    result = [0] * len(numbers)
    for slot in range(len(numbers) - 1, -1, -1):
        if abs(numbers[left]) > abs(numbers[right]):
            result[slot] = numbers[left] ** 2
            left += 1
        else:
            result[slot] = numbers[right] ** 2
            right -= 1
    return result


if __name__ == "__main__":
    print(sorted_squares([-4, -1, 0, 3]))
