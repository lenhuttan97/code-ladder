from broker import Broker

MAX_ATTEMPTS = 4


class TemporaryError(Exception):
    pass


class PermanentError(Exception):
    pass


class EmailJob:
    def __init__(self, queue, dead_letters, send_email):
        self.queue = queue
        self.dead_letters = dead_letters
        self.send_email = send_email
        self.sent_ids = set()

    def handle_next(self):
        """Handle one message. Return what happened, or None when nothing is due."""
        message = self.queue.receive()
        if message is None:
            return None
        if message.id in self.sent_ids:
            self.queue.ack(message)
            return "trùng, bỏ qua"
        try:
            self.send_email(message.body)
        except TemporaryError as error:
            if message.deliveries < MAX_ATTEMPTS:
                delay = 2 ** (message.deliveries - 1)
                self.queue.reject(message, delay=delay)
                return f"thử lại sau {delay} giây"
            return self._bury(message, f"hết lượt: {error}")
        except PermanentError as error:
            return self._bury(message, str(error))
        self.sent_ids.add(message.id)
        self.queue.ack(message)
        return "đã gửi"

    def _bury(self, message, reason):
        self.dead_letters.send({"id": message.id, "body": message.body, "reason": reason})
        self.queue.ack(message)
        return "dead letter"

    def run(self, log=print):
        while len(self.queue) > 0:
            result = self.handle_next()
            if result is None:
                self.queue.wait(1)
            else:
                log(f"giây {self.queue.now}: {result}")
