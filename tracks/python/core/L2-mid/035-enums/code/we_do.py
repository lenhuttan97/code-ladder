from enum import Enum


class Size(Enum):
    SMALL = ("S", 0)
    LARGE = ("L", 15_000)

    def __init__(self, code, extra_price):
        self.code = code
        self.extra_price = extra_price


def drink_price(base, size):
    return base + size.extra_price


print(drink_price(30_000, Size.LARGE), Size.LARGE.code)
