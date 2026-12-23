import anthropic

from fake_claude import FakeClaude

ASK = {"model": "claude-opus-5-6", "max_tokens": 300,
       "messages": [{"role": "user", "content": "Vì sao trời xanh?"}]}


def client_for(fake: FakeClaude, **options) -> anthropic.Anthropic:
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", **options)
