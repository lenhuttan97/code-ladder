from finished.tools import confirm_order


class SmsNotifier:
    def send(self, message: str, phone: str) -> None:
        print(phone, message)


confirm_order(9, SmsNotifier())
