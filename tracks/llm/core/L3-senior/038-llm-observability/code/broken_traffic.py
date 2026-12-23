import sys

from analyze import cost

sys.tracebacklimit = 0

cost({"model": "claude-haiku-4-5", "input_tokens": 100, "cache_read": 0, "output_tokens": 10})
