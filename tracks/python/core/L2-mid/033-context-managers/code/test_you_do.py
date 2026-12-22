import os
import sqlite3
import tempfile
import time
import unittest

from you_do import Timer, atomic_write, transaction


class YouDoTest(unittest.TestCase):
    def test_timer_works_even_on_error(self):
        with self.assertRaises(KeyError):
            with Timer() as timer:
                time.sleep(0.01)
                raise KeyError("x")
        self.assertGreaterEqual(timer.seconds, 0.01)

    def test_transaction(self):
        conn = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(conn.close)
        conn.execute("CREATE TABLE t (n INTEGER)")
        with transaction(conn):
            conn.execute("INSERT INTO t VALUES (1)")
        with self.assertRaises(ZeroDivisionError):
            with transaction(conn):
                conn.execute("INSERT INTO t VALUES (2)")
                1 / 0
        self.assertEqual(conn.execute("SELECT n FROM t").fetchall(), [(1,)])

    def test_atomic_write(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "report.txt")
            with atomic_write(path) as file:
                file.write("old")
            with self.assertRaises(ValueError):
                with atomic_write(path) as file:
                    file.write("half")
                    raise ValueError
            with open(path, encoding="utf-8") as file:
                self.assertEqual(file.read(), "old")
            self.assertEqual(os.listdir(folder), ["report.txt"])


if __name__ == "__main__":
    unittest.main()
