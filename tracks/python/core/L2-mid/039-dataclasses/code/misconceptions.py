from dataclasses import dataclass

try:
    @dataclass
    class Cart:
        items: list = []
except ValueError as error:
    print("ValueError:", error)

try:
    @dataclass
    class User:
        name: str = "guest"
        email: str
except TypeError as error:
    print("TypeError:", error)


@dataclass
class Price:
    amount: int


print("types are not checked:", Price("ten"))


@dataclass
class Forgot:
    amount = 0


print("no annotation, no field:", Forgot() == Forgot(), Forgot())
