import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from grade import load_cases

sys.tracebacklimit = 0

with TemporaryDirectory() as folder:
    path = Path(folder) / "cases.jsonl"
    path.write_text('{"id": 1, "text": "Chào", "expected": "other",}\n', encoding="utf-8")  # thừa dấu phẩy
    load_cases(path)
