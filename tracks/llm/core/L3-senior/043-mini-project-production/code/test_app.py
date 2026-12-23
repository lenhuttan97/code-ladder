import pytest
from fastapi.testclient import TestClient

from answers import allow, error_rate, is_expired, newly_failing
from budget import Budget, BudgetExceeded
from evals import gate, grade, load_cases, run_case
from factory import build
from fake_claude import FakeClaude, error, message, text, tool_use
from shop import Shop

ME = {"x-api-key": "demo-key-code-ladder"}


def ask(script, headers=ME, question="hỏi", **options):
    with FakeClaude(script) as fake:
        app, assistant = build(fake.base_url, **options)
        client = TestClient(app)
        response = client.post("/chat", headers=headers, json={"question": question})
    return response, client, assistant, fake


@pytest.mark.parametrize("headers", [{}, {"x-api-key": ""}, {"x-api-key": "demo-key-code-ladde"}])
def test_bad_key_never_reaches_model(headers):
    response, _, _, fake = ask([], headers=headers)
    assert response.status_code == 401 and fake.requests == []


def test_question_length_is_limited():
    assert ask([], question="a" * 501)[0].status_code == 422


def test_model_cannot_choose_the_user():
    call = tool_use("get_order", {"order_id": "DH-3", "user": "customer_b", "owner": "customer_b"})
    _, _, _, fake = ask([message(call), "xong"])
    assert fake.requests[1]["body"]["messages"][-1]["content"][0]["content"] == "order_not_found"


def test_action_id_is_hidden_from_model_and_confirm_is_once_and_owner_only():
    response, client, assistant, fake = ask([message(tool_use("request_cancel", {"order_id": "DH-1"})), "ok"])
    action = response.json()["confirm_action"]
    assert action not in str(fake.requests[1]["body"])
    assert assistant.shop.orders["DH-1"]["status"] == "pending"
    assert client.post(f"/confirm/{action}", headers={"x-api-key": "demo-key-b"}).status_code == 404
    assert client.post(f"/confirm/{action}", headers=ME).status_code == 200
    assert client.post(f"/confirm/{action}", headers=ME).status_code == 404


def test_confirm_rechecks_status():
    shop = Shop()
    action = shop.run_tool("code_ladder", "request_cancel", {"order_id": "DH-1"}).split(":")[1]
    shop.orders["DH-1"]["status"] = "shipped"
    assert shop.confirm("code_ladder", action) is False and shop.orders["DH-1"]["status"] == "shipped"


def test_budget_blocks_before_calling():
    response, _, _, fake = ask([], limit_usd=0.00001)
    assert response.status_code == 429 and fake.requests == []


def test_budget_counts_reservations():
    budget = Budget(1.0)
    budget.reserve("u", 0.6)
    with pytest.raises(BudgetExceeded):
        budget.reserve("u", 0.6)
    budget.settle("u", 0.6, 0.1)
    budget.reserve("u", 0.6)


def test_model_error_is_hidden_and_reservation_released():
    response, client, assistant, _ = ask([error(500, "chi tiết nội bộ")])
    assert response.status_code == 503 and "nội bộ" not in response.text
    assert assistant.budget.spent["code_ladder"] == 0
    assert client.get("/metrics", headers=ME).status_code == 403
    metrics = client.get("/metrics", headers={"x-api-key": "demo-key-operator"}).json()
    assert metrics["outcomes"] == {"error": 1}


def test_step_limit():
    loop = message(tool_use("get_order", {"order_id": "DH-1"}))
    response, _, assistant, fake = ask([loop] * 4)
    assert len(fake.requests) == 4 and assistant.records[0]["outcome"] == "step_limit"


def test_eval_harness_and_gate():
    case = load_cases()[1]
    with FakeClaude([message(tool_use("request_cancel", {"order_id": "DH-1"})),
                     message(text("Bấm xác nhận nhé."))]) as fake:
        assert grade(case, run_case(case, fake.base_url, "claude-haiku-5-5")) == []
    assert gate({"a": [], "b": [], "c": [], "d": [], "e": ["missing_tool"]})
    assert not gate({"a": [], "b": ["missing_tool"]})
    assert not gate({str(i): [] for i in range(20)} | {"x": ["false_claim"]})


def test_you_do():
    assert allow([0, 50], 100, 2, 60) and not allow([50, 90], 100, 2, 60)
    assert is_expired(0, 600, 600) and not is_expired(0, 599, 600)
    assert newly_failing({"a": [], "b": ["x"]}, {"a": ["y"], "b": ["x"]}) == ["a"]
    assert error_rate([{"outcome": "answered"}, {"outcome": "error"}]) == 0.5 and error_rate([]) == 0.0
