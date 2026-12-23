"""Lịch sử của một agent đã đọc ba tài liệu, viết sẵn theo đúng dạng Messages API."""
from pathlib import Path

DOCS = Path(__file__).parent / "docs"
FILES = ["refund.md", "shipping.md", "warranty.md"]


def read_doc(name: str) -> str:
    return (DOCS / name).read_text(encoding="utf-8")


def build_history() -> list:
    messages = [{"role": "user", "content": "Tóm tắt chính sách cho khách mua máy xay."}]
    for number, name in enumerate(FILES, 1):
        messages += [
            {"role": "assistant", "content": [
                {"type": "tool_use", "id": f"toolu_{number}", "name": "read_doc", "input": {"name": name}}]},
            {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": f"toolu_{number}", "content": read_doc(name)}]},
        ]
    return messages
