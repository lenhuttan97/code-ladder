import unittest

from account import balance_of, withdraw
from you_do import append, balance_with_snapshot, project_monthly


class EventsTest(unittest.TestCase):
    def setUp(self):
        self.events = [{"type": "Deposited", "amount": n, "on": f"2026-{m:02}-01"} for n, m in ((10, 1), (5, 1), (7, 2))]

    def test_rules_are_checked_before_the_event_exists(self):
        for amount in (23, 0, -1):
            with self.assertRaises(ValueError):
                withdraw(self.events, amount)
        self.assertEqual(withdraw(self.events, 22)["type"], "Withdrawn")

    def test_unknown_events_are_ignored(self):
        self.assertEqual(balance_of(self.events + [{"type": "Renamed"}]), 22)

    def test_views(self):
        self.assertEqual(project_monthly(self.events), {"2026-01": 15, "2026-02": 7})
        for counted in range(4):
            snapshot = (counted, balance_of(self.events[:counted]))
            self.assertEqual(balance_with_snapshot(snapshot, self.events), 22)

    def test_concurrent_writers(self):
        seen = len(self.events)
        append(self.events, {"type": "Withdrawn", "amount": 20}, seen)
        with self.assertRaises(RuntimeError):
            append(self.events, {"type": "Withdrawn", "amount": 20}, seen)


if __name__ == "__main__":
    unittest.main()
