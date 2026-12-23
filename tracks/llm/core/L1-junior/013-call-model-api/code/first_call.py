import anthropic

from fake_claude import FakeClaude

with FakeClaude(["Token là mẩu chữ mà mô hình đọc và viết."]) as fake:
    # Gọi API thật: bỏ cả hai tham số, SDK tự đọc biến ANTHROPIC_API_KEY.
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=300,
        system="Trả lời bằng tiếng Việt, tối đa hai câu.",
        messages=[{"role": "user", "content": "Token là gì?"}],
    )

for block in response.content:
    if block.type == "text":
        print(block.text)
print("stop_reason:", response.stop_reason)
print("input_tokens:", response.usage.input_tokens)
print("output_tokens:", response.usage.output_tokens)
