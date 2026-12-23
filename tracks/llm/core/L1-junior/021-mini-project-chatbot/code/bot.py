from pathlib import Path

import anthropic

# USD cho một triệu token (vào, ra), trang giá chính thức, xem ngày 2026-12-23.
PRICES = {"claude-sonnet-5-6": (2.00, 10.00), "claude-haiku-5-5": (0.10, 0.50)}
SYSTEM = (Path(__file__).parent / "prompts" / "system_v1.txt").read_text(encoding="utf-8")


class BudgetExceeded(RuntimeError):
    pass


def cost(model: str, input_tokens: int, output_tokens: int) -> float:
    input_price, output_price = PRICES[model]
    return (input_tokens * input_price + output_tokens * output_price) / 1_000_000


class Chatbot:
    def __init__(self, client: anthropic.Anthropic, budget_usd: float,
                 model: str = "claude-sonnet-5-6", max_tokens: int = 500, keep_turns: int = 5):
        self.client, self.model, self.max_tokens = client, model, max_tokens
        self.budget, self.spent = budget_usd, 0.0
        self.keep_turns = keep_turns
        self.history = []

    def ask(self, question: str, on_chunk=lambda chunk: None) -> str:
        messages = self.history + [{"role": "user", "content": question}]
        self._check_budget(messages)
        with self.client.messages.stream(model=self.model, max_tokens=self.max_tokens,
                                         system=SYSTEM, messages=messages) as stream:
            for chunk in stream.text_stream:
                on_chunk(chunk)
            final = stream.get_final_message()
        self.spent += cost(self.model, final.usage.input_tokens, final.usage.output_tokens)
        answer = "".join(block.text for block in final.content if block.type == "text")
        # Chỉ ghi lịch sử khi đã trả lời xong; lỗi ở trên thì lịch sử giữ nguyên.
        messages.append({"role": "assistant", "content": answer})
        self.history = messages[-2 * self.keep_turns:]
        return answer

    def _check_budget(self, messages: list) -> None:
        count = self.client.messages.count_tokens(model=self.model, system=SYSTEM, messages=messages)
        worst = cost(self.model, count.input_tokens, self.max_tokens)  # giả sử viết hết max_tokens
        if self.spent + worst > self.budget:
            raise BudgetExceeded(f"đã dùng {self.spent:.4f} USD, câu này có thể tốn thêm {worst:.4f} USD")
