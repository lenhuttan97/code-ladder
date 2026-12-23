import anthropic

from agent import run_agent
from fake_claude import FakeClaude
from script import SUM_SHIPPING
from shop import FUNCTIONS, TOOLS

with FakeClaude(SUM_SHIPPING) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run = run_agent(client, "Các đơn đang giao của tôi tổng bao nhiêu tiền?", TOOLS, FUNCTIONS)

for step, name, tool_input, result in run.trace:
    print(f"bước {step}: {name}({tool_input}) -> {result}")
print("trạng thái:", run.status)
print("đáp:", run.text)
print("token đầu vào mỗi lượt (ước lượng):", run.usage)
