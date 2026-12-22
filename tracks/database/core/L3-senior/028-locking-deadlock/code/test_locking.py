import sqlite3
import tempfile
import unittest

from bank_db import add, balances, connect, create
from ordered import run_many
from we_do_cycle import find_cycle
from you_do_retry import with_retry


class LockingTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = folder.name
        create(self.folder)

    def test_same_order_never_deadlocks(self):
        self.assertEqual(run_many(self.folder, 20), [])
        self.assertEqual(balances(self.folder), {"lan": 480, "minh": 520})

    def test_cycle(self):
        self.assertEqual(find_cycle({"T1": "T2"}), [])
        self.assertEqual(find_cycle({"T9": "T1", "T1": "T2", "T2": "T1"}), ["T1", "T2"])

    def test_retry_until_the_lock_is_free(self):
        holder, conn = connect(self.folder, 0), connect(self.folder, 0)
        self.addCleanup(holder.close)
        self.addCleanup(conn.close)
        holder.execute("BEGIN")
        add(holder, "lan", -100)
        pauses = []

        def pause(seconds):
            pauses.append(seconds)
            holder.execute("COMMIT")

        with_retry(lambda: add(conn, "lan", 1), sleep=pause)
        self.assertEqual(len(pauses), 1)
        self.assertEqual(balances(self.folder)["lan"], 401)

    def test_other_errors_are_not_retried(self):
        conn = connect(self.folder, 0)
        self.addCleanup(conn.close)
        with self.assertRaises(sqlite3.OperationalError):
            with_retry(lambda: conn.execute("SELECT * FROM missing"), sleep=self.fail)


if __name__ == "__main__":
    unittest.main()
