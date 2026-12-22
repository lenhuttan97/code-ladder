import unittest

from you_do import Point, Rectangle, Settings


class YouDoTest(unittest.TestCase):
    def test_point(self):
        self.assertEqual(Point(0, 0).distance_to(Point(3, 4)), 5)
        self.assertEqual({Point(1, 2): "home"}[Point(1, 2)], "home")

    def test_rectangle(self):
        self.assertEqual(Rectangle(2, 3).area, 6)
        with self.assertRaises(ValueError):
            Rectangle(0, 3)
        with self.assertRaises(TypeError):
            Rectangle(2, 3, area=99)

    def test_settings(self):
        settings = Settings.from_dict({"host": "db", "password": "s3cret", "unknown": 1})
        self.assertEqual((settings.host, settings.port), ("db", 5432))
        self.assertNotIn("s3cret", repr(settings))
        with self.assertRaises(TypeError):
            Settings("db")
        with self.assertRaises(AttributeError):
            settings.hots = "typo"


if __name__ == "__main__":
    unittest.main()
