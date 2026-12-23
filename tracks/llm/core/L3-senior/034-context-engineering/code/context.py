import json

CLEARED = "[đã xóa kết quả cũ, đọc lại bằng công cụ nếu cần]"


def estimate_tokens(messages: list) -> int:
    """Ước lượng 4 ký tự = 1 token; dùng thật thì gọi client.messages.count_tokens."""
    return len(json.dumps(messages, ensure_ascii=False)) // 4


def clear_tool_results(messages: list, keep: int = 1) -> list:
    """Giữ `keep` kết quả công cụ mới nhất, thay các kết quả cũ hơn bằng một dòng ngắn."""
    results = [block for m in messages if isinstance(m["content"], list)
               for block in m["content"] if block.get("type") == "tool_result"]
    old = {block["tool_use_id"] for block in results[: max(len(results) - keep, 0)]}

    def shorten(block):
        if block.get("type") == "tool_result" and block["tool_use_id"] in old:
            return {**block, "content": CLEARED}
        return block

    return [{**m, "content": [shorten(b) for b in m["content"]]} if isinstance(m["content"], list) else m
            for m in messages]


def compact(client, model: str, messages: list) -> list:
    """Thay cả lịch sử bằng một bản tóm tắt do mô hình viết."""
    transcript = json.dumps(messages, ensure_ascii=False)
    response = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=[{"role": "user", "content":
                   "Tóm tắt để tiếp tục công việc: mục tiêu, việc đã làm, điều đã tìm được, "
                   f"việc còn lại.\n<transcript>{transcript}</transcript>"}],
    )
    summary = "".join(b.text for b in response.content if b.type == "text")
    return [{"role": "user", "content": f"<summary>{summary}</summary>"}]
