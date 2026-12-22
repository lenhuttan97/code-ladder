def apply_twice(change, value):
    return change(change(value))


print(apply_twice(lambda n: n * 3, 2))
