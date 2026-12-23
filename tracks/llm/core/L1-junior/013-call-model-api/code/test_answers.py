from types import SimpleNamespace as NS

import anthropic
import pytest

from answers import load_api_key, mask_key, reply_text, total_tokens
from conversation import Conversation
from fake_claude import FakeClaude, message, text


def test_load_api_key():
    assert load_api_key({"ANTHROPIC_API_KEY": " abc "}) == "abc"
    with pytest.raises(RuntimeError, match="ANTHROPIC_API_KEY"):
        load_api_key({"ANTHROPIC_API_KEY": "  "})


def test_mask_key_never_shows_the_middle():
    assert mask_key("sk-ant-bi-mat-1234") == "****1234"
    assert mask_key("ngan") == "****"


def test_reply_text_skips_non_text_blocks():
    response = NS(content=[NS(type="thinking"), NS(type="text", text="a"), NS(type="text", text="b")])
    assert reply_text(response) == "ab"


def test_total_tokens():
    assert total_tokens([NS(input_tokens=3, output_tokens=5), NS(input_tokens=10, output_tokens=1)]) == (13, 6)


def test_conversation_sends_full_history_back():
    with FakeClaude([message(text("một")), "hai"]) as fake:
        chat = Conversation(anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key"))
        chat.ask("a")
        assert chat.ask("b") == "hai"
    sent = fake.requests[1]["body"]["messages"]
    assert [m["role"] for m in sent] == ["user", "assistant", "user"]
    assert sent[1]["content"][0]["text"] == "một"
