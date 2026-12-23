import sys

from client import ASK, client_for
from fake_claude import FakeClaude, error

sys.tracebacklimit = 0

with FakeClaude([error(529, "Overloaded")]) as fake:
    client_for(fake, max_retries=0).messages.create(**ASK)
