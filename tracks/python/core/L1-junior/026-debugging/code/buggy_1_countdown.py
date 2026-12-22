def countdown(start):
    numbers = []
    while start > 0:
        numbers.append(start)
        start = start - 1
    return numbers


print(countdown(3))
