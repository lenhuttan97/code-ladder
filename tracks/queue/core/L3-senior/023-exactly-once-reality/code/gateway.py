"""Exercise 2: the other side must recognise the retry. The key is made once, before the first try."""


class PaymentGateway:
    def __init__(self):
        self._answers = {}
        self.total = 0

    def charge(self, amount, idempotency_key):
        if idempotency_key in self._answers:
            saved_amount, answer = self._answers[idempotency_key]
            if saved_amount != amount:
                raise ValueError("same key, different request")
            return answer
        self.total += amount
        answer = f"receipt-{len(self._answers) + 1}"
        self._answers[idempotency_key] = (amount, answer)
        return answer
