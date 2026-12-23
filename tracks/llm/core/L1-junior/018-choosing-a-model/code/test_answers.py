import json

from answers import accuracy, allowed_licenses, confusions, fits_context
from choose import MODELS, cheapest_passing, monthly

CARDS = json.load(open("model_cards.json", encoding="utf-8"))["models"]
RESULTS = json.load(open("results.json", encoding="utf-8"))["models"]


def test_cheapest_passing_respects_score_and_latency():
    scores = {"claude-haiku-5-5": 0.5, "claude-opus-5-6": 0.9, "claude-sonnet-5-6": 0.9}
    assert cheapest_passing(MODELS, scores, 0.9)["id"] == "claude-sonnet-5-6"
    assert cheapest_passing(MODELS, scores, 0.4)["id"] == "claude-haiku-5-5"
    assert cheapest_passing(MODELS, scores, 0.9, max_latency=1) is None


def test_monthly():
    assert monthly(MODELS[1], 1_000_000, 0, 2) == 8.0


def test_accuracy_matches_recorded_counts():
    for result in RESULTS.values():
        assert accuracy(result["rows"]) * len(result["rows"]) == result["correct"]


def test_confusions():
    rows = [{"expected": "a", "answer": "b"}] * 2 + [{"expected": "a", "answer": "a"}]
    assert confusions(rows) == {("a", "b"): 2}


def test_cards_filters():
    assert allowed_licenses(CARDS, {"Apache 2.0"}) == ["bonsai-2:9b", "qwen2.5-coder:1.5b-base"]
    assert fits_context(CARDS, 100_000) == ["bonsai-2:9b", "llama3.1:8b"]
