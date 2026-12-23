"""Lời giải phần Tự làm."""
from llm import ask


def route_by_rules(message: str) -> str:
    """Routing không cần mô hình: rẻ và đoán trước được."""
    text = message.lower()
    if "đổi" in text or "trả" in text:
        return "return"
    if "giao" in text or "ship" in text:
        return "shipping"
    return "other"


def majority(answers: list[str], expected: str = "yes") -> bool:
    return sum(a.strip().lower() == expected for a in answers) * 2 > len(answers)


def evaluate_and_improve(client, task: str, max_rounds: int = 3) -> tuple[str, int]:
    """Một lượt viết, một lượt chấm; dừng khi người chấm trả 'ok' hoặc hết vòng."""
    draft = ask(client, "Viết bản nháp.", task)
    for round_number in range(1, max_rounds + 1):
        feedback = ask(client, "Chấm bản nháp: trả 'ok' hoặc nêu chỗ cần sửa.", draft)
        if feedback.lower() == "ok":
            return draft, round_number
        draft = ask(client, "Sửa bản nháp theo góp ý.", f"{draft}\n<feedback>{feedback}</feedback>")
    return draft, max_rounds


def cheapest_pattern(steps_known: bool, needs_specialists: bool, independent_parts: bool) -> str:
    if not steps_known:
        return "agent"
    if needs_specialists:
        return "routing"
    if independent_parts:
        return "parallel"
    return "chaining"
