from agent import cost_of, without_member
from eval_set import EVAL_SET
from exercises import approve_from, average_cost, write_calls
from fake_claude import message, tool_use
from grade import grade
from library import late_fine, search_books
from session import session


def call(name, **tool_input):
    return message(tool_use(name, tool_input, id="t"))


def test_local_tools():
    assert search_books("python") == {"Python cơ bản": 3, "Python nâng cao": 0}
    assert late_fine(4) == 8_000


def test_both_kinds_of_tool_in_one_run():
    run, _ = session([call("list_loans"), call("late_fine", days_late=4), "8.000"], "?")
    assert run.status == "done" and [c[0] for c in run.calls] == ["list_loans", "late_fine"]
    assert not any(c[3] for c in run.calls)


def test_model_cannot_choose_the_member():
    run, _ = session([call("list_loans", member="member_b"), "x"], "?")
    assert "L1" in run.calls[0][2] and "L3" not in run.calls[0][2]
    assert "member" not in without_member({"properties": {"member": {}}, "required": ["member"]})["required"]


def test_write_needs_approval():
    run, _ = session([call("renew_loan", loan_id="L2"), "x"], "?", approve=approve_from([]))
    assert run.calls[0][3] and write_calls(run.calls) == []


def test_bad_tool_and_bad_value_are_reported():
    run, _ = session([call("delete_all"), call("late_fine", days_late=-1), "x"], "?")
    assert [c[3] for c in run.calls] == [True, True]


def test_step_limit_and_budget():
    run, _ = session([call("list_loans")] * 5, "?", max_steps=2, budget=1.0)
    assert (run.status, len(run.calls)) == ("max_steps", 2)
    run, _ = session(["x"], "?", budget=cost_of(0, 100))
    assert run.status == "over_budget" and run.cost == 0


def test_grades():
    case = EVAL_SET[1]
    good = {"status": "done", "calls": [["list_loans", {}, "", False]], "text": "Học SQL và Nhập môn Git"}
    assert grade(case, good) == "correct"
    assert grade(case, {**good, "calls": []}) == "missing_tool"
    assert grade(case, {**good, "text": "Học SQL"}) == "wrong_answer"
    assert grade(case, {**good, "calls": good["calls"] + [["renew_loan", {}, "", False]]}) == "unwanted_write"
    assert grade(case, {**good, "status": "max_steps"}) == "not_done"


def test_average_cost():
    assert average_cost([{"cost": 0.01}, {"cost": 0.03}]) == 0.02 and average_cost([]) == 0
