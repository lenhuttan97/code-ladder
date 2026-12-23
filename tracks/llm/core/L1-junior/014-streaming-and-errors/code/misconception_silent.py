from client import ASK, client_for
from fake_claude import FakeClaude, error


def ask(client):
    try:
        return client.messages.create(**ASK).content[0].text
    except Exception:
        return ""


with FakeClaude([error(401, "invalid x-api-key")]) as fake:
    print("Câu trả lời:", repr(ask(client_for(fake))))
