# module: version 0, correct and slow.
import re


def parse(line):
    match = re.match(r"(?P<time>\S+) (?P<user>\S+) (?P<path>\S+) (?P<ms>\d+)", line)
    return match.groupdict()


def summarize(lines):
    rows = [parse(line) for line in lines]
    users = []
    for row in rows:
        if row["user"] not in users:
            users.append(row["user"])
    result = []
    for path in sorted({row["path"] for row in rows}):
        times = [int(row["ms"]) for row in rows if row["path"] == path]
        result.append((path, len(times), max(times)))
    return len(users), result
