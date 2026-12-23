"""Lời giải phần Tự làm."""
import math


def reads_to_break_even(write_multiplier: float, read_multiplier: float) -> int:
    """Số lượt đọc tối thiểu để có cache rẻ hơn không cache. Đơn vị: giá một lần gửi thường."""
    # không cache: 1 + n; có cache: write + n * read
    return max(0, math.floor((write_multiplier - 1) / (1 - read_multiplier)) + 1)


def split_batches(requests: list, max_count: int) -> list:
    return [requests[i:i + max_count] for i in range(0, len(requests), max_count)]


def retry_ids(results: dict) -> list[str]:
    """custom_id gửi lại được: hết hạn, hoặc errored nhưng không phải do request sai."""
    return sorted(
        key for key, result in results.items()
        if result["type"] == "expired"
        or (result["type"] == "errored" and result["error_type"] != "invalid_request_error")
    )


def hit_rate(usages: list) -> float:
    read = sum(u.get("cache_read_input_tokens", 0) for u in usages)
    total = read + sum(u["input_tokens"] + u.get("cache_creation_input_tokens", 0) for u in usages)
    return read / total if total else 0.0
