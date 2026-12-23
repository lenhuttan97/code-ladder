import anthropic
from pydantic import ValidationError

from fake_claude import FakeClaude
from schema import Ticket

from extract import MESSAGE, MODEL


def extract_with_repair(client: anthropic.Anthropic, text: str, attempts: int = 2) -> Ticket | None:
    """Sai thì gửi lại lỗi cho mô hình, tối đa `attempts` lần; hết lượt trả None."""
    messages = [{"role": "user", "content": f"Đọc tin nhắn và tạo phiếu:\n{text}"}]
    for _ in range(attempts):
        response = client.messages.create(
            model=MODEL,
            max_tokens=500,
            messages=messages,
            output_config={"format": {"type": "json_schema",
                                      "schema": anthropic.transform_schema(Ticket)}},
        )
        if response.stop_reason != "end_turn":
            return None
        answer = "".join(b.text for b in response.content if b.type == "text")
        try:
            return Ticket.model_validate_json(answer)
        except ValidationError as problem:
            print("Sai:", problem.errors()[0]["loc"], problem.errors()[0]["msg"])
            messages += [
                {"role": "assistant", "content": response.content},
                {"role": "user", "content": f"JSON chưa đúng: {problem}. Trả lại JSON đã sửa."},
            ]
    return None


if __name__ == "__main__":
    bad = '{"category": "shipping", "priority": 9, "order_id": "DH-1042"}'
    good = bad.replace("9", "5")
    for replies in ([bad, good], [bad, bad]):
        with FakeClaude(list(replies)) as fake:
            client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
            print("Kết quả:", extract_with_repair(client, MESSAGE), f"({len(fake.requests)} request)")
