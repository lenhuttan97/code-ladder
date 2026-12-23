import sys

from prompt import check_answer
from retrieve import search

sys.tracebacklimit = 0
hits = search("Củ sạc được bảo hành bao lâu?")
check_answer("Củ sạc được bảo hành 24 tháng [4].", hits)
