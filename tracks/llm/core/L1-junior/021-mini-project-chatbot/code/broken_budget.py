import sys

import anthropic

from bot import Chatbot
from fake_claude import FakeClaude

sys.tracebacklimit = 0

with FakeClaude(["x"]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    Chatbot(client, budget_usd=0.001).ask("Chào")
