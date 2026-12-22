from collections.abc import Callable, Iterable
from typing import Protocol


def first_match[T](items: Iterable[T], accept: Callable[[T], bool]) -> T | None:
    for item in items:
        if accept(item):
            return item
    return None


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class ConsoleNotifier:
    def send(self, message: str) -> None:
        print(message)


class MemoryNotifier:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, message: str) -> None:
        self.sent.append(message)


def confirm_order(order_id: int, notifier: Notifier) -> None:
    notifier.send(f"order {order_id} confirmed")


confirm_order(7, ConsoleNotifier())
memory = MemoryNotifier()
confirm_order(8, memory)
