import anthropic

from agent import MODEL
from fake_claude import FakeClaude, message, text

cut = message(text("Tổng tiền các đơn đang giao là 6"), stop_reason="max_tokens")

with FakeClaude([cut]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(model=MODEL, max_tokens=8, messages=[{"role": "user", "content": "Tổng?"}])
    if response.stop_reason != "tool_use":  # "not asking for a tool" is read as "finished"
        print("đáp:", response.content[-1].text)
    print("stop_reason:", response.stop_reason)
