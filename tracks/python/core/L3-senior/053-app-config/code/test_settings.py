import tempfile
import unittest

from settings import ConfigError, load
from you_do import merged, parse_env_file, read_secret

GOOD = {"APP_ENV": "prod", "DATABASE_URL": "db"}


class SettingsTest(unittest.TestCase):
    def test_defaults(self):
        settings = load(GOOD)
        self.assertEqual((settings.port, settings.debug), (8000, False))

    def test_every_problem_is_reported(self):
        with self.assertRaises(ConfigError) as caught:
            load({"PORT": "70000", "DEBUG": "maybe"})
        for name in ("APP_ENV", "DATABASE_URL", "PORT", "DEBUG"):
            self.assertIn(name, str(caught.exception))

    def test_debug_in_prod(self):
        with self.assertRaises(ConfigError):
            load(GOOD | {"DEBUG": "true"})

    def test_secret_is_not_printed(self):
        self.assertNotIn("s3cret", repr(load(GOOD | {"DATABASE_URL": "s3cret"})))

    def test_env_file(self):
        self.assertEqual(parse_env_file("# note\n\nURL=a=b\nNAME='x y'\n"), {"URL": "a=b", "NAME": "x y"})
        with self.assertRaisesRegex(ConfigError, "line 2"):
            parse_env_file("A=1\nbroken")
        self.assertEqual(merged({"A": "file", "B": "file"}, {"A": "real"}), {"A": "real", "B": "file"})

    def test_secret_file(self):
        with tempfile.NamedTemporaryFile("w") as file:
            file.write("s3cret\n")
            file.flush()
            self.assertEqual(read_secret({"KEY_FILE": file.name}, "KEY"), "s3cret")
        with self.assertRaises(ConfigError):
            read_secret({}, "KEY")


if __name__ == "__main__":
    unittest.main()
