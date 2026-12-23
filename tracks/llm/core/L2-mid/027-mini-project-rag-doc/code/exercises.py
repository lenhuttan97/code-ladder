"""Solutions for the You Do exercises."""


def format_reply(text, sources):
    """The answer followed by one " - source" line each."""
    return "\n".join([text, *(f" - {s}" for s in sources)])


def recall_by_file(cases, found):
    """{file: (hits, total)} from [(expected source)] and the list of retrieved sources per case."""
    result = {}
    for expected, sources in zip(cases, found, strict=True):
        file = expected.split("#")[0]
        hits, total = result.get(file, (0, 0))
        result[file] = (hits + (expected in sources), total + 1)
    return result


def regressions(before, after):
    """Questions graded "correct" before and not after."""
    return [q for q, grade in before.items() if grade == "correct" and after.get(q) != "correct"]
