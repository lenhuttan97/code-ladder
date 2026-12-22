import unittest

from you_do import phones_of


class PhonesTest(unittest.TestCase):
    def test_reads_both_shapes(self):
        self.assertEqual(phones_of({"phone": "1"}), ["1"])
        self.assertEqual(phones_of({"phones": ["1", "2"]}), ["1", "2"])
        self.assertEqual(phones_of({}), [])


unittest.main()
