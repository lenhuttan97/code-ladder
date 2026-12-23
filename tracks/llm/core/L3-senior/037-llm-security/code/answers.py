"""Lời giải phần Tự làm."""
from pathlib import Path

GRANTS = {"summarize_email": {"read_email"}, "reply_customer": {"read_email", "send_email"}}


def tools_for(task: str) -> set:
    return set(GRANTS.get(task, set()))


def safe_path(root: Path, name: str) -> Path:
    root = root.resolve()
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise PermissionError(f"ngoài thư mục được phép: {name}")
    return path


def redact_emails(text: str, keep_domains: set) -> str:
    import re

    def hide(match):
        return match[0] if match[1].lower() in keep_domains else "[email]"

    return re.sub(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)", hide, text)


def approval_message(name: str, args: dict) -> str:
    """Người duyệt phải thấy đúng và đủ tham số sẽ chạy."""
    details = "\n".join(f"  {key}: {args[key]!r}" for key in sorted(args))
    return f"Cho phép {name}?\n{details}"
