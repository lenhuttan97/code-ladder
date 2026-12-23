import anthropic
import pytest

from answers import must_pass_failures, pass_rate, remaining, reset
from bot import SYSTEM, BudgetExceeded, Chatbot, cost
from cli import chat
from evaluate import evaluate, grade, load_cases
from fake_claude import FakeClaude, error, message, text


def make_bot(fake, **options):
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key", max_retries=0)
    return Chatbot(client, **{"budget_usd": 1.0, **options})


def model_calls(fake):
    return [r["body"] for r in fake.requests if r["path"] == "/v1/messages"]


def test_streams_and_counts_cost():
    reply = message(text("Chào bạn nhé"), usage={"input_tokens": 1000, "output_tokens": 100})
    chunks = []
    with FakeClaude([reply]) as fake:
        bot = make_bot(fake)
        assert bot.ask("hi", chunks.append) == "Chào bạn nhé"
    assert "".join(chunks) == "Chào bạn nhé"
    assert bot.spent == pytest.approx(cost(bot.model, 1000, 100))
    assert model_calls(fake)[0]["system"] == SYSTEM and model_calls(fake)[0]["stream"]


def test_budget_blocks_before_calling():
    with FakeClaude(["x"]) as fake:
        bot = make_bot(fake, budget_usd=0.001)
        with pytest.raises(BudgetExceeded):
            bot.ask("hi")
    assert model_calls(fake) == []


def test_history_is_trimmed_and_unchanged_after_error():
    with FakeClaude(["một", "hai", error(529), message(text("dở"), break_stream=True)]) as fake:
        bot = make_bot(fake, keep_turns=1)
        bot.ask("a")
        bot.ask("b")
        for question in ("c", "d"):
            with pytest.raises(anthropic.APIError):
                bot.ask(question)
    assert [m["content"] for m in bot.history] == ["b", "hai"]
    assert [m["content"] for m in model_calls(fake)[2]["messages"]] == ["b", "hai", "c"]


def test_cli_survives_an_api_error_and_stops_at_quit():
    lines = []
    with FakeClaude([error(529), "được"]) as fake:
        chat(make_bot(fake), ["a", "", "b", "/quit", "c"], out=lambda *args, **kw: lines.append(args[0]))
    assert any("OverloadedError" in line for line in lines) and len(model_calls(fake)) == 2


def test_grade_and_evaluate():
    case = {"must": ["7 ngày"], "must_not": ["14"]}
    assert grade("Trong 7 NGÀY", case) and not grade("7 ngày hoặc 14", case)
    cases = load_cases()
    assert len(evaluate(cases, lambda question: "")) == len(cases) == 8


def test_you_do():
    with FakeClaude(["x"]) as fake:
        bot = make_bot(fake)
        bot.ask("a")
    spent = bot.spent
    reset(bot)
    assert bot.history == [] and bot.spent == spent and remaining(bot) == pytest.approx(1.0 - spent)
    assert pass_rate([1, 2, 3, 4], [1]) == 0.75
    assert must_pass_failures([{"id": 5}, {"id": 1}], {5, 6}) == [5]
