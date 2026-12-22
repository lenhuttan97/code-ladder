from unreliable_network import Network, send_at_least_once, send_at_most_once


def count(received, message):
    return received.count(message)


for send in (send_at_most_once, send_at_least_once):
    network = Network(lost_requests=set(), lost_replies={1, 2})
    send(network, ["X"])
    print(count(network.received, "X"))
