import unittest

from you_do import hashtags, mask_cards, parse_duration, slugify


class YouDoTest(unittest.TestCase):
    def test_hashtags(self):
        self.assertEqual(hashtags("Học #python và #tiếng_việt! # trống"), ["python", "tiếng_việt"])

    def test_mask_cards(self):
        self.assertEqual(mask_cards("thẻ 1234-5678-9012-3456."), "thẻ **** **** **** 3456.")
        self.assertEqual(mask_cards("1234567890123456"), "**** **** **** 3456")
        self.assertEqual(mask_cards("mã 12345"), "mã 12345")

    def test_slugify(self):
        self.assertEqual(slugify("  Hello, World! 2026 "), "hello-world-2026")

    def test_duration(self):
        self.assertEqual([parse_duration(t) for t in ("1h30m", "45m", "2h")], [90, 45, 120])
        for bad in ("", "30", "m", "1h 30m", "30m1h"):
            with self.subTest(bad), self.assertRaises(ValueError):
                parse_duration(bad)


if __name__ == "__main__":
    unittest.main()
