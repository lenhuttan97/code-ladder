import copy
from types import SimpleNamespace as Call

import anthropic
import pytest

from assistant import answer
from exercises import cancel_order, missing_fields, results_match
from fake_claude import FakeClaude, message, tool_use
from tools import ORDERS, TOOLS, run_tool


def run(name, tool_input, user="code_ladder"):
    return run_tool(Call(id="t", name=name, input=tool_input), user)


def test_own_order_is_returned():
    assert '"status": "shipping"' in run("get_order", {"order_id": "A100"})["content"]


def test_another_users_order_looks_missing():
    assert run("get_order", {"order_id": "B200"}) == {
        "type": "tool_result", "tool_use_id": "t", "content": "Không tìm thấy đơn B200.", "is_error": True}


@pytest.mark.parametrize("name, tool_input", [
    ("nope", {}), ("get_order", {}), ("get_order", {"order_id": "A100", "x": 1}), ("shipping_fee", {"area": "x", "total": 1}),
])
def test_bad_calls_become_error_results(name, tool_input):
    assert run(name, tool_input)["is_error"]


def test_free_shipping_threshold():
    assert '"fee": 0' in run("shipping_fee", {"area": "inner_city", "total": 300_000})["content"]


def test_answer_without_tools_uses_one_request():
    with FakeClaude(["Chào bạn."]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        assert answer(client, "Chào", "code_ladder") == "Chào bạn."
        assert len(fake.requests) == 1


def test_every_tool_call_gets_a_result_in_one_message():
    calls = [tool_use("get_order", {"order_id": "A100"}, id="a"), tool_use("get_order", {"order_id": "B200"}, id="b")]
    with FakeClaude([message(*calls), "xong"]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        answer(client, "?", "code_ladder")
        messages = fake.requests[1]["body"]["messages"]
    assert results_match(messages[-2]["content"], messages[-1]["content"])


def test_missing_fields():
    assert missing_fields(TOOLS[1], {"area": "province"}) == ["total"]


def test_results_match_rejects_text_first_or_a_missing_id():
    asked = [{"type": "tool_use", "id": "a"}]
    result = {"type": "tool_result", "tool_use_id": "a"}
    assert results_match(asked, [result, {"type": "text", "text": "x"}])
    assert not results_match(asked, [{"type": "text", "text": "x"}, result])
    assert not results_match(asked, [])


def test_cancel_order():
    orders = copy.deepcopy(ORDERS)
    assert cancel_order("customer_b", orders, "B200") == "cancelled"
    with pytest.raises(LookupError):
        cancel_order("code_ladder", orders, "B200")
    with pytest.raises(ValueError):
        cancel_order("code_ladder", orders, "A100")
