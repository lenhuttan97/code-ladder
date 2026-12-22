# module used by demo.py and the tests
"""Summarise a large access log without loading it into memory."""
import re
from collections import Counter
from dataclasses import dataclass, field

LINE = re.compile(
    r"""
    (?P<date>\d{4}-\d{2}-\d{2})T(?P<hour>\d{2}):\d{2}:\d{2}
    \s(?P<method>[A-Z]+)
    \s(?P<path>\S+)
    \s(?P<status>\d{3})
    \s(?P<ms>\d+)ms
    """,
    re.VERBOSE,
)


@dataclass
class Report:
    total: int = 0
    skipped: int = 0
    errors_by_hour: Counter = field(default_factory=Counter)
    slowest: tuple[int, str] = (0, "")


def read_lines(path):
    with open(path, encoding="utf-8", errors="replace") as file:
        for line in file:
            yield line.rstrip("\n")


def parse(lines):
    """Yield a dict for each valid line and None for each bad one."""
    for line in lines:
        match = LINE.fullmatch(line)
        if match is None:
            yield None
            continue
        entry = match.groupdict()
        yield {**entry, "status": int(entry["status"]), "ms": int(entry["ms"])}


def summarise(entries):
    report = Report()
    for entry in entries:
        if entry is None:
            report.skipped += 1
            continue
        report.total += 1
        if entry["status"] >= 500:
            report.errors_by_hour[entry["hour"]] += 1
        report.slowest = max(report.slowest, (entry["ms"], entry["path"]))
    return report


def build_report(path):
    return summarise(parse(read_lines(path)))
