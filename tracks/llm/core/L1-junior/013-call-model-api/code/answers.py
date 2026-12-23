"""Lời giải phần Tự làm."""


def load_api_key(environ: dict) -> str:
    key = environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Chưa đặt biến môi trường ANTHROPIC_API_KEY")
    return key


def mask_key(key: str) -> str:
    """Chỉ để lại 4 ký tự cuối; khóa quá ngắn thì che hết."""
    if len(key) <= 8:
        return "****"
    return "****" + key[-4:]


def reply_text(response) -> str:
    return "".join(block.text for block in response.content if block.type == "text")


def total_tokens(usages: list) -> tuple[int, int]:
    return sum(u.input_tokens for u in usages), sum(u.output_tokens for u in usages)
