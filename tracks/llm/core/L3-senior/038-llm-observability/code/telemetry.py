"""Trace tối giản, đặt tên theo quy ước GenAI của OpenTelemetry (trạng thái: Development)."""
import itertools
import re
import time
from contextlib import contextmanager

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"(?<!\w)(?:\+84|0)(?:[ .-]?\d){9}(?!\w)")


def redact(text: str) -> str:
    """Che email và số điện thoại Việt Nam. Không bắt được tên hay địa chỉ."""
    return PHONE.sub("[phone]", EMAIL.sub("[email]", text))


class Tracer:
    def __init__(self, clock=time.monotonic):
        self.clock, self.spans, self._stack = clock, [], []
        self._ids = itertools.count(1)

    @contextmanager
    def span(self, name: str, **attributes):
        span = {"id": next(self._ids), "parent": self._stack[-1]["id"] if self._stack else None,
                "name": name, "attributes": dict(attributes)}
        self.spans.append(span)
        self._stack.append(span)
        start = self.clock()
        try:
            yield span["attributes"]
        except Exception as problem:
            span["attributes"]["error.type"] = type(problem).__name__  # không ghi nội dung lỗi
            raise
        finally:
            span["duration"] = self.clock() - start
            self._stack.pop()


def traced_chat(tracer: Tracer, client, *, record_content: bool = False, **request):
    with tracer.span(f"chat {request['model']}", **{
            "gen_ai.operation.name": "chat", "gen_ai.provider.name": "anthropic",
            "gen_ai.request.model": request["model"], "gen_ai.request.max_tokens": request["max_tokens"],
    }) as attributes:
        response = client.messages.create(**request)
        usage = response.usage
        read, write = usage.cache_read_input_tokens or 0, usage.cache_creation_input_tokens or 0
        attributes.update({
            "gen_ai.response.id": response.id,
            "gen_ai.response.model": response.model,
            "gen_ai.response.finish_reasons": [response.stop_reason],
            # quy ước: tổng token vào gồm cả phần đọc và ghi cache
            "gen_ai.usage.input_tokens": usage.input_tokens + read + write,
            "gen_ai.usage.cache_read.input_tokens": read,
            "gen_ai.usage.cache_write.input_tokens": write,
            "gen_ai.usage.output_tokens": usage.output_tokens,
        })
        if record_content:  # mặc định TẮT; bật thì vẫn phải che
            attributes["app.last_message"] = redact(str(request["messages"][-1]["content"]))
        return response
