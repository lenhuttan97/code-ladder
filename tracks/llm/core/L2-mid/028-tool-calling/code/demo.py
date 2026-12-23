import anthropic

from assistant import answer
from fake_claude import FakeClaude, message, text, tool_use

replies = [
    message(text("Để tôi tra đơn."), tool_use("get_order", {"order_id": "A100"}, id="toolu_1")),
    "Đơn A100 đang được giao, tổng 250.000 đồng.",
]

with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    print("Đáp:", answer(client, "Đơn A100 của tôi tới đâu rồi?", user="code_ladder"))
    first, second = [r["body"] for r in fake.requests]

print("Lượt 1 gửi công cụ:", [t["name"] for t in first["tools"]])
print("Lượt 2 gửi các message:")
for item in second["messages"]:
    content = item["content"]
    if isinstance(content, str):
        print(f"  {item['role']:9} {content}")
        continue
    for block in content:
        detail = {"text": "text", "tool_use": "input", "tool_result": "content"}[block["type"]]
        print(f"  {item['role']:9} {block['type']}: {block[detail]}")
