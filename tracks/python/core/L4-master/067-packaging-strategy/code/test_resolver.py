import unittest

from resolver import INDEX, resolve

ANY = ((0, 0), (99, 0))


class ResolverTest(unittest.TestCase):
    def test_goes_back_to_an_older_version_when_needed(self):
        self.assertEqual(resolve([("web", *ANY), ("report", *ANY)], INDEX)["web"], (1, 0))
        self.assertEqual(resolve([("web", *ANY)], INDEX)["web"], (2, 0))

    def test_reports_a_conflict(self):
        self.assertIsNone(resolve([("web", (2, 0), (3, 0)), ("report", *ANY)], INDEX))


unittest.main()
