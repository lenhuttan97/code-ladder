import time

import anthropic

from budget import Budget, usd, worst_case
from shop import TOOLS, Shop

SYSTEM = ("Bạn là trợ lý đơn hàng. Chỉ trả lời dựa trên kết quả công cụ. Muốn hủy đơn thì gọi request_cancel "
          "và nhắc khách bấm xác nhận. Trả lời tiếng Việt, ngắn gọn.")
MAX_STEPS = 4


class Assistant:
    def __init__(self, client: anthropic.Anthropic, shop: Shop, budget: Budget, model: str):
        self.client, self.shop, self.budget, self.model = client, shop, budget, model
        self.records = []  # một bản ghi mỗi request, không có nội dung khách gõ

    def answer(self, user: str, question: str) -> dict:
        record = {"user": user, "outcome": "error", "tools": [], "cost_usd": 0.0}
        start = time.monotonic()
        try:
            result = self._loop(user, question, record)
            record["outcome"] = result.pop("outcome")
            return result
        finally:
            record["seconds"] = time.monotonic() - start
            self.records.append(record)

    def _loop(self, user: str, question: str, record: dict) -> dict:
        messages = [{"role": "user", "content": question}]
        action_id = None
        for _ in range(MAX_STEPS):
            response = self._call(user, record, messages)
            if response.stop_reason != "tool_use":
                text = "".join(block.text for block in response.content if block.type == "text")
                outcome = "answered" if response.stop_reason == "end_turn" else response.stop_reason
                return {"answer": text, "confirm_action": action_id, "outcome": outcome}
            results = []
            for block in response.content:
                if block.type != "tool_use":
                    continue
                result = self.shop.run_tool(user, block.name, block.input)
                if result.startswith("confirmation_required:"):
                    action_id = result.split(":", 1)[1]
                    result = "confirmation_required"  # mô hình không cần biết mã xác nhận
                record["tools"].append(block.name)
                results.append({"type": "tool_result", "tool_use_id": block.id, "content": result})
            messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
        return {"answer": "Mình chưa xử lý được, đã chuyển cho nhân viên.", "confirm_action": action_id,
                "outcome": "step_limit"}

    def _call(self, user: str, record: dict, messages: list):
        request = {"model": self.model, "max_tokens": 500, "system": SYSTEM, "tools": TOOLS, "messages": messages}
        reserved = worst_case(request)
        self.budget.reserve(user, reserved)
        actual = 0.0
        try:
            response = self.client.messages.create(**request)
            actual = usd(response.usage.input_tokens, response.usage.output_tokens)
            record["cost_usd"] += actual
            return response
        finally:
            self.budget.settle(user, reserved, actual)
