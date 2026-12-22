import sys


class Plain:
    def __init__(self):
        self.x, self.y = 1, 2


class Slotted:
    __slots__ = ("x", "y")

    def __init__(self):
        self.x, self.y = 1, 2


print("list of 1000 ints, the list only:", sys.getsizeof(list(range(1000))))
print("slotted is smaller:", sys.getsizeof(Slotted()) < sys.getsizeof(Plain()) + sys.getsizeof(Plain().__dict__))
try:
    Slotted().z = 3
except AttributeError as error:
    print("AttributeError:", error)
