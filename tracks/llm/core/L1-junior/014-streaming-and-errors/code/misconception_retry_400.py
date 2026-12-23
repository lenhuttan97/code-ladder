import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error

with FakeClaude([error(400, "max_tokens: too large")] * 3) as fake:
    client = client_for(fake)
    for attempt in range(3):
        try:
            client.messages.create(**ASK)
        except anthropic.APIError as problem:
            print(f"lần {attempt + 1}: {problem.status_code}")

print("Số request đã gửi:", len(fake.requests))
