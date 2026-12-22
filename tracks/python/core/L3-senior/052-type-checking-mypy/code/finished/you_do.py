from collections.abc import Iterable
from typing import Protocol, TypedDict


class User(TypedDict):
    name: str
    email: str | None


def email_domain(user: User) -> str:
    """Exercise 1: handle the missing email."""
    if user["email"] is None:
        return ""
    return user["email"].partition("@")[2]


def group_by_first_letter[T](items: Iterable[T], names: Iterable[str]) -> dict[str, list[T]]:
    """Exercise 2: the lists keep the type of the items."""
    groups: dict[str, list[T]] = {}
    for item, name in zip(items, names):
        groups.setdefault(name[:1], []).append(item)
    return groups


class Priced(Protocol):
    """Exercise 3: anything with a price, no inheritance needed."""

    @property
    def price(self) -> int: ...


def cheapest(items: Iterable[Priced]) -> int:
    return min(item.price for item in items)
