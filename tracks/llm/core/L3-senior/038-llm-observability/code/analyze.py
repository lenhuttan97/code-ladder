import json
import math

# USD cho một triệu token (vào, ra, đọc cache), trang giá xem ngày 2026-12-23; prompt tới 100.000 token.
PRICES = {"claude-haiku-5-5": (0.10, 0.50, 0.01), "claude-sonnet-5-6": (2.00, 10.00, 0.10)}


def cost(record: dict) -> float:
    """record: một lượt gọi. input_tokens đã gồm phần đọc cache; chưa tính phí ghi cache."""
    fresh = record["input_tokens"] - record["cache_read"]
    input_price, output_price, read_price = PRICES[record["model"]]
    return (fresh * input_price + record["cache_read"] * read_price
            + record["output_tokens"] * output_price) / 1_000_000


def percentile(values: list, percent: float) -> float:
    ordered = sorted(values)
    return ordered[max(0, math.ceil(len(ordered) * percent / 100) - 1)]


def summarize(records: list) -> dict:
    ok = [r for r in records if not r["error"]]
    rated = [r for r in ok if r["rating"] is not None]
    return {
        "requests": len(records),
        "error_rate": round(1 - len(ok) / len(records), 3),
        "p50_seconds": percentile([r["seconds"] for r in ok], 50),
        "p95_seconds": percentile([r["seconds"] for r in ok], 95),
        "cost_usd": round(sum(cost(r) for r in ok), 4),
        "rated": len(rated),
        "thumbs_down_rate": round(sum(r["rating"] == "down" for r in rated) / len(rated), 3) if rated else None,
    }


def load(path: str) -> list:
    with open(path, encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]
