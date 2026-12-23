"""Trần chi phí mỗi người. Giữ chỗ trước khi gọi, tính lại theo usage thật sau khi gọi."""
import json
import threading

INPUT_PRICE, OUTPUT_PRICE = 0.10, 0.50  # USD / 1 triệu token, Claude Haiku 5.5, xem 2026-12-23


class BudgetExceeded(Exception):
    pass


def usd(input_tokens: int, output_tokens: int) -> float:
    return (input_tokens * INPUT_PRICE + output_tokens * OUTPUT_PRICE) / 1_000_000


def worst_case(request: dict) -> float:
    # ước lượng dư: 2 ký tự một token, và coi mô hình viết hết max_tokens
    size = len(json.dumps([request["system"], request["tools"], request["messages"]], default=str))
    return usd(size // 2, request["max_tokens"])


class Budget:
    def __init__(self, limit_usd: float):
        self.limit = limit_usd
        self.spent = {}
        self.lock = threading.Lock()  # endpoint def chạy song song trên nhiều luồng

    def reserve(self, user: str, amount: float) -> None:
        with self.lock:
            if self.spent.get(user, 0.0) + amount > self.limit:
                raise BudgetExceeded(user)
            self.spent[user] = self.spent.get(user, 0.0) + amount

    def settle(self, user: str, reserved: float, actual: float) -> None:
        with self.lock:
            self.spent[user] += actual - reserved
