import sys

import anthropic

from agent import run_agent
from fake_claude import FakeClaude, message, tool_use
from shop import TOOLS

sys.tracebacklimit = 0


def get_order(order_id):
    raise ConnectionError("database is down")


with FakeClaude([message(tool_use("get_order", {"order_id": "A100"}))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run_agent(client, "Đơn A100?", TOOLS, {"get_order": get_order})
