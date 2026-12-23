"""Lời giải phần Tự làm."""
import anthropic


def is_retryable(status: int) -> bool:
    return status in (408, 409, 429) or status >= 500


def stream_text(client: anthropic.Anthropic, on_chunk, **request) -> str:
    with client.messages.stream(**request) as stream:
        for chunk in stream.text_stream:
            on_chunk(chunk)
        return stream.get_final_text()


def stream_with_retry(client: anthropic.Anthropic, attempts: int = 3, **request) -> str:
    """Lỗi giữa stream thì bỏ phần dở và gửi lại từ đầu; SDK không tự làm việc này."""
    for attempt in range(1, attempts + 1):
        chunks = []
        try:
            stream_text(client, chunks.append, **request)
        except anthropic.APIStatusError as problem:
            if problem.type != "overloaded_error" or attempt == attempts:
                raise
        else:
            return "".join(chunks)
    raise ValueError("attempts phải lớn hơn 0")
