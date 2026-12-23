import sys

from grade import check, load

sys.tracebacklimit = 0

check(load("tasks.json")[0], {"calls": [], "answer": "x"})  # log thiếu trạng thái cuối
