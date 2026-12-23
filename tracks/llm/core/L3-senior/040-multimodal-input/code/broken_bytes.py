import base64

import anthropic

from fake_claude import FakeClaude
from make_samples import receipt_png

with FakeClaude(["ok"]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", max_retries=0)
    data = base64.standard_b64encode(receipt_png())  # still bytes: .decode() is missing
    block = {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": data}}
    try:
        client.messages.create(model="claude-haiku-5-5", max_tokens=100, messages=[{"role": "user", "content": [block]}])
    except TypeError as error:
        raise SystemExit(f"TypeError: {error}")
