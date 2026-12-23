from answers import cheapest_pattern, evaluate_and_improve, majority, route_by_rules
from fake_claude import FakeClaude
from llm import by_system, client_for
from patterns import CHECKS, chain, orchestrate, parallel_checks, route, vote


def run(replies, function, *args):
    with FakeClaude(replies) as fake:
        return function(client_for(fake), *args), len(fake.requests)


def test_chain_gate_stops_early():
    assert run(["không mã"], chain, "x") == (None, 1)


def test_route_unknown_label_goes_to_human():
    assert run(["hmm"], route, "x") == ("chuyển nhân viên", 1)


def test_parallel_checks_reports_anything_not_no():
    reply = by_system({CHECKS["privacy"]: "Không rõ", CHECKS["promise"]: "no"})
    assert run([reply] * 2, parallel_checks, "x") == (["privacy"], 2)


def test_vote_needs_majority():
    assert run(["yes", "no", "no"], vote, "x")[0] is False


def test_orchestrator_is_capped():
    plan = '["a","b","c","d","e","f"]'
    reply = by_system({"Chia việc thành danh sách JSON các chuỗi.": plan,
                       "Làm đúng một việc được giao.": "r",
                       "Gộp các kết quả thành một câu trả lời.": "g"})
    assert run([reply] * 8, orchestrate, "x", 2) == ("g", 4)


def test_you_do():
    assert [route_by_rules(m) for m in ["Đổi size", "Phí ship?", "Chào"]] == ["return", "shipping", "other"]
    assert majority(["yes", " YES", "no"]) and not majority(["yes", "no"])
    assert run(["v1", "thiếu giá", "v2", "ok"], evaluate_and_improve, "t") == (("v2", 2), 4)
    assert run(["v1", "a", "v2", "b", "v3"], evaluate_and_improve, "t", 2) == (("v3", 2), 5)
    assert cheapest_pattern(False, True, True) == "agent" and cheapest_pattern(True, False, False) == "chaining"
