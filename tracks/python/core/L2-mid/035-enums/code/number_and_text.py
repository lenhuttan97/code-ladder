import json
from enum import Enum, IntEnum, StrEnum


class Priority(IntEnum):
    LOW = 1
    HIGH = 3


class Role(StrEnum):
    ADMIN = "admin"
    GUEST = "guest"


class Color(Enum):
    RED = "red"


print("sorts:", sorted([Priority.HIGH, Priority.LOW]))
print("is an int:", Priority.HIGH > 2, "| is a str:", Role.ADMIN == "admin")
print("json:", json.dumps({"role": Role.ADMIN, "priority": Priority.HIGH}))
try:
    json.dumps({"color": Color.RED})
except TypeError as error:
    print("TypeError:", error)
