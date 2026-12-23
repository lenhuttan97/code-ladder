"""Lời giải phần Tự làm."""


def allow(history: list, now: float, limit: int, window: float) -> bool:
    """Giới hạn tần suất: tối đa limit lượt trong window giây. history: thời điểm các lượt trước."""
    return sum(now - moment < window for moment in history) < limit


def is_expired(created: float, now: float, ttl: float) -> bool:
    return now - created >= ttl


def newly_failing(before: dict, after: dict) -> list[str]:
    """before/after: {ca: danh sách lỗi}. Ca trước đạt, giờ trượt."""
    return sorted(case for case, errors in after.items() if errors and before.get(case) == [])


def error_rate(records: list) -> float:
    bad = sum(record["outcome"] != "answered" for record in records)
    return bad / len(records) if records else 0.0
