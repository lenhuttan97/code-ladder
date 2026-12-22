handlers = [lambda: number for number in range(3)]
print([handler() for handler in handlers])

handlers = [lambda number=number: number for number in range(3)]
print([handler() for handler in handlers])
