import sys

from cost import cost

sys.tracebacklimit = 0

cost("claude-haiku-4-5", 1000, 100)
