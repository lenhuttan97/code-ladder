import unittest

from requirements import Needs, evaluate


class RequirementsTest(unittest.TestCase):
    def kept(self, needs):
        return [name for name, reasons in evaluate(needs).items() if not reasons]

    def test_embedded_app_keeps_only_sqlite(self):
        self.assertEqual(self.kept(Needs(runs_without_a_server=True)), ["SQLite"])

    def test_several_web_servers_drop_sqlite(self):
        self.assertNotIn("SQLite", self.kept(Needs(many_servers_write=True)))


unittest.main()
