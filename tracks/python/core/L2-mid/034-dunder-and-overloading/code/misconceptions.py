class Point:
    def __init__(self, x):
        self.x = x

    def __eq__(self, other):
        return self.x == other.x


try:
    {Point(1)}
except TypeError as error:
    print("no __hash__:", error)

try:
    print(Point(1) == None)
except AttributeError as error:
    print("no isinstance check:", error)


class Bag:
    def __init__(self, items):
        self.items = items

    def __add__(self, other):
        self.items += other.items
        return self


a, b = Bag([1]), Bag([2])
total = a + b
print("a was changed:", a.items)
