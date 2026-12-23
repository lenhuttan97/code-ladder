import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, message, text

replies = [message(text("Vì ánh sáng"), break_stream=True), "Vì ánh sáng xanh tán xạ."]

with FakeClaude(replies) as fake:
    screen = ""
    for attempt in range(2):
        try:
            with client_for(fake).messages.stream(**ASK) as stream:
                for chunk in stream.text_stream:
                    screen += chunk  # in thẳng ra màn hình
            break
        except anthropic.APIStatusError:
            pass

print(screen)
