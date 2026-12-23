import anthropic

from assistant import answer
from fake_claude import FakeClaude, message, tool_use

replies = [
    message(
        tool_use("get_order", {"order_id": "A101"}, id="toolu_1"),
        tool_use("shipping_fee", {"area": "province", "total": 90_000}, id="toolu_2"),
    ),
    "Đơn A101 đã giao. Gửi một đơn 90.000 đồng đi tỉnh tốn 35.000 đồng phí.",
]

with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    print("Đáp:", answer(client, "Đơn A101 sao rồi, và gửi đi tỉnh tốn bao nhiêu?", user="code_ladder"))
    results = fake.requests[1]["body"]["messages"][-1]

print("Một message", results["role"], "chứa:")
for block in results["content"]:
    print("  ", block["tool_use_id"], block["content"])
