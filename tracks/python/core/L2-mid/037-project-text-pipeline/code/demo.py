import os
import tempfile
import tracemalloc

from log_report import build_report
from make_log import write_log

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "access.log")
    write_log(path, 50_000)
    size = os.path.getsize(path)

    tracemalloc.start()
    report = build_report(path)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()

print("lines:", report.total, "| skipped:", report.skipped)
print("errors by hour:", report.errors_by_hour.most_common())
print("slowest:", report.slowest)
print("file over 2 MB:", size > 2_000_000, "| peak memory under 0.5 MB:", peak < 500_000)
