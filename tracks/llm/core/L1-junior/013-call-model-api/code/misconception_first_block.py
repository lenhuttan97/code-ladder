import anthropic

from fake_claude import FakeClaude, message, text

thinking = {"type": "thinking", "thinking": "", "signature": "sig-gia"}

with FakeClaude([message(thinking, text("Đáp án là C."))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=300,
        messages=[{"role": "user", "content": "Kiến tiếng Latin là gì? A, B hay C?"}],
    )

first = response.content[0]
print("Khối đầu tiên:", first.type)
print("Chữ lấy được:", repr(getattr(first, "text", "")))
