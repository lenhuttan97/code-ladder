import anthropic

from context import clear_tool_results, compact, estimate_tokens
from fake_claude import FakeClaude
from history import FILES, build_history

history = build_history()
summary = "Đã đọc 3 tài liệu. Hoàn tiền 5 ngày; giao 2 đến 5 ngày; đồ điện bảo hành 12 tháng."

with FakeClaude([summary]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    compacted = compact(client, "claude-haiku-5-5", history)

index = [{"role": "user", "content": f"Tài liệu có sẵn: {', '.join(FILES)}"}]
for name, messages in [("giữ nguyên", history),
                       ("xóa kết quả cũ, giữ 1", clear_tool_results(history)),
                       ("tóm tắt (compaction)", compacted),
                       ("chỉ đưa mục lục", index)]:
    print(f"{name:24} {estimate_tokens(messages):5} token ước lượng")
