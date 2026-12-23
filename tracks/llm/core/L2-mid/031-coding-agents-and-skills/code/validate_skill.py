"""Check SKILL.md frontmatter against the Agent Skills specification (name and description)."""
import re


def frontmatter(text):
    if not text.startswith("---\n"):
        raise ValueError("the first line must be ---")
    block = text[4:].split("\n---", 1)[0]
    return dict(line.split(": ", 1) for line in block.splitlines() if ": " in line)


def problems(text, folder):
    fields = frontmatter(text)
    name, description = fields.get("name", ""), fields.get("description", "")
    found = []
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        found.append(f"name không hợp lệ: {name!r}")
    if name != folder:
        found.append(f"name {name!r} khác tên thư mục {folder!r}")
    if not 0 < len(description) <= 1024:
        found.append("description phải có từ 1 đến 1024 ký tự")
    return found
