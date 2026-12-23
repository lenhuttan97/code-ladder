import anthropic
import pytest

from fake_claude import FakeClaude, error, message, text, tool_use

ASK = {"model": "claude-opus-5-6", "max_tokens": 100, "messages": [{"role": "user", "content": "Chào"}]}


def client_for(fake, **options):
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", **options)


def test_replies_in_order_and_records_requests():
    with FakeClaude(["một", message(text("hai"), usage={"cache_read_input_tokens": 7})]) as fake:
        client = client_for(fake)
        first, second = client.messages.create(**ASK), client.messages.create(**ASK)
    assert [first.content[0].text, second.content[0].text] == ["một", "hai"]
    assert second.usage.cache_read_input_tokens == 7 and first.usage.input_tokens > 0
    assert first._request_id == "req_fake_1"
    assert fake.requests[0]["body"]["messages"] == ASK["messages"]


def test_stream_text_and_tool_use():
    reply = message(text("Để mình xem thời tiết."), tool_use("get_weather", {"city": "Đà Nẵng"}))
    with FakeClaude([reply]) as fake:
        with client_for(fake).messages.stream(**ASK) as stream:
            chunks = list(stream.text_stream)
            final = stream.get_final_message()
    assert len(chunks) > 1 and "".join(chunks) == "Để mình xem thời tiết."
    assert final.content[1].input == {"city": "Đà Nẵng"}
    assert final.stop_reason == "tool_use" and final.usage.output_tokens > 1


@pytest.mark.parametrize("status,cls", [(429, anthropic.RateLimitError), (529, anthropic.OverloadedError)])
def test_retries_then_raises(status, cls):
    with FakeClaude([error(status, retry_after=1)] * 2) as fake:
        with pytest.raises(cls):
            client_for(fake, max_retries=1).messages.create(**ASK)
    assert len(fake.requests) == 2


def test_retry_succeeds_and_400_is_not_retried():
    with FakeClaude([error(429, retry_after=1), "được", error(400)]) as fake:
        client = client_for(fake)
        assert client.messages.create(**ASK).content[0].text == "được"
        with pytest.raises(anthropic.BadRequestError):
            client.messages.create(**ASK)
    assert len(fake.requests) == 3


def test_broken_stream_and_timeout():
    with FakeClaude([message(text("dở dang"), break_stream=True), message(text("chậm"), delay=1)]) as fake:
        client = client_for(fake, max_retries=0)
        with pytest.raises(anthropic.APIStatusError):
            with client.messages.stream(**ASK) as stream:
                stream.get_final_message()
        with pytest.raises(anthropic.APITimeoutError):
            client.with_options(timeout=0.2).messages.create(**ASK)


def test_count_tokens_and_empty_script():
    with FakeClaude() as fake:
        client = client_for(fake)
        assert client.messages.count_tokens(model=ASK["model"], messages=ASK["messages"]).input_tokens > 0
        with pytest.raises(anthropic.BadRequestError, match="no scripted reply"):
            client.messages.create(**ASK)


def test_sampling_parameters_rejected():
    with FakeClaude(["x"]) as fake:
        with pytest.raises(anthropic.BadRequestError, match="temperature"):
            client_for(fake).messages.create(**ASK, extra_body={"temperature": 0})
