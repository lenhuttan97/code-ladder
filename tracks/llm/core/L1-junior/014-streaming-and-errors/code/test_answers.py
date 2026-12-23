import anthropic
import pytest

from answers import is_retryable, stream_text, stream_with_retry
from client import ASK, client_for
from fake_claude import FakeClaude, error, message, text
from handle import ask

broken = message(text("Nửa câu trả lời"), break_stream=True)


def test_is_retryable():
    assert [s for s in (400, 401, 404, 408, 409, 429, 500, 529) if is_retryable(s)] == [408, 409, 429, 500, 529]


def test_stream_text_delivers_every_chunk():
    seen = []
    with FakeClaude(["một câu trả lời đủ dài"]) as fake:
        result = stream_text(client_for(fake), seen.append, **ASK)
    assert result == "".join(seen) == "một câu trả lời đủ dài" and len(seen) > 1


def test_stream_with_retry_drops_partial_text():
    with FakeClaude([broken, "Câu đầy đủ."]) as fake:
        assert stream_with_retry(client_for(fake), **ASK) == "Câu đầy đủ."
    assert len(fake.requests) == 2


def test_stream_with_retry_is_bounded():
    with FakeClaude([broken] * 3) as fake:
        with pytest.raises(anthropic.APIStatusError):
            stream_with_retry(client_for(fake), attempts=3, **ASK)
    assert len(fake.requests) == 3


def test_ask_does_not_swallow_bad_request():
    with FakeClaude([error(400)]) as fake:
        with pytest.raises(anthropic.BadRequestError):
            ask(client_for(fake))
