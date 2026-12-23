import json

import anthropic

from fake_claude import FakeClaude
from history import build_history

with FakeClaude(["Xong."]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    client.beta.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=500,
        messages=build_history(),
        tools=[{"name": "read_doc", "description": "Đọc một tài liệu chính sách",
                "input_schema": {"type": "object", "properties": {"name": {"type": "string"}},
                                 "required": ["name"]}}],
        betas=["context-management-2025-06-27"],
        context_management={"edits": [{"type": "clear_tool_uses_20250919",
                                       "trigger": {"type": "input_tokens", "value": 30000},
                                       "keep": {"type": "tool_uses", "value": 3}}]},
    )

request = fake.requests[0]
print("anthropic-beta:", request["headers"]["anthropic-beta"])
print(json.dumps(request["body"]["context_management"], ensure_ascii=False))
