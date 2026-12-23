import sys

from graders import load_replies

sys.tracebacklimit = 0
labels = {"pass": 1, "fail": 0}
scores = [labels[reply] for reply in load_replies()["replies"]["rubric"]]
