def min_max(numbers):
    smallest = numbers[0]
    largest = numbers[0]
    for number in numbers:
        if number < smallest:
            smallest = number
        if number > largest:
            largest = number
    return (smallest, largest)


low, high = min_max([4, 9, 2, 7])
print(f"Nhỏ nhất: {low}, lớn nhất: {high}")
