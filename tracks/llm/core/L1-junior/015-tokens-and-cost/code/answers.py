"""Lời giải phần Tự làm."""
from cost import cost


def daily_cost(model: str, input_tokens: int, output_tokens: int, calls: int) -> float:
    return cost(model, input_tokens, output_tokens) * calls


def cheapest(models: list, input_tokens: int, output_tokens: int) -> str:
    return min(models, key=lambda model: cost(model, input_tokens, output_tokens))


def fits(input_tokens: int, max_tokens: int, context_window: int) -> bool:
    return input_tokens + max_tokens <= context_window


def trim_keep_first(messages: list, budget: int, count) -> list:
    """Giữ cặp đầu tiên (thường nêu bối cảnh), bỏ các cặp cũ sau nó."""
    head, rest = messages[:2], messages[2:]
    while len(rest) > 1 and count(head + rest) > budget:
        rest = rest[2:]
    return head + rest
