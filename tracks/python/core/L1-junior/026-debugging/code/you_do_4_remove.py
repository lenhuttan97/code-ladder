def remove_even(numbers):
    kept = []
    for number in numbers:
        if number % 2 != 0:
            kept.append(number)
    return kept


assert remove_even([]) == []
print(remove_even([1, 2, 4, 5]))
