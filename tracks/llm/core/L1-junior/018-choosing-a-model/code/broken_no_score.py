import sys

from choose import MODELS, cheapest_passing

sys.tracebacklimit = 0

chosen = cheapest_passing(MODELS, {}, 0.9)
print(chosen["id"])
