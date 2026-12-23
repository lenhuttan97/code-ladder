import anthropic

from bot import Chatbot
from cli import chat
from fake_claude import FakeClaude, message, text

long_answer = message(text("Dạ có ạ."), usage={"input_tokens": 300, "output_tokens": 450})
with FakeClaude([long_answer] * 3) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    chat(Chatbot(client, budget_usd=0.012), ["Câu 1", "Câu 2", "Câu 3", "/cost"])
paid = [r for r in fake.requests if r["path"] == "/v1/messages"]
print("Số lần gọi mô hình:", len(paid))
