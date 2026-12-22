"""Solutions for the exercises."""
import re


def hashtags(text):
    return re.findall(r"#(\w+)", text)


def mask_cards(text):
    """Keep only the last four digits of 16-digit card numbers."""
    return re.sub(r"\b(?:\d{4}[ -]?){3}(\d{4})\b", r"**** **** **** \1", text)


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def parse_duration(text):
    """Turn '1h30m', '45m' or '2h' into minutes."""
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?", text)
    if not text or match is None:
        raise ValueError(f"bad duration: {text!r}")
    hours, minutes = (int(part or 0) for part in match.groups())
    return hours * 60 + minutes
