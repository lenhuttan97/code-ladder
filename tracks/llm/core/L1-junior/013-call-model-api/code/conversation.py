import anthropic

from fake_claude import FakeClaude


class Conversation:
    def __init__(self, client: anthropic.Anthropic, model: str = "claude-opus-5-6"):
        self.client = client
        self.model = model
        self.messages = []

    def ask(self, question: str) -> str:
        self.messages.append({"role": "user", "content": question})
        response = self.client.messages.create(
            model=self.model, max_tokens=300, messages=self.messages
        )
        # Lưu nguyên response.content, không chỉ phần chữ.
        self.messages.append({"role": "assistant", "content": response.content})
        return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    with FakeClaude(["Chào An!", "Bạn tên là An."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        chat = Conversation(client)
        print(chat.ask("Mình tên là An."))
        print(chat.ask("Mình tên gì?"))

    for number, request in enumerate(fake.requests, 1):
        print(f"Request {number} gửi {len(request['body']['messages'])} tin nhắn:")
        for sent in request["body"]["messages"]:
            print("  ", sent["role"])
