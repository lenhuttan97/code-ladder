"""Lời giải phần Tự làm."""
from grade import LABELS


def is_clean_label(answer: str) -> bool:
    return answer.strip().lower() in LABELS


def format_failures(answers: dict) -> list[str]:
    return sorted((key for key, value in answers.items() if not is_clean_label(value)), key=int)


def regressions(before: set, after: set) -> list[int]:
    return sorted(before - after)


def should_ship(before: dict, after: dict) -> bool:
    """Chỉ đổi prompt khi tổng tăng và không ca nào đang đúng thành sai."""
    return len(after["passed"]) > len(before["passed"]) and not regressions(before["passed"], after["passed"])
