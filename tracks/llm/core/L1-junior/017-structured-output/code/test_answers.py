import json

import anthropic
import pytest

from answers import Contact, object_schema, order_id_is_grounded, parse_ticket
from extract import extract
from fake_claude import FakeClaude, message, text
from repair import extract_with_repair
from schema import Ticket

OK = '{"category": "return", "priority": 2, "order_id": null}'


def client_for(fake):
    return anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")


def test_extract_checks_stop_reason():
    with FakeClaude([message(text(OK), stop_reason="refusal")]) as fake:
        with pytest.raises(RuntimeError, match="refusal"):
            extract(client_for(fake), "x")


def test_repair_sends_the_error_back_and_stops():
    with FakeClaude(['{"priority": 0}'] * 3) as fake:
        assert extract_with_repair(client_for(fake), "x", attempts=3) is None
        assert len(fake.requests) == 3
    assert [m["role"] for m in fake.requests[1]["body"]["messages"]] == ["user", "assistant", "user"]


def test_parse_ticket():
    assert parse_ticket("end_turn", OK).category == "return"
    assert parse_ticket("max_tokens", OK) is None
    assert parse_ticket("end_turn", '{"category": "x"}') is None


def test_order_id_is_grounded():
    ticket = Ticket(category="other", priority=1, order_id="DH-1")
    assert order_id_is_grounded(ticket, "mã DH-1") and not order_id_is_grounded(ticket, "không mã")


def test_contact_and_schema():
    assert Contact(name="An", phone=None).phone is None
    schema = json.loads(object_schema({"name": "string", "age": "integer"}))
    assert schema["required"] == ["name", "age"] and schema["additionalProperties"] is False
