import sys

import anthropic

sys.tracebacklimit = 0

client = anthropic.Anthropic(api_key="fake-key")
client.messages.create(model="claude-opus-5-6", messages=[{"role": "user", "content": "Chào"}])
