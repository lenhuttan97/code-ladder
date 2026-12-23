import sys

from fake_claude import FakeClaude
from llm import client_for
from patterns import orchestrate

sys.tracebacklimit = 0

with FakeClaude(["Đây là kế hoạch: 1) xem giá 2) xem kho"]) as fake:
    orchestrate(client_for(fake), "Báo giá")
