def countdown(start):
    numbers = []
    while start >= 0:
        numbers.append(start)
        start = start - 1
    return numbers


assert countdown(0) == [0]
print(countdown(3))
