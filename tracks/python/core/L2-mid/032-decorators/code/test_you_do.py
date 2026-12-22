import unittest

from you_do import count_calls, default_on_error, fibonacci, require_positive


class YouDoTest(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def greet(name):
            return f"hi {name}"

        self.assertEqual(greet("Lan"), "hi Lan")
        greet(name="Minh")
        self.assertEqual((greet.calls, greet.__name__), (2, "greet"))

    def test_require_positive(self):
        @require_positive
        def area(width, height):
            return width * height

        self.assertEqual(area(2, 3), 6)
        with self.assertRaisesRegex(ValueError, "area needs positive numbers, got -1"):
            area(2, -1)

    def test_default_on_error(self):
        @default_on_error(ValueError, default=0)
        def parse(text):
            return int(text)

        self.assertEqual([parse("7"), parse("x")], [7, 0])
        with self.assertRaises(TypeError):
            parse(None)

    def test_cache_makes_fibonacci_fast(self):
        self.assertEqual(fibonacci(80), 23416728348467685)
        self.assertEqual(fibonacci.cache_info().misses, 81)


if __name__ == "__main__":
    unittest.main()
