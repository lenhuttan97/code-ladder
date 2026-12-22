import unittest

from evaluate import evaluate
from examples import EXAMPLES
from fake_models import KeywordModel, ScriptedModel
from pipeline import ModelError, classify, clean, run


class PipelineTest(unittest.TestCase):
    def test_clean_drops_empty_and_repeated_messages(self):
        self.assertEqual(list(clean(["  Hi  there", "", "hi there", "Bye"])), ["Hi there", "Bye"])

    def test_a_bad_reply_is_tried_again(self):
        model = ScriptedModel("Sure! It is a refund.", '{"label": "refund"}')
        self.assertEqual(classify(model, "x").label, "refund")
        self.assertEqual(model.calls, 2)

    def test_a_label_outside_the_list_is_never_accepted(self):
        result = classify(ScriptedModel('{"label": "angry"}', "[]"), "x")
        self.assertIsNone(result.label)
        self.assertIn("not the expected JSON", result.problem)

    def test_one_failure_does_not_stop_the_batch(self):
        model = ScriptedModel(ModelError("RateLimitError"), '{"label": "other"}')
        self.assertEqual([r.label for r in run(model, ["a", "b"])], [None, "other"])

    def test_quality_does_not_fall_below_the_baseline(self):
        accuracy, _, _ = evaluate(KeywordModel(), EXAMPLES)
        self.assertGreaterEqual(accuracy, 0.7)


unittest.main()
