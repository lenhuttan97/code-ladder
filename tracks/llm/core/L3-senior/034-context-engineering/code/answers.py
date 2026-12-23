"""Lời giải phần Tự làm."""
from pathlib import Path


def select_docs(question: str, index: dict[str, str]) -> list[str]:
    """Chỉ lấy tài liệu có từ khóa xuất hiện trong câu hỏi."""
    text = question.lower()
    return [name for name, keyword in index.items() if keyword.lower() in text]


def needs_compaction(tokens: int, window: int, ratio: float = 0.8) -> bool:
    return tokens >= window * ratio


def keep_recent(messages: list, summary: str, turns: int) -> list:
    """Tóm tắt phần cũ, giữ nguyên `turns` cặp cuối (messages luân phiên user/assistant)."""
    recent = messages[-2 * turns:] if turns else []
    head = {"role": "user", "content": f"<summary>{summary}</summary>"}
    if recent and recent[0]["role"] == "user":
        head = {"role": "user", "content": head["content"] + "\n" + recent[0]["content"]}
        recent = recent[1:]
    return [head] + recent


def append_note(path: Path, line: str) -> None:
    with path.open("a", encoding="utf-8") as file:
        file.write(line.rstrip("\n") + "\n")
