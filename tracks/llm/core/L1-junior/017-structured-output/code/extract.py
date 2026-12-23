import json

import anthropic

from fake_claude import FakeClaude
from schema import Ticket

MODEL = "claude-haiku-5-5"
MESSAGE = "Đơn DH-1042 trễ 5 ngày rồi, mình cần gấp!"
REPLY = '{"category": "shipping", "priority": 4, "order_id": "DH-1042"}'


def extract(client: anthropic.Anthropic, text: str) -> Ticket:
    response = client.messages.parse(
        model=MODEL,
        max_tokens=500,
        messages=[{"role": "user", "content": f"Đọc tin nhắn và tạo phiếu:\n{text}"}],
        output_format=Ticket,
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"câu trả lời không dùng được: {response.stop_reason}")
    return response.parsed_output


if __name__ == "__main__":
    with FakeClaude([REPLY]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        ticket = extract(client, MESSAGE)

    print(ticket)
    print("Ưu tiên cao:", ticket.priority >= 4)
    schema = fake.requests[0]["body"]["output_config"]["format"]["schema"]
    print(json.dumps(schema["properties"]["priority"], ensure_ascii=False))
    print("bắt buộc:", schema["required"], "| additionalProperties:", schema["additionalProperties"])
