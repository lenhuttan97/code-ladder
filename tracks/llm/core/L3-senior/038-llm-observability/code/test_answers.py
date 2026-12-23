import anthropic
import pytest

from analyze import cost, load, percentile, summarize
from answers import alerts, cost_by, review_queue, slowest
from fake_claude import FakeClaude, error
from telemetry import Tracer, redact, traced_chat

ASK = {"model": "claude-haiku-5-5", "max_tokens": 50, "messages": [{"role": "user", "content": "a@b.vn"}]}


def client_for(fake):
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", max_retries=0)


@pytest.mark.parametrize("text", ["0912345678", "0912 345 678", "+84 912.345.678"])
def test_redact_phone(text):
    assert redact(f"gọi {text} nhé") == "gọi [phone] nhé"


def test_redact_leaves_order_numbers_alone():
    assert redact("đơn 123456 và a.b+c@x.org.") == "đơn 123456 và [email]."


def test_content_is_not_recorded_by_default_and_errors_are_kept():
    tracer = Tracer()
    with FakeClaude(["ok", error(529, "bí mật a@b.vn")]) as fake:
        traced_chat(tracer, client_for(fake), **ASK)
        with pytest.raises(anthropic.APIError):
            traced_chat(tracer, client_for(fake), **ASK)
    assert "a@b.vn" not in str(tracer.spans)
    assert tracer.spans[1]["attributes"]["error.type"] == "OverloadedError"


def record(**changes):
    return {"id": 1, "model": "claude-haiku-5-5", "seconds": 1.0, "input_tokens": 1_000_000, "cache_read": 0,
            "output_tokens": 0, "error": False, "rating": None} | changes


def test_cost_uses_cache_price():
    assert cost(record()) == pytest.approx(0.10)
    assert cost(record(cache_read=1_000_000)) == pytest.approx(0.01)


def test_percentile_and_summary():
    assert percentile(list(range(1, 101)), 95) == 95 and percentile([5], 50) == 5
    result = summarize([record(), record(error=True), record(rating="down", seconds=3.0)])
    assert result["error_rate"] == 0.333 and result["thumbs_down_rate"] == 1.0 and result["p95_seconds"] == 3.0


def test_you_do():
    records = load("traffic.jsonl")
    assert set(cost_by(records, "model")) == {"claude-haiku-5-5", "claude-sonnet-5-6"}
    pair = [record(id=1), record(id=2, seconds=9.0, rating="down"), record(id=3, error=True)]
    assert slowest(pair, 1) == [2] and review_queue(pair) == [2, 3]
    assert alerts({"error_rate": 0.2, "p95_seconds": 1.0}, 0.05, 5) == ["error_rate"]
