import anthropic

from client import ASK, client_for
from fake_claude import FakeClaude, error, message, text


def ask(client: anthropic.Anthropic) -> str:
    try:
        response = client.messages.create(**ASK)
    except anthropic.RateLimitError:
        return "Đang quá giới hạn tốc độ, thử lại sau."
    except anthropic.APITimeoutError:
        return "Chờ quá lâu."
    except anthropic.APIConnectionError:
        return "Không nối được tới API."
    except anthropic.APIStatusError as problem:
        if problem.status_code >= 500:
            return "API đang lỗi, thử lại sau."
        raise  # 400, 401, 403...: lỗi của mình, đừng nuốt
    return "".join(block.text for block in response.content if block.type == "text")


if __name__ == "__main__":
    slow = message(text("chậm"), delay=1)
    for reply in [error(429), slow, error(529)]:
        with FakeClaude([reply]) as fake:
            print(ask(client_for(fake, max_retries=0, timeout=0.3)))
    print(ask(anthropic.Anthropic(base_url="http://127.0.0.1:1", api_key="fake-key", max_retries=0)))
