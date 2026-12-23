import sys

from tools import FUNCTIONS

sys.tracebacklimit = 0
model_input = {"order": "A100"}  # the model used the wrong parameter name
FUNCTIONS["get_order"]("code_ladder", **model_input)
