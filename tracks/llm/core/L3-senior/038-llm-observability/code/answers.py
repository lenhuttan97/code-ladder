"""Lời giải phần Tự làm."""
from analyze import cost


def cost_by(records: list, key: str) -> dict:
    totals = {}
    for record in records:
        if not record["error"]:
            totals[record[key]] = totals.get(record[key], 0.0) + cost(record)
    return totals


def slowest(records: list, limit: int) -> list[int]:
    return [r["id"] for r in sorted(records, key=lambda r: r["seconds"], reverse=True)[:limit]]


def review_queue(records: list) -> list[int]:
    """Lượt cần người xem: lỗi hoặc bị chê."""
    return [r["id"] for r in records if r["error"] or r["rating"] == "down"]


def alerts(summary: dict, max_error_rate: float, max_p95: float) -> list[str]:
    found = []
    if summary["error_rate"] > max_error_rate:
        found.append("error_rate")
    if summary["p95_seconds"] > max_p95:
        found.append("latency_p95")
    return found
