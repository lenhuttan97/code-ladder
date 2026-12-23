import unittest

from agent import run, scripted_model
from plan import PLAN, review
from solutions import run_safely, score_answers, tools_used


class TeachingTest(unittest.TestCase):
    def test_agent_answers(self):
        self.assertEqual(run(scripted_model, "?", show=lambda _: None), "Vở đã hết, bút còn 12 cái.")

    def test_step_limit(self):
        self.assertIsNone(run(lambda history: {"tool": "check_stock", "item": "vở"}, "?", 2, show=lambda _: None))

    def test_plan(self):
        self.assertEqual(review(PLAN), [])
        self.assertEqual(review({})[0], "missing audience")

    def test_solutions(self):
        self.assertEqual(run_safely({"tool": "check_stock", "item": "bút"}), 12)
        self.assertEqual(run_safely({"tool": "delete_file", "item": "x"}), "error: unknown tool 'delete_file'")
        self.assertEqual(tools_used([{"role": "user"}, {"role": "tool", "item": "vở"}]), ["vở"])
        self.assertEqual(score_answers({"a": 1, "b": 2}, {"a": 1}), (0.5, ["b"]))


if __name__ == "__main__":
    unittest.main()
