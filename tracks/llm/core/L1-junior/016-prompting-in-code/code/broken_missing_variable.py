import sys
from string import Template

from prompts import load

sys.tracebacklimit = 0

Template(load("classify", 2)).substitute(shop="Nắng")
