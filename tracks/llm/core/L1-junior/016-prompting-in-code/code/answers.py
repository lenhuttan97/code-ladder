"""Lời giải phần Tự làm."""
from html import escape


def wrap_documents(documents: list[str]) -> str:
    parts = [
        f'<document index="{number}">\n{escape(text, quote=False)}\n</document>'
        for number, text in enumerate(documents, 1)
    ]
    return "<documents>\n" + "\n".join(parts) + "\n</documents>"


def render_examples(examples: list[tuple[str, str]]) -> str:
    parts = [
        f"<example>\n<message>{escape(text, quote=False)}</message>\n<label>{label}</label>\n</example>"
        for text, label in examples
    ]
    return "<examples>\n" + "\n".join(parts) + "\n</examples>"


def latest_version(filenames: list[str], name: str) -> int:
    versions = [
        int(file.removeprefix(f"{name}_v").removesuffix(".txt"))
        for file in filenames
        if file.startswith(f"{name}_v") and file.endswith(".txt")
    ]
    if not versions:
        raise ValueError(f"không có prompt tên {name}")
    return max(versions)
