# USD / 1 triệu token: (vào, ghi cache 5 phút, đọc cache, ra). Trang giá xem ngày 2026-12-23, prompt tới 100.000 token.
PRICES = {
    "claude-haiku-5-5": (0.10, 0.125, 0.01, 0.50),
    "claude-sonnet-5-6": (2.00, 2.50, 0.10, 10.00),
}
BATCH_DISCOUNT = 0.5


def cost(model: str, usage: dict, batch: bool = False) -> float:
    fresh, write, read, output = PRICES[model]
    total = (usage["input_tokens"] * fresh
             + usage.get("cache_creation_input_tokens", 0) * write
             + usage.get("cache_read_input_tokens", 0) * read
             + usage["output_tokens"] * output) / 1_000_000
    return total * BATCH_DISCOUNT if batch else total
