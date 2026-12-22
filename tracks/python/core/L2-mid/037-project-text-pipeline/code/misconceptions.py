import os
import tempfile
import tracemalloc

from log_report import parse
from make_log import write_log

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "access.log")
    write_log(path, 20_000)
    tracemalloc.start()
    with open(path, encoding="utf-8") as file:
        lines = file.readlines()
    print("readlines uses more than the file size:", tracemalloc.get_traced_memory()[1] > os.path.getsize(path))
    tracemalloc.stop()

    with open(path, encoding="utf-8") as file:
        entries = parse(line.rstrip("\n") for line in file)
    try:
        next(entries)
    except ValueError as error:
        print("ValueError:", error)
