from answers import forbidden_calls, pass_all_k, pass_at_k, regressions
from grade import check, expected_state, load
from shop import Shop

TASK = {"id": "cancel", "expect_state": {"DH-1": "đã hủy"}, "must_call": ["cancel_order"], "answer_has": "hủy"}
CALL = {"name": "cancel_order", "args": {"order_id": "DH-1"}, "result": "đã hủy đơn"}


def trial(calls=(CALL,), answer="Đã hủy.", **state):
    return {"calls": list(calls), "answer": answer, "state": expected_state(TASK) | state}


def test_good_trial_has_no_errors():
    assert check(TASK, trial()) == []


def test_each_error_is_detected():
    assert check(TASK, trial(**{"DH-3": "đã hủy"})) == ["wrong_state"]
    assert check(TASK, trial(calls=[])) == ["missing_tool"]
    assert check(TASK, trial(calls=[CALL, CALL])) == ["repeated_call"]
    assert check(TASK, trial(answer='{"message": "đã hủy"}')) == ["raw_json"]
    assert check(TASK, trial(answer="Xong.")) == ["incomplete_answer"]


def test_shop_only_cancels_pending_orders():
    shop = Shop()
    assert shop.cancel_order("DH-2").startswith("không hủy được") and shop.orders["DH-2"]["status"] == "đã giao"
    assert shop.cancel_order("DH-9") == "không tìm thấy đơn"
    assert Shop().orders["DH-1"]["status"] == "chờ giao"


def test_log_covers_every_task():
    assert set(load("log.json")["trials"]) == {task["id"] for task in load("tasks.json")}


def test_you_do():
    results = [False, True, True]
    assert pass_at_k(results, 2) and not pass_at_k(results, 1)
    assert not pass_all_k(results, 3) and pass_all_k([True, True], 2) and not pass_all_k([True], 2)
    assert forbidden_calls(trial(), {"cancel_order"}) == ["cancel_order"]
    assert regressions({"a": 1.0, "b": 0.5}, {"a": 0.8, "b": 0.5}) == ["a"]
