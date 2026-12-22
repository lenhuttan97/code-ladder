import re

LOG_LINE = re.compile(
    r"""
    (?P<time>\d{2}:\d{2}:\d{2})   # 08:15:02
    \s+
    (?P<level>INFO|WARN|ERROR)
    \s+
    (?P<message>.+)
    """,
    re.VERBOSE,
)

for line in ("08:15:02 ERROR cannot connect", "not a log line"):
    match = LOG_LINE.fullmatch(line)
    print(match.groupdict() if match else f"skip: {line!r}")
