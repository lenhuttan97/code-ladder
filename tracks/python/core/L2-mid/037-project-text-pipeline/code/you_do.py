"""Solutions for the exercises."""
import gzip
from collections import Counter

from log_report import read_lines


def top_paths(entries, count=3):
    return Counter(entry["path"] for entry in entries if entry).most_common(count)


def only_errors(entries):
    return (entry for entry in entries if entry and entry["status"] >= 400)


def read_any(path):
    """Read .gz files line by line too."""
    if not str(path).endswith(".gz"):
        yield from read_lines(path)
        return
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as file:
        for line in file:
            yield line.rstrip("\n")
