import time

import anthropic

from batch_server import FakeBatches
from cost import cost

MODEL = "claude-haiku-5-5"
TICKETS = {"ticket-1": "Hàng chưa tới", "ticket-2": "Muốn đổi size", "ticket-3": ""}


def run_batch(client, tickets: dict, wait: float = 0.0) -> dict:
    batch = client.messages.batches.create(requests=[
        {"custom_id": key, "params": {"model": MODEL, "max_tokens": 50,
                                      "messages": [{"role": "user", "content": text}]}}
        for key, text in tickets.items()])
    while batch.processing_status != "ended":
        time.sleep(wait)  # thật thì đợi hàng phút
        batch = client.messages.batches.retrieve(batch.id)
    return {entry.custom_id: entry.result for entry in client.messages.batches.results(batch.id)}


if __name__ == "__main__":
    with FakeBatches() as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        results = run_batch(client, TICKETS)
    print("Thứ tự trả về:", list(results))
    total = {False: 0.0, True: 0.0}
    for key in TICKETS:
        result = results[key]
        if result.type != "succeeded":
            print(f"{key}: {result.type} ({result.error.error.type})")
            continue
        print(f"{key}: {result.message.content[0].text}")
        usage = result.message.usage.model_dump(exclude_none=True)
        for batch in total:
            total[batch] += cost(MODEL, usage, batch=batch)
    print(f"Gọi thường {total[False] * 1e6:.0f} USD, batch {total[True] * 1e6:.0f} USD cho một triệu lần như vậy")
