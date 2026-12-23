import json

import anthropic

from fake_claude import FakeClaude
from make_samples import receipt_png
from receipt import problems, read_receipt

GOOD = {
    "shop": "MINI MART",
    "items": [
        {"name": "BREAD", "quantity": 2, "amount": 30000},
        {"name": "MILK", "quantity": 1, "amount": 25000},
        {"name": "APPLE", "quantity": 3, "amount": 45000},
    ],
    "total": 100000,
}
# scripted mistake: one digit of the milk line read wrongly
MISREAD = json.loads(json.dumps(GOOD).replace("25000", "28000"))

with FakeClaude([json.dumps(GOOD), json.dumps(MISREAD)]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    for name in ("first", "second"):
        receipt = read_receipt(client, receipt_png())
        found = problems(receipt)
        print(f"{name}: total {receipt.total}, {'accept' if not found else 'review: ' + '; '.join(found)}")
    content = fake.requests[0]["body"]["messages"][0]["content"]
    print("content order:", [block["type"] for block in content])
