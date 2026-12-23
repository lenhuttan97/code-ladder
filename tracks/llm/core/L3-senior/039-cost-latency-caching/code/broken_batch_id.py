import sys

import anthropic

from batch_demo import run_batch
from batch_server import FakeBatches

sys.tracebacklimit = 0

with FakeBatches() as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    run_batch(client, {"đơn số 7": "Hàng chưa tới"})
