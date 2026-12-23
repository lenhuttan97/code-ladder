import anthropic

from fake_claude import FakeClaude

with FakeClaude(["Chào An!", "Mình không biết tên bạn."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for question in ["Mình tên là An.", "Mình tên gì?"]:
        client.messages.create(
            model="claude-opus-5-6",
            max_tokens=300,
            messages=[{"role": "user", "content": question}],
        )

print(fake.requests[1]["body"]["messages"])
