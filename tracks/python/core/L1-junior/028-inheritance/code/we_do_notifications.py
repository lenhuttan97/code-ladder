class Notification:
    def __init__(self, receiver):
        self.receiver = receiver

    def render(self, message):
        return f"Tới {self.receiver}: {message}"


class SmsNotification(Notification):
    def render(self, message):
        return super().render(message[:20])


class EmailNotification(Notification):
    def __init__(self, receiver, subject):
        super().__init__(receiver)
        self.subject = subject

    def render(self, message):
        return f"[{self.subject}] {super().render(message)}"


channels = [SmsNotification("0901"), EmailNotification("lan@example.com", "Lịch học")]
for channel in channels:
    print(channel.render("Lớp Python bắt đầu lúc 19 giờ"))
