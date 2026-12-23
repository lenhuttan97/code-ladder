import sys

from budget import Budget

sys.tracebacklimit = 0

Budget(limit_usd=0.001).reserve("code_ladder", 0.002)
