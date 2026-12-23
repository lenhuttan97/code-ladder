import hashlib
from html import escape
from pathlib import Path
from string import Template

FOLDER = Path(__file__).parent / "prompts"
LABELS = ["shipping", "return", "other"]


def load(name: str, version: int) -> str:
    return (FOLDER / f"{name}_v{version}.txt").read_text(encoding="utf-8")


def fingerprint(prompt: str) -> str:
    """Vài ký tự đầu của SHA-256: ghi kèm mỗi request để biết đã dùng prompt nào."""
    return hashlib.sha256(prompt.encode()).hexdigest()[:8]


def system_prompt(version: int = 2) -> str:
    return Template(load("classify", version)).substitute(shop="Nắng", labels=", ".join(LABELS))


def user_message(text: str) -> str:
    # escape để chữ của khách không đóng được thẻ của mình
    return f"<message>{escape(text, quote=False)}</message>"
