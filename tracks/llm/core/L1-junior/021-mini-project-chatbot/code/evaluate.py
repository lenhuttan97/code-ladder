import json
from pathlib import Path


def load_cases(path: str = "cases.jsonl") -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line]


def grade(answer: str, case: dict) -> bool:
    text = answer.lower()
    return (all(word.lower() in text for word in case["must"])
            and not any(word.lower() in text for word in case["must_not"]))


def evaluate(cases: list[dict], answer) -> list[dict]:
    """answer(question) -> str. Trả các ca không đạt."""
    failed = []
    for case in cases:
        reply = answer(case["question"])
        if not grade(reply, case):
            failed.append({"id": case["id"], "question": case["question"], "reply": reply})
    return failed
