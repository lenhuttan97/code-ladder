"""Server giả cho Messages API: trả lời theo kịch bản, không có mô hình nào phía sau.

    with FakeClaude(["Xin chào"]) as fake:
        client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        client.messages.create(...)          # nhận "Xin chào"
        fake.requests[0]["body"]             # đúng những gì code đã gửi

Số token trong usage chỉ là ước lượng (4 ký tự = 1 token), không phải tokenizer thật.
"""
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ERROR_TYPES = {400: "invalid_request_error", 401: "authentication_error", 429: "rate_limit_error",
               500: "api_error", 529: "overloaded_error"}


def text(value):
    return {"type": "text", "text": value}


def tool_use(name, input, id="toolu_fake_1"):
    return {"type": "tool_use", "id": id, "name": name, "input": input}


def message(*blocks, stop_reason=None, usage=None, delay=0, break_stream=False):
    """Một câu trả lời. break_stream: lỗi overloaded_error sau khi đã stream hết nội dung."""
    if stop_reason is None:
        stop_reason = "tool_use" if any(b["type"] == "tool_use" for b in blocks) else "end_turn"
    return {"content": list(blocks), "stop_reason": stop_reason, "usage": usage or {},
            "delay": delay, "break_stream": break_stream}


def error(status, text="scripted error", retry_after=None):
    return {"status": status, "message": text, "retry_after": retry_after}


def estimate_tokens(value):
    return max(1, len(json.dumps(value, ensure_ascii=False)) // 4)


def prompt_tokens(body):
    return estimate_tokens([body.get("system"), body.get("tools"), body["messages"]])


class _Server(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        if not isinstance(sys.exception(), ConnectionError):  # client bỏ đi vì timeout: bình thường
            super().handle_error(request, client_address)


class FakeClaude:
    def __init__(self, replies=()):
        """replies: mỗi request POST /v1/messages lấy phần tử kế tiếp (str, message(), error() hoặc hàm(body) trả một trong ba)."""
        self.replies = list(replies)
        self.requests = []

    def __enter__(self):
        self.server = _Server(("127.0.0.1", 0), _Handler)
        self.server.fake = self
        self.base_url = f"http://127.0.0.1:{self.server.server_port}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        return self

    def __exit__(self, *exc):
        self.server.shutdown()
        self.server.server_close()


class _Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        fake = self.server.fake
        body = json.loads(self.rfile.read(int(self.headers["content-length"])))
        path = self.path.split("?")[0]
        headers = {k.lower(): v for k, v in self.headers.items()}
        fake.requests.append({"path": path, "headers": headers, "body": body})

        counting = path == "/v1/messages/count_tokens"
        if path != "/v1/messages" and not counting:
            return self.send_api_error(error(404, "unknown path"))
        if "x-api-key" not in headers and "authorization" not in headers:
            return self.send_api_error(error(401, "x-api-key or Authorization header is required"))
        required = ["model", "messages"] if counting else ["model", "messages", "max_tokens"]
        missing = [name for name in required if not body.get(name)]
        if missing:
            return self.send_api_error(error(400, f"{missing[0]}: Field required"))
        if counting:
            return self.send_json(200, {"input_tokens": prompt_tokens(body)})
        removed = [name for name in ("temperature", "top_p", "top_k") if name in body]
        if removed:  # API version 2026-10-21 bỏ các tham số này
            return self.send_api_error(error(400, f"{removed[0]}: Extra inputs are not permitted"))
        if not fake.replies:
            return self.send_api_error(error(400, "fake_claude: no scripted reply left"))

        reply = fake.replies.pop(0)
        if callable(reply):  # trả lời theo nội dung request, cần khi gọi song song
            reply = reply(body)
        if isinstance(reply, str):
            reply = message(text(reply))
        if "status" in reply:
            return self.send_api_error(reply)
        time.sleep(reply["delay"])
        usage = {"input_tokens": prompt_tokens(body),
                 "output_tokens": estimate_tokens(reply["content"]), **reply["usage"]}
        result = {"id": f"msg_fake_{len(fake.requests)}", "type": "message", "role": "assistant",
                  "model": body["model"], "content": reply["content"],
                  "stop_reason": reply["stop_reason"], "stop_sequence": None, "usage": usage}
        if body.get("stream"):
            self.send_stream(result, reply["break_stream"])
        else:
            self.send_json(200, result)

    def send_json(self, status, payload, extra=()):
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.send_header("request-id", f"req_fake_{len(self.server.fake.requests)}")
        for name, value in extra:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(data)

    def send_api_error(self, reply):
        status = reply["status"]
        payload = {"type": "error", "error": {"type": ERROR_TYPES.get(status, "api_error"),
                                              "message": reply["message"]}}
        retry_after = reply["retry_after"]
        extra = [] if retry_after is None else [("retry-after", str(retry_after))]
        self.send_json(status, payload, extra)

    def send_stream(self, result, break_stream):
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.send_header("request-id", f"req_fake_{len(self.server.fake.requests)}")
        self.end_headers()

        def event(name, **data):
            payload = json.dumps({"type": name, **data})
            self.wfile.write(f"event: {name}\ndata: {payload}\n\n".encode())
            self.wfile.flush()

        start_usage = {**result["usage"], "output_tokens": 1}
        event("message_start", message={**result, "content": [], "stop_reason": None, "usage": start_usage})
        for index, block in enumerate(result["content"]):
            if block["type"] == "text":
                empty, kind, key, whole = {**block, "text": ""}, "text_delta", "text", block["text"]
            else:
                empty, kind, key = {**block, "input": {}}, "input_json_delta", "partial_json"
                whole = json.dumps(block["input"], ensure_ascii=False)
            event("content_block_start", index=index, content_block=empty)
            event("ping")
            for i in range(0, len(whole), 8):
                event("content_block_delta", index=index, delta={"type": kind, key: whole[i:i + 8]})
            if break_stream:
                return event("error", error={"type": "overloaded_error", "message": "Overloaded"})
            event("content_block_stop", index=index)
        event("message_delta", delta={"stop_reason": result["stop_reason"], "stop_sequence": None},
              usage={"output_tokens": result["usage"]["output_tokens"]})
        event("message_stop")

    def log_message(self, *args):
        pass
