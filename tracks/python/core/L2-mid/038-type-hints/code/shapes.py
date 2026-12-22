# module: structural typing, literals and generics
from collections.abc import Callable, Sequence
from typing import Literal, Protocol, TypedDict

type Channel = Literal["email", "sms"]


class Sender(Protocol):
    def send(self, to: str, text: str) -> bool: ...


class ConsoleSender:
    def send(self, to: str, text: str) -> bool:
        print(f"{to}: {text}")
        return True


class Order(TypedDict):
    id: int
    total: int


def notify(sender: Sender, channel: Channel, orders: Sequence[Order]) -> int:
    return sum(sender.send(channel, f"đơn {order['id']}") for order in orders)


def first[T](items: Sequence[T], matches: Callable[[T], bool]) -> T | None:
    for item in items:
        if matches(item):
            return item
    return None


print(notify(ConsoleSender(), "sms", [{"id": 7, "total": 100}]))
print(first([3, 8, 12], lambda n: n > 5))
