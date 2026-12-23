"""Lời giải phần Tự làm."""
from bot import Chatbot


def reset(bot: Chatbot) -> None:
    bot.history = []  # tiền đã tiêu thì vẫn đã tiêu


def remaining(bot: Chatbot) -> float:
    return max(0.0, bot.budget - bot.spent)


def pass_rate(cases: list, failed: list) -> float:
    return (len(cases) - len(failed)) / len(cases)


def must_pass_failures(failed: list, critical_ids: set) -> list[int]:
    """Ca quan trọng (bịa thông tin) không được sai dù tổng điểm cao."""
    return [item["id"] for item in failed if item["id"] in critical_ids]
