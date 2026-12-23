import anthropic

from fake_claude import FakeClaude

MODEL = "claude-haiku-5-5"


def ask(client: anthropic.Anthropic, system: str, text: str) -> str:
    response = client.messages.create(model=MODEL, max_tokens=500, system=system,
                                      messages=[{"role": "user", "content": text}])
    return "".join(b.text for b in response.content if b.type == "text").strip()


def by_system(answers: dict):
    """Câu trả lời giả chọn theo system prompt, để gọi song song vẫn ra đúng chỗ."""
    return lambda body: answers[body["system"]]


def client_for(fake: FakeClaude) -> anthropic.Anthropic:
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
