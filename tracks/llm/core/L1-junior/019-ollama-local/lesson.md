---
title: "Chạy mô hình cục bộ bằng Ollama"
track: llm/core
level: L1
prereqs:
  - tracks/llm/core/L1-junior/013-call-model-api
  - tracks/llm/core/L1-junior/018-choosing-a-model
status: verified
scene3d: null
sources:
  - https://docs.ollama.com/
  - https://docs.ollama.com/api/chat  # trường của /api/chat, stream mặc định bật (đọc 2026-12-23)
  - https://docs.ollama.com/faq  # ollama ps, keep_alive, địa chỉ lắng nghe (đọc 2026-12-23)
  - https://docs.ollama.com/context-length  # context mặc định phụ thuộc VRAM (đọc 2026-12-23)
video:
  youtube: null
  tiktok: null
---

# Mục tiêu

Sau bài này, người học làm được:

1. Tải một mô hình mở và gọi nó từ dòng lệnh, rồi từ Python.
2. Đọc response thường và response stream của `/api/chat`.
3. Đọc `ollama ps` và token/giây để biết máy chịu được tới đâu.
4. Nhận ra lỗi context bị cắt âm thầm và đặt `num_ctx`.

# Giải thích

Bài `018-choosing-a-model` đã so hai mô hình chạy trên máy; bài này chỉ cách tự làm. Bạn đã biết gọi một API mô hình ở `013-call-model-api`; Ollama cũng là một API HTTP, chỉ khác là server nằm trên máy bạn.

## Ollama

**Ollama** tải mô hình mở trọng số về và chạy chúng, kèm một server ở `127.0.0.1:11434`. Dữ liệu không rời máy, không tính tiền theo token. Đổi lại, tốc độ và chất lượng phụ thuộc phần cứng.

Cài theo trang [docs.ollama.com](https://docs.ollama.com/). Vài lệnh:

```bash
ollama pull llama3.1:8b     # tải (khoảng 4,9 GB)
ollama run llama3.1:8b      # trò chuyện trong terminal
ollama list                 # mô hình đã tải
ollama ps                   # mô hình đang nằm trong bộ nhớ
ollama stop llama3.1:8b     # gỡ khỏi bộ nhớ
```

Mặc định server chỉ nghe trên `127.0.0.1`. Đặt `OLLAMA_HOST=0.0.0.0` là mở cho cả mạng, và Ollama không tự hỏi mật khẩu, nên đừng làm vậy trên mạng không tin cậy.

## Bộ nhớ và context

Mô hình phải nằm vừa trong RAM (chạy bằng CPU) hoặc VRAM (chạy bằng GPU). **Cửa sổ ngữ cảnh** lúc chạy là tham số `num_ctx`, không phải con số tối đa trên model card. Theo tài liệu, máy dưới 24 GiB VRAM mặc định 4k token; đầu vào dài hơn bị **cắt** mà không báo lỗi.

## Số trong bài từ đâu

`record.py` chạy thật và ghi `measured.json`; `report.py` đọc lại. Số đúng cho máy và ngày ghi trong file, máy bạn sẽ khác. `live.py` gọi mô hình thật mỗi lần chạy và tự bỏ qua khi không có Ollama. Code chỉ dùng thư viện chuẩn của Python.

# Ví dụ

## Ví dụ mẫu (I Do): một client nhỏ

`ollama.py`:

```python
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
```

`live.py`:

```python
"""Gọi mô hình thật. Câu chữ và thời gian khác nhau giữa các lần chạy."""
from ollama import OllamaError, chat_stream, installed_models, tokens_per_second

MODEL = "llama3.1:8b"


def main():
    try:
        models = installed_models()
    except OllamaError as problem:
        print("BỎ QUA phần chạy thật:", problem)
        return
    if MODEL not in models:
        print(f"BỎ QUA phần chạy thật: chưa có {MODEL}. Tải bằng: ollama pull {MODEL}")
        return
    question = [{"role": "user", "content": "Ollama là gì? Trả lời một câu."}]
    for part in chat_stream(MODEL, question, temperature=0, num_predict=80):
        print(part["message"]["content"], end="", flush=True)
    print(f"\n{part['eval_count']} token, {tokens_per_second(part):.1f} token/giây")


if __name__ == "__main__":
    main()
```

Chạy `python3 live.py`. Câu chữ mỗi lần một khác nên không ghi ở đây. Một lần chạy ngày 2026-12-23, `llama3.1:8b` trả lời rằng Ollama là "một trò chơi trí tuệ dành cho trẻ em": trôi chảy và sai, đúng kiểu bịa ở bài `003-llm-limits`.

Từng quyết định:

- `HTTPError` là lớp con của `URLError`, nên bắt nó trước để đọc được thông báo của server.
- Không có server hay chưa tải mô hình thì chương trình nói rõ việc cần làm, không đổ traceback.
- `stream` mặc định là `true`: mỗi dòng một JSON, dòng cuối (`done`) mang các số đếm.

## Đọc số đo

```python
import json

data = json.load(open("measured.json", encoding="utf-8"))
print(f"Đo ngày {data['measured_on']}, {data['machine']}, {data['model']}")
print(f"{data['eval_count']} token ra, {data['tokens_per_second']} token/giây, stream {data['stream_lines']} dòng")
print("\n".join(data["ollama_ps"]))
for name in ("num_ctx_512", "num_ctx_8192"):
    run = data[name]
    print(f"{name}: mô hình đọc {run['prompt_tokens']} token, trả được mã bí mật: {run['found_code']}")
print("Lỗi khi sai tên:", data["missing_model_error"])
```

```
Đo ngày 2026-12-23, CPU 16 luồng, không GPU, llama3.1:8b
16 token ra, 7.6 token/giây, stream 16 dòng
NAME           ID              SIZE      PROCESSOR    CONTEXT    RUNNER      UNTIL
llama3.1:8b    46e0c10c039e    5.6 GB    100% CPU     4096       llamacpp    4 minutes from now
num_ctx_512: mô hình đọc 45 token, trả được mã bí mật: False
num_ctx_8192: mô hình đọc 3057 token, trả được mã bí mật: True
Lỗi khi sai tên: HTTP 404: model 'no-such-model' not found
```

- `100% CPU` và `5.6 GB`: mô hình chiếm chừng đó RAM.
- Khoảng 8 token/giây: câu trả lời 200 token mất chừng 25 giây. Đủ để học, chậm cho nhiều người dùng cùng lúc.
- `CONTEXT 4096` là mặc định đang áp dụng.

`record.py` tạo ra các số đó:

```python
def main():
    reply = chat(MODEL, HELLO, temperature=0, num_predict=60)
    parts = list(chat_stream(MODEL, HELLO, temperature=0, num_predict=60))
    short = chat(MODEL, LONG, temperature=0, num_predict=30, num_ctx=512)
    full = chat(MODEL, LONG, temperature=0, num_predict=30, num_ctx=8192)
    chat(MODEL, HELLO, num_predict=1)  # nạp lại với context mặc định trước khi xem ps
    try:
        chat("no-such-model", HELLO)
        missing = None
    except OllamaError as problem:
        missing = str(problem)
    ps = subprocess.run(["ollama", "ps"], capture_output=True, text=True, check=True).stdout
    result = {
        "measured_on": datetime.date.today().isoformat(),
        "machine": f"CPU {os.cpu_count()} luồng, không GPU",
        "model": MODEL,
        "reply_fields": sorted(reply),
        "eval_count": reply["eval_count"],
        "tokens_per_second": round(tokens_per_second(reply), 1),
        "stream_lines": len(parts),
        "num_ctx_512": {"prompt_tokens": short["prompt_eval_count"],
                        "found_code": "XOAI-42" in short["message"]["content"]},
        "num_ctx_8192": {"prompt_tokens": full["prompt_eval_count"],
                         "found_code": "XOAI-42" in full["message"]["content"]},
        "missing_model_error": missing,
        "ollama_ps": [line.rstrip() for line in ps.splitlines() if line.startswith(("NAME", MODEL))],
    }
    with open("measured.json", "w", encoding="utf-8") as output:
        json.dump(result, output, ensure_ascii=False, indent=1)
```

## Cùng làm (We Do): ghép stream

```python
def join_stream(parts) -> str:
    return "".join(part["____"]["____"] for part in parts)
```

Gợi ý: xem `live.py` in gì ở mỗi vòng lặp.

Đáp án: `message`, `content`.

## Tự làm (You Do)

1. `pick_model(preferred, installed)`: mô hình đầu tiên trong `preferred` đã có; không có thì `OllamaError`.
2. `join_stream(parts)` như trên.
3. `was_truncated(reply)`: câu trả lời bị cắt vì chạm trần (`done_reason` là `length`).
4. `is_running()`: `True` nếu server trả lời.

Lời giải:

`answers.py`:

```python
"""Lời giải phần Tự làm."""
from ollama import OllamaError, installed_models


def pick_model(preferred: list[str], installed: list[str]) -> str:
    for name in preferred:
        if name in installed:
            return name
    raise OllamaError(f"chưa có mô hình nào trong {preferred}")


def join_stream(parts) -> str:
    return "".join(part["message"]["content"] for part in parts)


def was_truncated(reply: dict) -> bool:
    return reply.get("done_reason") == "length"


def is_running() -> bool:
    try:
        installed_models()
    except OllamaError:
        return False
    return True
```

`test_answers.py` kiểm tra chúng với một Ollama giả, nên chạy được cả khi không có mô hình.

# Lỗi hay gặp

**Tin rằng mô hình đã đọc hết.**

`misconception_context.py`:

```python
import json

data = json.load(open("measured.json", encoding="utf-8"))
sent, small = data["num_ctx_8192"]["prompt_tokens"], data["num_ctx_512"]["prompt_tokens"]
print(f"Đã gửi khoảng {sent} token, với num_ctx=512 mô hình chỉ đọc {small}. Không có lỗi nào.")
```

```
Đã gửi khoảng 3057 token, với num_ctx=512 mô hình chỉ đọc 45. Không có lỗi nào.
```

Câu lệnh chứa mã bí mật nằm trong `system`, vậy mà mô hình không trả được: phần đầu của hội thoại đã bị bỏ. Sửa: đặt `num_ctx` đủ lớn (tốn thêm bộ nhớ), và so `prompt_eval_count` với số bạn mong đợi.

**Quên rằng stream bật mặc định.**

`misconception_stream_default.py`:

```python
import json

# Hai dòng đầu của một response khi quên "stream": false
body = '{"message":{"content":"Chào"},"done":false}\n{"message":{"content":" bạn"},"done":false}\n'
try:
    json.loads(body)
except json.JSONDecodeError as problem:
    print("json.loads hỏng:", problem.msg, "ở dòng", problem.lineno)
```

```
json.loads hỏng: Extra data ở dòng 2
```

Sửa: gửi `"stream": false`, hoặc đọc từng dòng.

**Gọi khi server chưa chạy.**

`broken_no_server.py`:

```python
import sys

import ollama

sys.tracebacklimit = 0
ollama.URL = "http://127.0.0.1:1"  # cổng không có ai nghe, giống như chưa chạy Ollama

ollama.chat("llama3.1:8b", [{"role": "user", "content": "Chào"}])
```

```
ollama.OllamaError: không nối được tới http://127.0.0.1:1 ([Errno 111] Connection refused). Đã chạy `ollama serve` chưa?
```

Sai tên mô hình thì server trả `HTTP 404`, như dòng cuối của `report.py`.

# Tóm tắt

- `ollama pull`, `run`, `ps`; API ở `127.0.0.1:11434`.
- `/api/chat` stream theo dòng, trừ khi `stream: false`.
- Xem RAM, CPU/GPU và token/giây trước khi hứa hẹn tốc độ.
- `num_ctx` nhỏ cắt mất đầu vào mà không báo.
- Không mở server ra mạng khi chưa có lớp bảo vệ.

Bài tiếp theo: `020-first-eval`, đo xem một prompt có thật sự tốt hơn.
