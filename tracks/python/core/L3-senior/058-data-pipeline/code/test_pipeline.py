import logging
import sqlite3
import tempfile
import unittest
from pathlib import Path

from pipeline import Rejected, load, parse, run
from you_do import in_batches, new_files, write_rejected

ROW = {"order_id": "1", "sold_on": "2026-12-01", "product": "pen", "quantity": "2", "price": "5"}


class PipelineTest(unittest.TestCase):
    def setUp(self):
        logging.disable()
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_bad_rows(self):
        for change in ({"quantity": "0"}, {"price": "x"}, {"product": " "}, {"sold_on": "01-12-2026"}):
            with self.assertRaises(ValueError):
                parse(ROW | change)

    def test_two_runs_give_one_copy(self):
        for _ in range(2):
            self.assertEqual([r.line for r in run("sales.csv", self.conn)], [4, 5])
        self.assertEqual(self.conn.execute("SELECT COUNT(*), SUM(quantity * price) FROM sales").fetchone(), (3, 64))

    def test_correction_replaces_the_old_row(self):
        load(self.conn, [parse(ROW)])
        load(self.conn, [parse(ROW | {"quantity": "3"})])
        self.assertEqual(self.conn.execute("SELECT quantity FROM sales").fetchall(), [(3,)])

    def test_mostly_bad_file_loads_nothing(self):
        bad = self.folder / "bad.csv"
        bad.write_text("order_id,sold_on,product,quantity,price\n1,2026-12-01,pen,2,5\nx\ny\n")
        with self.assertRaisesRegex(RuntimeError, "2 of 3"):
            run(str(bad), self.conn)
        self.assertEqual(self.conn.execute("SELECT name FROM sqlite_master").fetchall(), [])

    def test_exercises(self):
        self.assertEqual(list(in_batches(range(5), 2)), [[0, 1], [2, 3], [4]])
        write_rejected(str(self.folder / "rejected.csv"), [Rejected(4, "a, b")])
        self.assertIn('4,"a, b"', (self.folder / "rejected.csv").read_text())
        self.assertEqual([p.name for p in new_files(self.conn, self.folder)], ["rejected.csv"])
        self.conn.execute("INSERT INTO processed_files VALUES ('rejected.csv')")
        self.assertEqual(new_files(self.conn, self.folder), [])


if __name__ == "__main__":
    unittest.main()
