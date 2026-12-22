def remove_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            numbers.remove(number)
    return numbers


print(remove_even([1, 2, 4, 5]))
