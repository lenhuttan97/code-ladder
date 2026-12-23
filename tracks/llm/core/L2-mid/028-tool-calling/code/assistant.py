"""One round of tool use: ask, run what the model asked for, send the results back."""
from tools import TOOLS, run_tool

MODEL = "claude-opus-5-6"


def answer(client, question, user):
    messages = [{"role": "user", "content": question}]
    first = client.messages.create(model=MODEL, max_tokens=1000, tools=TOOLS, messages=messages)
    if first.stop_reason != "tool_use":
        return "".join(b.text for b in first.content if b.type == "text")

    results = [run_tool(b, user) for b in first.content if b.type == "tool_use"]
    messages += [
        {"role": "assistant", "content": first.content},
        {"role": "user", "content": results},
    ]
    second = client.messages.create(model=MODEL, max_tokens=1000, tools=TOOLS, messages=messages)
    return "".join(b.text for b in second.content if b.type == "text")
