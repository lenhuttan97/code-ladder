# module: the expected shape of a receipt, the request, and checks done by code
import anthropic
from pydantic import BaseModel

from blocks import image_block

MODEL = "claude-haiku-5-5"
PROMPT = "Đọc hóa đơn trong ảnh. Chỉ ghi những gì nhìn thấy; chỗ không đọc được thì để null."


class Item(BaseModel):
    name: str
    quantity: int
    amount: int | None  # line total as printed, in VND


class Receipt(BaseModel):
    shop: str | None
    items: list[Item]
    total: int | None


def read_receipt(client: anthropic.Anthropic, image: bytes) -> Receipt:
    response = client.messages.parse(
        model=MODEL,
        max_tokens=1000,
        messages=[{"role": "user", "content": [image_block(image), {"type": "text", "text": PROMPT}]}],
        output_format=Receipt,
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"unusable answer: {response.stop_reason}")
    return response.parsed_output


def problems(receipt: Receipt) -> list[str]:
    """Reasons to send this receipt to a person. An empty list does not prove it is right."""
    found = []
    if not receipt.items:
        found.append("no items")
    if receipt.total is None:
        found.append("total not read")
    if any(item.amount is None for item in receipt.items):
        found.append("an amount was not read")
    elif receipt.total is not None:
        added = sum(item.amount for item in receipt.items)
        if added != receipt.total:
            found.append(f"items add up to {added}, total says {receipt.total}")
    if any(item.quantity <= 0 for item in receipt.items):
        found.append("quantity must be positive")
    return found
