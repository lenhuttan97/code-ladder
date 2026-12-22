squares = (n * n for n in range(4))
print("first sum:", sum(squares), "| second sum:", sum(squares))

try:
    (n for n in range(4))[0]
except TypeError as error:
    print("TypeError:", error)


def load(path):
    if not path:
        raise ValueError("path is empty")
    yield path


lines = load("")
print("no error yet")
try:
    next(lines)
except ValueError as error:
    print("ValueError:", error)
