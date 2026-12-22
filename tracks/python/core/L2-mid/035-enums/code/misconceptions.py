from enum import Enum


def ship(status):
    if status == "piad":
        return "shipped"
    return "waiting"


print("typo in a string:", ship("paid"))


class Status(Enum):
    PAID = "paid"
    DONE = "paid"


print("same value makes an alias:", list(Status), Status.DONE is Status.PAID)
print("enum == raw value:", Status.PAID == "paid")

try:
    Status.PIAD
except AttributeError as error:
    print("typo in an enum:", error)
