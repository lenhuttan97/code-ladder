import sqlite3
import tempfile
import unittest
from pathlib import Path

import fast_pipeline
import slow_pipeline
from sales_data import write_sales

REPORT = """
SELECT s.month, s.shop, p.name, SUM(s.amount), COUNT(*)
FROM sales AS s JOIN products AS p ON p.id = s.product_id
GROUP BY s.month, s.shop, p.name ORDER BY s.month, s.shop, p.name
"""


class PipelineTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.source = self.folder / "sales.csv"

    def query(self, name, sql):
        conn = sqlite3.connect(self.folder / name)
        self.addCleanup(conn.close)
        return conn.execute(sql).fetchall()

    def test_both_versions_store_the_same_sales(self):
        write_sales(self.source, 1_200)
        self.assertEqual(slow_pipeline.load(self.source, self.folder / "slow.db"), (1198, 2))
        self.assertEqual(fast_pipeline.load(self.source, self.folder / "fast.db", batch_size=100), (1198, 2))
        self.assertEqual(self.query("fast.db", REPORT), self.query("slow.db", REPORT))

    def test_a_broken_date_leaves_nothing_behind(self):
        self.source.write_text("sold_at,shop,product,amount\n2026-01-01 10:00:00,a,tea,1\nyesterday,a,tea,2\n")
        with self.assertRaises(ValueError):
            fast_pipeline.load(self.source, self.folder / "fast.db", batch_size=1)
        self.assertEqual(self.query("fast.db", "SELECT COUNT(*) FROM sales"), [(0,)])


unittest.main()
