import anthropic
import pytest

from answers import hit_rate, reads_to_break_even, retry_ids, split_batches
from batch_demo import TICKETS, run_batch
from batch_server import FakeBatches
from cachesim import CacheSim
from caching_demo import run
from cost import cost


def test_cache_variants():
    cached = run("cache")
    assert [u["cache_read_input_tokens"] > 0 for u in cached] == [False, True, True]
    assert cached[0]["cache_creation_input_tokens"] == cached[1]["cache_read_input_tokens"]
    assert all(u["cache_read_input_tokens"] == 0 for u in run("giờ đứng đầu") + run("không cache"))


def test_short_prefix_is_not_cached():
    block = {"type": "text", "text": "ngắn", "cache_control": {"type": "ephemeral"}}
    body = {"model": "m", "system": [block], "messages": [{"role": "user", "content": "a"}]}
    sim = CacheSim()
    for _ in range(2):
        usage = sim(body)["usage"]
        assert usage["cache_read_input_tokens"] == usage["cache_creation_input_tokens"] == 0


def test_cost_write_read_and_batch():
    usage = {"input_tokens": 0, "output_tokens": 0, "cache_creation_input_tokens": 1_000_000}
    assert cost("claude-sonnet-5-6", usage) == pytest.approx(2.50)
    assert cost("claude-sonnet-5-6", usage, batch=True) == pytest.approx(1.25)


def test_batch_results_are_matched_by_id():
    with FakeBatches() as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        results = run_batch(client, TICKETS)
    assert list(results) != list(TICKETS) and set(results) == set(TICKETS)
    assert results["ticket-3"].type == "errored"


def test_you_do():
    assert reads_to_break_even(1.25, 0.1) == 1 and reads_to_break_even(2.0, 0.1) == 2
    assert split_batches([1, 2, 3], 2) == [[1, 2], [3]] and split_batches([], 2) == []
    results = {"a": {"type": "expired"}, "b": {"type": "errored", "error_type": "invalid_request_error"},
               "c": {"type": "errored", "error_type": "api_error"}, "d": {"type": "succeeded"}}
    assert retry_ids(results) == ["a", "c"]
    assert hit_rate([{"input_tokens": 25, "cache_read_input_tokens": 75}]) == 0.75 and hit_rate([]) == 0.0
