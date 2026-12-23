"""A workflow: the code, not the model, decides what happens next."""
import anthropic

from agent import MODEL
from fake_claude import FakeClaude

PROMPTS = {
    "order": "Trả lời câu hỏi về đơn hàng, ngắn gọn.",
    "other": "Lịch sự báo rằng bạn chỉ trả lời về đơn hàng.",
}


def ask(client, system, text):
    response = client.messages.create(
        model=MODEL, max_tokens=300, system=system, messages=[{"role": "user", "content": text}]
    )
    return "".join(b.text for b in response.content if b.type == "text")


def route(client, question):
    label = ask(client, "Phân loại câu hỏi. Chỉ trả một từ: order hoặc other.", question).strip()
    label = label if label in PROMPTS else "other"  # the gate: code checks before going on
    return label, ask(client, PROMPTS[label], question)


if __name__ == "__main__":
    replies = ["order", "Đơn A100 đang giao.", "Chuyện thời tiết?", "Mình chỉ trả lời về đơn hàng."]
    with FakeClaude(replies) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        for question in ["Đơn A100 sao rồi?", "Mai có mưa không?"]:
            print(question, "->", route(client, question))
        print("số lượt gọi:", len(fake.requests))
