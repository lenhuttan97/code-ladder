import anthropic

from agent import run_agent
from fake_claude import FakeClaude, message, tool_use
from script import get
from shop import FUNCTIONS, TOOLS

stuck = [message(get("Z9"))] * 10
wandering = [message(tool_use("get_order", {"order_id": f"X{i}"}, id=f"t{i}")) for i in range(10)]

for label, replies in [("hỏi mãi một đơn", stuck), ("hỏi lan man", wandering)]:
    with FakeClaude(list(replies)) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        run = run_agent(client, "Đơn Z9 đâu?", TOOLS, FUNCTIONS)
    print(f"{label}: {run.status}, {len(run.usage)} lượt gọi mô hình, {len(run.trace)} lần chạy công cụ")
    print("   kết quả đầu:", run.trace[0][3])
