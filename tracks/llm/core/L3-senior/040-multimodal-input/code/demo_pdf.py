import anthropic

from blocks import pdf_block
from fake_claude import FakeClaude, message, text
from make_samples import invoice_pdf

with FakeClaude([message(text("Tổng cộng: "), text("100000"))]) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=300,
        messages=[{"role": "user", "content": [pdf_block(invoice_pdf()), {"type": "text", "text": "Tổng cộng bao nhiêu?"}]}],
    )
    print("".join(block.text for block in response.content if block.type == "text"))
    sent = fake.requests[0]["body"]["messages"][0]["content"][0]
    print("sent:", sent["type"], sent["source"]["media_type"])
