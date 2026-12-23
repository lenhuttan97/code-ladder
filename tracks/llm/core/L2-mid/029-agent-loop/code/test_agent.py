import anthropic
import pytest

from agent import run_agent
from exercises import calls_per_tool, failed_calls, over_budget
from fake_claude import FakeClaude, message, text, tool_use
from script import SUM_SHIPPING, get
from shop import FUNCTIONS, TOOLS
from workflow import route


def run(replies, **limits):
    with FakeClaude(list(replies)) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        return run_agent(client, "?", TOOLS, FUNCTIONS, **limits), fake.requests


def test_runs_until_end_turn():
    result, requests = run(SUM_SHIPPING)
    assert (result.status, len(requests), len(result.trace)) == ("done", 3, 4)
    assert requests[-1]["body"]["messages"][-1]["content"][2]["tool_use_id"] == "toolu_A102"


def test_step_limit():
    replies = [message(get(f"X{i}")) for i in range(9)]
    result, requests = run(replies, max_steps=3)
    assert (result.status, len(requests)) == ("max_steps", 3)


def test_identical_calls_stop_early():
    result, requests = run([message(get("A100"))] * 9)
    assert (result.status, len(requests), len(result.trace)) == ("repeated_call", 3, 2)


@pytest.mark.parametrize("reason", ["max_tokens", "refusal"])
def test_other_stop_reasons_are_not_done(reason):
    result, _ = run([message(text("nửa câu"), stop_reason=reason)])
    assert result.status == reason


def test_unknown_tool_and_missing_order_are_reported_not_raised():
    result, _ = run([message(tool_use("drop", {}, id="a"), get("Z9")), "xong"])
    assert result.status == "done"
    assert [name for name, _ in failed_calls(result.trace)] == ["drop", "get_order"]


def test_route_falls_back_to_other():
    with FakeClaude(["???", "xin lỗi"]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        assert route(client, "?") == ("other", "xin lỗi")


def test_trace_helpers():
    result, _ = run(SUM_SHIPPING)
    assert calls_per_tool(result.trace) == {"list_orders": 1, "get_order": 3}
    assert over_budget([100, 200, 300], 250) == 2
    assert over_budget([100], 100) is None
