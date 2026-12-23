"""An agent: call the model, run the tools it asks for, repeat until it stops or a limit does."""
import json
from typing import NamedTuple

MODEL = "claude-opus-5-6"


class Run(NamedTuple):
    status: str  # done, max_steps, repeated_call, or the stop_reason that ended it
    text: str
    trace: list  # one (step, tool, input, result) per tool call
    usage: list  # input tokens of each model call


def call_tool(functions, block):
    result = {"type": "tool_result", "tool_use_id": block.id}
    try:
        value = functions[block.name](**block.input)
    except (KeyError, TypeError, LookupError) as error:
        return {**result, "content": f"{type(error).__name__}: {error}", "is_error": True}
    return {**result, "content": json.dumps(value, ensure_ascii=False)}


def run_agent(client, task, tools, functions, max_steps=5, max_repeats=2):
    """At most `max_steps` model calls; stop when one identical tool call comes `max_repeats` + 1 times."""
    messages = [{"role": "user", "content": task}]
    trace, usage, seen = [], [], {}
    for step in range(1, max_steps + 1):
        response = client.messages.create(model=MODEL, max_tokens=1000, tools=tools, messages=messages)
        usage.append(response.usage.input_tokens)
        text = "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason != "tool_use":
            status = "done" if response.stop_reason == "end_turn" else response.stop_reason
            return Run(status, text, trace, usage)

        results = []
        for block in response.content:
            if block.type != "tool_use":
                continue
            key = (block.name, json.dumps(block.input, sort_keys=True))
            seen[key] = seen.get(key, 0) + 1
            if seen[key] > max_repeats:
                return Run("repeated_call", text, trace, usage)
            results.append(call_tool(functions, block))
            trace.append((step, block.name, block.input, results[-1]["content"]))
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
    return Run("max_steps", "", trace, usage)
