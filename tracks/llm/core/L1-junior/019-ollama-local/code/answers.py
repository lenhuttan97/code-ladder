"""Lời giải phần Tự làm."""
from ollama import OllamaError, installed_models


def pick_model(preferred: list[str], installed: list[str]) -> str:
    for name in preferred:
        if name in installed:
            return name
    raise OllamaError(f"chưa có mô hình nào trong {preferred}")


def join_stream(parts) -> str:
    return "".join(part["message"]["content"] for part in parts)


def was_truncated(reply: dict) -> bool:
    return reply.get("done_reason") == "length"


def is_running() -> bool:
    try:
        installed_models()
    except OllamaError:
        return False
    return True
