import anthropic

from fake_claude import FakeClaude
from history import FILES, read_doc


def research(client: anthropic.Anthropic, name: str) -> str:
    """Agent con: context riêng chỉ có một tài liệu, trả về đúng phần tóm tắt."""
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=200,
        messages=[{"role": "user", "content": f"Nêu một ý chính:\n<doc>{read_doc(name)}</doc>"}],
    )
    return "".join(b.text for b in response.content if b.type == "text")


if __name__ == "__main__":
    facts = ["Hoàn tiền trong 5 ngày làm việc.", "Giao 2 đến 5 ngày.", "Đồ điện bảo hành 12 tháng."]
    with FakeClaude(facts + ["Khách được hoàn tiền trong 5 ngày và bảo hành 12 tháng."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        notes = [research(client, name) for name in FILES]
        client.messages.create(model="claude-sonnet-5-6", max_tokens=300, messages=[
            {"role": "user", "content": "Viết câu trả lời từ các ghi chú:\n" + "\n".join(notes)}])

    for number, request in enumerate(fake.requests, 1):
        print(f"request {number} ({request['body']['model']}): {len(str(request['body']['messages']))} ký tự")
