# module: one change at a time, so each gain can be measured.
from slow_log import parse


def with_user_set(lines):
    """Step 1: a set instead of `not in list`."""
    rows = [parse(line) for line in lines]
    users = {row["user"] for row in rows}
    result = []
    for path in sorted({row["path"] for row in rows}):
        times = [int(row["ms"]) for row in rows if row["path"] == path]
        result.append((path, len(times), max(times)))
    return len(users), result


def with_one_pass(lines):
    """Step 2: also group by path in a single pass."""
    users, by_path = set(), {}
    for line in lines:
        row = parse(line)
        users.add(row["user"])
        count, slowest = by_path.get(row["path"], (0, 0))
        by_path[row["path"]] = count + 1, max(slowest, int(row["ms"]))
    return len(users), [(path, *by_path[path]) for path in sorted(by_path)]


def with_split(lines):
    """Step 3: also `split` instead of a regular expression."""
    users, by_path = set(), {}
    for line in lines:
        _, user, path, ms = line.split(" ", 3)
        users.add(user)
        count, slowest = by_path.get(path, (0, 0))
        by_path[path] = count + 1, max(slowest, int(ms))
    return len(users), [(path, *by_path[path]) for path in sorted(by_path)]
