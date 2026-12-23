"""Mô phỏng luật cache trong tài liệu, gắn vào server giả. KHÔNG phải cache thật:
bỏ qua thời hạn 5 phút, cửa sổ tìm 20 block và tokenizer thật."""
import json

from fake_claude import estimate_tokens, message, text

MINIMUM = 512  # Claude Haiku 5.5, Sonnet 5.6, Opus 5.6


class CacheSim:
    def __init__(self):
        self.entries = set()

    def __call__(self, body: dict):
        blocks = body.get("system") if isinstance(body.get("system"), list) else []
        marked = [i for i, block in enumerate(blocks) if "cache_control" in block]
        total = estimate_tokens([body.get("system"), body["messages"]])
        read = write = 0
        if marked:
            prefix = json.dumps([body["model"], blocks[: marked[-1] + 1]], ensure_ascii=False)
            size = estimate_tokens(blocks[: marked[-1] + 1])
            if size >= MINIMUM:  # ngắn hơn: không cache, cũng không báo lỗi
                read, write = (size, 0) if prefix in self.entries else (0, size)
                self.entries.add(prefix)
        usage = {"input_tokens": max(1, total - read - write), "output_tokens": 60,
                 "cache_read_input_tokens": read, "cache_creation_input_tokens": write}
        return message(text("(câu trả lời viết sẵn)"), usage=usage)
