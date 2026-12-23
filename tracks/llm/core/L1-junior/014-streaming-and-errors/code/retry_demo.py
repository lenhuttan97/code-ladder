import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error

busy = error(429, "Rate limit reached", retry_after=1)

with FakeClaude([busy, error(529, "Overloaded"), "Được rồi."]) as fake:
    response = client_for(fake).messages.create(**ASK)  # mặc định thử lại tối đa 2 lần
    reply = "".join(block.text for block in response.content if block.type == "text")
    print(reply, "sau", len(fake.requests), "lần gửi")

with FakeClaude([busy] * 3) as fake:
    try:
        client_for(fake, max_retries=1).messages.create(**ASK)
    except anthropic.RateLimitError as problem:
        print("Bỏ cuộc sau", len(fake.requests), "lần gửi:", problem.status_code, problem.type)

with FakeClaude([error(400, "max_tokens: too large")]) as fake:
    try:
        client_for(fake).messages.create(**ASK)
    except anthropic.BadRequestError as problem:
        print("400 không thử lại,", len(fake.requests), "lần gửi, request_id:", problem.request_id)
