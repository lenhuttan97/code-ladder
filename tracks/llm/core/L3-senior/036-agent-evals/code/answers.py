"""Lời giải phần Tự làm."""


def pass_at_k(results: list[bool], k: int) -> bool:
    """Có ít nhất một lượt đạt trong k lượt đầu."""
    return any(results[:k])


def pass_all_k(results: list[bool], k: int) -> bool:
    """Cả k lượt đầu đều đạt."""
    return len(results) >= k and all(results[:k])


def forbidden_calls(trial: dict, forbidden: set) -> list[str]:
    return [call["name"] for call in trial["calls"] if call["name"] in forbidden]


def regressions(before: dict, after: dict) -> list[str]:
    """before/after: {việc: tỉ lệ đạt}. Việc tụt điểm, xếp theo tên."""
    return sorted(task for task, rate in before.items() if after.get(task, 0.0) < rate)
