class Network:
    def __init__(self, lost_requests, lost_replies):
        self.lost_requests = lost_requests
        self.lost_replies = lost_replies
        self.attempt = 0
        self.received = []

    def send(self, message):
        """Return True only when the sender sees the confirmation."""
        self.attempt += 1
        if self.attempt in self.lost_requests:
            return False
        self.received.append(message)
        return self.attempt not in self.lost_replies


def send_at_most_once(network, messages):
    for message in messages:
        network.send(message)


def send_at_least_once(network, messages):
    for message in messages:
        while not network.send(message):
            pass


if __name__ == "__main__":
    for send in (send_at_most_once, send_at_least_once):
        network = Network(lost_requests={2}, lost_replies={5})
        send(network, ["A", "B", "C", "D", "E", "F"])
        print(f"{send.__name__}: {network.received}")
