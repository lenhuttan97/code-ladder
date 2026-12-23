import base64

import anthropic
import pytest

from blocks import image_block, media_type, png_size, visual_tokens
from fake_claude import FakeClaude, message, text
from make_samples import invoice_pdf, receipt_png
from receipt import Receipt, problems, read_receipt
from solutions import encoded_size, fits, route


def receipt(total=100, amount=100, quantity=1):
    return Receipt(shop=None, total=total, items=[{"name": "A", "quantity": quantity, "amount": amount}])


def test_png_and_block():
    image = receipt_png()
    assert media_type(image) == "image/png"
    assert png_size(image) == (360, 318)
    assert base64.standard_b64decode(image_block(image)["source"]["data"]) == image


def test_unknown_type_is_rejected():
    with pytest.raises(ValueError):
        media_type(invoice_pdf())


def test_pdf_offsets_point_at_the_objects():
    pdf = invoice_pdf()
    offsets = [int(line.split()[0]) for line in pdf.split(b"xref\n")[1].split(b"\n")[2:7]]
    assert [pdf[o:].split()[0] for o in offsets] == [b"1", b"2", b"3", b"4", b"5"]


def test_tokens_match_the_documented_table():
    assert [visual_tokens(*s) for s in ((200, 200), (1000, 1000), (1092, 1092))] == [64, 1296, 1521]


def test_problems():
    assert problems(receipt()) == []
    assert problems(receipt(total=None)) == ["total not read"]
    assert problems(receipt(amount=None)) == ["an amount was not read"]
    assert "add up to 90" in problems(receipt(amount=90))[0]
    assert problems(receipt(quantity=0)) == ["quantity must be positive"]


def test_cut_off_answer_is_not_used():
    with FakeClaude([message(text('{"shop": null, "items": [], "total": null}'), stop_reason="max_tokens")]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        with pytest.raises(RuntimeError):
            read_receipt(client, receipt_png())


def test_solutions():
    assert fits(1000, 1000, "standard") and not fits(1920, 1080, "standard") and fits(1920, 1080, "high")
    assert encoded_size(8_000_000) == len(base64.standard_b64encode(bytes(8_000_000)))
    assert route(receipt()) == "auto"
    assert route(receipt(total=2_000_000, amount=2_000_000)) == "review"
    assert route(receipt(amount=1)) == "review"
