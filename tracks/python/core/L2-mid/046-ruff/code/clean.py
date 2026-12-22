# module: the same code after the remaining fixes
import json


def load(path, seen=None):
    if seen is not None:
        seen.append(path)
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return None


def find(items: list[str], name: str | None = None):
    return any(item == name for item in items)


def report(total):
    print("done")
    if total is None:
        return
    print("total: " + str(total))
