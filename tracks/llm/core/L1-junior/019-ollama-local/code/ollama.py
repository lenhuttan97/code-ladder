"""Gọi Ollama bằng thư viện chuẩn. Đổi địa chỉ bằng biến môi trường OLLAMA_URL."""
import json
import os
import urllib.error
import urllib.request

URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")


class OllamaError(RuntimeError):
    pass


def request(path: str, body: dict | None = None):
    data = None if body is None else json.dumps(body).encode()
    try:
        return urllib.request.urlopen(urllib.request.Request(URL + path, data), timeout=600)
    except urllib.error.HTTPError as problem:  # phải đứng trước URLError vì là lớp con
        raise OllamaError(f"HTTP {problem.code}: {json.load(problem)['error']}") from None
    except urllib.error.URLError as problem:
        raise OllamaError(f"không nối được tới {URL} ({problem.reason}). Đã chạy `ollama serve` chưa?") from None


def installed_models() -> list[str]:
    with request("/api/tags") as response:
        return [model["name"] for model in json.load(response)["models"]]


def chat(model: str, messages: list, **options) -> dict:
    body = {"model": model, "messages": messages, "stream": False, "options": options}
    with request("/api/chat", body) as response:
        return json.load(response)


def chat_stream(model: str, messages: list, **options):
    """Mỗi dòng của response là một JSON; trả từng cái một."""
    body = {"model": model, "messages": messages, "options": options}  # stream mặc định là true
    with request("/api/chat", body) as response:
        for line in response:
            yield json.loads(line)


def tokens_per_second(reply: dict) -> float:
    return reply["eval_count"] / (reply["eval_duration"] / 1e9)
