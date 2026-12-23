import pytest

from answers import cheapest, daily_cost, fits, trim_keep_first
from cost import cost
from trim import rough_count, trim


def chat(turns):
    pairs = []
    for i in range(turns):
        pairs += [{"role": "user", "content": f"u{i}" + "x" * 40}, {"role": "assistant", "content": f"a{i}" + "y" * 40}]
    return pairs + [{"role": "user", "content": "new"}]


def test_cost_and_haiku_long_prompt():
    assert cost("claude-opus-5-6", 1_000_000, 1_000_000) == pytest.approx(24.0)
    assert cost("claude-haiku-5-5", 100_000, 0) == pytest.approx(0.01)
    assert cost("claude-haiku-5-5", 100_001, 0) == pytest.approx(0.0500005)


def test_daily_cost_and_cheapest():
    assert daily_cost("claude-sonnet-5-6", 1000, 100, 1000) == pytest.approx(3.0)
    assert cheapest(["claude-opus-5-6", "claude-haiku-5-5"], 500, 500) == "claude-haiku-5-5"


def test_fits_counts_the_reply_too():
    assert fits(900, 100, 1000) and not fits(901, 100, 1000)


def test_trim_keeps_pairs_and_newest_question():
    history = chat(3)
    kept = trim(history, 45, rough_count)
    assert kept[0]["role"] == "user" and kept[-1]["content"] == "new" and len(kept) % 2 == 1
    assert trim(history, 0, rough_count) == history[-1:]
    assert len(history) == 7  # không sửa danh sách gốc


def test_trim_keep_first():
    history = chat(3)
    kept = trim_keep_first(history, 45, rough_count)
    assert kept[:2] == history[:2] and kept[-1]["content"] == "new" and len(kept) < len(history)
