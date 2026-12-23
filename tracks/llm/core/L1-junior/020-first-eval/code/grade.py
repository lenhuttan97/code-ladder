import json
from pathlib import Path

LABELS = {"shipping", "return", "other"}


def load_cases(path: str = "cases.jsonl") -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line]


def grade(answer: str, expected: str) -> bool:
    # Chỉ bỏ khoảng trắng và hoa thường: câu thừa chữ vẫn là sai, vì code phía sau cần đúng nhãn.
    return answer.strip().lower() == expected


def score(cases: list[dict], answers: dict) -> dict:
    """answers: {id (chuỗi): câu trả lời}. Thiếu câu nào thì câu đó sai."""
    passed = {case["id"] for case in cases if grade(answers.get(str(case["id"]), ""), case["expected"])}
    by_tag = {}
    for case in cases:
        right, total = by_tag.get(case["tag"], (0, 0))
        by_tag[case["tag"]] = (right + (case["id"] in passed), total + 1)
    return {"passed": passed, "total": len(cases), "by_tag": by_tag}
