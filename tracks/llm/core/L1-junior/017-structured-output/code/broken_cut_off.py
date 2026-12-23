import sys

import anthropic

from extract import MESSAGE, MODEL
from fake_claude import FakeClaude, message, text
from schema import Ticket

sys.tracebacklimit = 0

cut = message(text('{"category": "shipp'), stop_reason="max_tokens")
with FakeClaude([cut]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    client.messages.parse(model=MODEL, max_tokens=8, output_format=Ticket,
                          messages=[{"role": "user", "content": MESSAGE}])
