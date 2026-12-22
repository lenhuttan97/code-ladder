import unittest

from compatibility import CHANGES, V1, can_read, check
from upcast import upcast


class SchemaTest(unittest.TestCase):
    def test_only_the_optional_field_is_safe_both_ways(self):
        safe = [name for name, schema in CHANGES.items() if not any(check(V1, schema).values())]
        self.assertEqual(safe, ["add optional field"])

    def test_a_field_with_default_can_be_removed(self):
        old = V1 | {"note": {"type": "string", "default": ""}}
        self.assertEqual(can_read(old, V1), [])

    def test_upcast_from_every_version(self):
        expected = {"id": 1, "version": 3, "currency": "VND", "first_name": "Lan", "last_name": "Tran"}
        v1 = {"id": 1, "customer": "Lan Tran"}
        v2 = v1 | {"version": 2, "currency": "VND"}
        for message in (v1, v2, expected):
            self.assertEqual(upcast(message), expected)
        self.assertEqual(v1, {"id": 1, "customer": "Lan Tran"})

    def test_message_from_the_future(self):
        with self.assertRaises(ValueError):
            upcast({"id": 1, "version": 4})


if __name__ == "__main__":
    unittest.main()
