"""Solutions for the exercises."""
from enum import Enum, Flag, auto


class Weekday(Enum):
    MON = 1
    TUE = 2
    WED = 3
    THU = 4
    FRI = 5
    SAT = 6
    SUN = 7

    @property
    def is_weekend(self):
        return self in (Weekday.SAT, Weekday.SUN)

    def next(self):
        return Weekday(self.value % 7 + 1)


class Channel(Enum):
    EMAIL = "email"
    SMS = "sms"

    @classmethod
    def parse(cls, text):
        """Accept any letter case and list the valid values in the error."""
        try:
            return cls(text.strip().lower())
        except ValueError:
            allowed = ", ".join(member.value for member in cls)
            raise ValueError(f"unknown channel {text!r}, use one of: {allowed}") from None


class Permission(Flag):
    READ = auto()
    WRITE = auto()
    DELETE = auto()


def can_edit(permission):
    return Permission.READ | Permission.WRITE in permission
