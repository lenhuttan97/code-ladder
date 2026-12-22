import gzip
import os
import tempfile
import unittest

from log_report import build_report, parse, summarise
from you_do import only_errors, read_any, top_paths

GOOD = [
    "2026-03-01T09:00:00 GET /cart 200 12ms",
    "2026-03-01T09:30:00 POST /api/pay 503 840ms",
    "2026-03-01T14:00:00 GET /cart 404 3ms",
]


class LogReportTest(unittest.TestCase):
    def test_summary(self):
        report = summarise(parse([*GOOD, "garbage", ""]))
        self.assertEqual((report.total, report.skipped), (3, 2))
        self.assertEqual(report.errors_by_hour, {"09": 1})
        self.assertEqual(report.slowest, (840, "/api/pay"))

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "empty.log")
            open(path, "w").close()
            self.assertEqual(build_report(path).total, 0)

    def test_pipeline_is_lazy(self):
        def lines():
            yield GOOD[0]
            raise AssertionError("read too far")

        self.assertEqual(next(parse(lines()))["path"], "/cart")

    def test_exercises(self):
        self.assertEqual(top_paths(parse([*GOOD, "bad"]), 1), [("/cart", 2)])
        self.assertEqual([e["status"] for e in only_errors(parse(GOOD))], [503, 404])
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "a.log.gz")
            with gzip.open(path, "wt", encoding="utf-8") as file:
                file.write("\n".join(GOOD))
            self.assertEqual(list(read_any(path)), GOOD)


if __name__ == "__main__":
    unittest.main()
