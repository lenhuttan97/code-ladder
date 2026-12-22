numbers = [10, 20]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
try:
    next(iterator)
except StopIteration:
    print("StopIteration: nothing left")
