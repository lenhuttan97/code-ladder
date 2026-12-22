def reverse(items):
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1


numbers = [1, 2, 3, 4]
reverse(numbers)
print(numbers)
