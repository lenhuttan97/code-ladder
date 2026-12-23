import sys

import anthropic

sys.tracebacklimit = 0  # chỉ in dòng lỗi cho gọn

client = anthropic.Anthropic()  # không có ANTHROPIC_API_KEY, chưa đăng nhập
client.messages.create(
    model="claude-opus-5-6",
    max_tokens=300,
    messages=[{"role": "user", "content": "Chào"}],
)
