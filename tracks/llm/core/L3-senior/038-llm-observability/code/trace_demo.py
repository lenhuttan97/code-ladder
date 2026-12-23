import itertools

import anthropic

from fake_claude import FakeClaude, message, text, tool_use
from telemetry import Tracer, traced_chat

ticks = itertools.count()
tracer = Tracer(clock=lambda: next(ticks) * 0.25)  # đồng hồ giả để output không đổi
question = "Đơn DH-7 của codeladder@example.com, gọi 0912 345 678 giúp mình"

replies = [message(tool_use("get_order", {"id": "DH-7"}), usage={"input_tokens": 420, "output_tokens": 40}),
           message(text("Đơn đang giao."), usage={"input_tokens": 80, "output_tokens": 12,
                                                  "cache_read_input_tokens": 400})]
with FakeClaude(replies) as fake:
    client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
    messages = [{"role": "user", "content": question}]
    with tracer.span("invoke_agent support", **{"gen_ai.operation.name": "invoke_agent"}):
        first = traced_chat(tracer, client, record_content=True, model="claude-haiku-5-5",
                            max_tokens=300, messages=messages)
        call = first.content[0]
        with tracer.span(f"execute_tool {call.name}", **{"gen_ai.operation.name": "execute_tool",
                                                        "gen_ai.tool.name": call.name}):
            result = "đang giao"
        messages += [{"role": "assistant", "content": first.content},
                     {"role": "user", "content": [{"type": "tool_result", "tool_use_id": call.id,
                                                   "content": result}]}]
        traced_chat(tracer, client, model="claude-haiku-5-5", max_tokens=300, messages=messages)

for span in tracer.spans:
    indent = "" if span["parent"] is None else "  "
    print(f"{indent}{span['name']}  {span['duration']:.2f}s")
    for key, value in span["attributes"].items():
        if key.startswith(("gen_ai.usage", "app.", "gen_ai.response.finish")):
            print(f"{indent}    {key} = {value}")
