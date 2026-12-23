"""Chatbot dòng lệnh. `python3 cli.py` dùng server giả; `python3 cli.py --real` gọi API thật (tốn tiền)."""
import sys

import anthropic

from bot import BudgetExceeded, Chatbot
from fake_claude import FakeClaude


def chat(bot: Chatbot, lines, out=print) -> None:
    for line in lines:
        question = line.strip()
        if not question:
            continue
        if question == "/quit":
            break
        if question == "/cost":
            out(f"Đã dùng {bot.spent:.4f} / {bot.budget:.4f} USD")
            continue
        out(f"Bạn: {question}")
        try:
            out("Bot: ", end="")
            bot.ask(question, on_chunk=lambda chunk: out(chunk, end="", flush=True))
            out("")
        except BudgetExceeded as problem:
            out(f"(dừng: {problem})")
            break
        except anthropic.APIError as problem:
            out(f"(lỗi API, thử lại sau: {type(problem).__name__})")


def main(argv: list) -> None:
    if "--real" in argv:
        chat(Chatbot(anthropic.Anthropic(), budget_usd=0.05), sys.stdin)
        return
    replies = ["Cửa hàng mở từ 8 giờ tới 21 giờ.", "Bạn được đổi trong 7 ngày, nhớ mang hóa đơn."]
    with FakeClaude(replies) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        chat(Chatbot(client, budget_usd=0.02), ["Mấy giờ mở cửa?", "Đổi hàng thế nào?", "/cost"])


if __name__ == "__main__":
    main(sys.argv[1:])
