# module: typed code checked by mypy
from collections.abc import Iterable


def total(prices: Iterable[int], discount: float = 0.0) -> int:
    return round(sum(prices) * (1 - discount))


def find_name(users: dict[int, str], user_id: int) -> str | None:
    return users.get(user_id)


def greeting(users: dict[int, str], user_id: int) -> str:
    name = find_name(users, user_id)
    if name is None:
        return "Chào bạn"
    return f"Chào {name.title()}"


print(total([30_000, 45_000], discount=0.1))
print(greeting({1: "lan"}, 1), "|", greeting({}, 1))
