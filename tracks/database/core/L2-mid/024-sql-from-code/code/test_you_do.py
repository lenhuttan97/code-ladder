import unittest

from shop_db import open_db
from you_do import find_by_ids, list_users, rename_user


class YouDoTest(unittest.TestCase):
    def setUp(self):
        self.conn = open_db()
        self.addCleanup(self.conn.close)

    def test_rename(self):
        self.assertTrue(rename_user(self.conn, 1, "O'Lan"))
        self.assertFalse(rename_user(self.conn, 99, "x"))
        self.assertEqual(find_by_ids(self.conn, [1]), [(1, "O'Lan")])

    def test_rename_treats_sql_as_text(self):
        rename_user(self.conn, 1, "x', is_admin = 1 --")
        row = self.conn.execute("SELECT is_admin FROM users WHERE id = 1").fetchone()
        self.assertEqual(row, (0,))

    def test_find_by_ids(self):
        self.assertEqual(find_by_ids(self.conn, [2, 1]), [(1, "Lan"), (2, "Minh")])
        self.assertEqual(find_by_ids(self.conn, []), [])
        self.assertEqual(find_by_ids(self.conn, ["1) OR (1=1"]), [])

    def test_sort_allowlist(self):
        self.assertEqual(list_users(self.conn, "email")[0], ("Quản trị",))
        with self.assertRaises(ValueError):
            list_users(self.conn, "name; DROP TABLE users")


if __name__ == "__main__":
    unittest.main()
