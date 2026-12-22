from unreliable_network import Network, send_at_least_once


def total_amount(received):
    seen = set()
    total = 0
    for message_id, amount in received:
        if message_id in seen:
            continue
        seen.add(message_id)
        total += amount
    return total


network = Network(lost_requests=set(), lost_replies={1, 3})
send_at_least_once(network, [("don-1", 50), ("don-2", 50)])
print(network.received)
print("Cộng thẳng:", sum(amount for _, amount in network.received))
print("Bỏ trùng:", total_amount(network.received))
