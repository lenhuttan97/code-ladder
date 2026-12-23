"""An agent over two local tools and one MCP server, with step, money and approval limits."""
import json
from typing import NamedTuple

from library import FUNCTIONS, TOOLS

MODEL = "claude-opus-5-6"
PRICE_IN, PRICE_OUT = 4.00, 20.00  # USD per million tokens, claude-opus-5-6, read 2026-12-23
MAX_TOKENS = 600
NEEDS_APPROVAL = {"renew_loan"}

SYSTEM = """Bạn là trợ lý thư viện. Dùng công cụ để lấy dữ liệu, không đoán.
Chỉ gọi renew_loan khi người dùng yêu cầu gia hạn. Trả lời ngắn bằng tiếng Việt."""


class Run(NamedTuple):
    status: str  # done, over_budget, max_steps, or the stop_reason
    text: str
    calls: list  # (tool, input the model sent, result, is_error)
    cost: float  # USD at the prices above


def cost_of(input_tokens, output_tokens):
    return (input_tokens * PRICE_IN + output_tokens * PRICE_OUT) / 1_000_000


def without_member(schema):
    properties = {k: v for k, v in schema.get("properties", {}).items() if k != "member"}
    return {**schema, "properties": properties, "required": [r for r in schema.get("required", []) if r != "member"]}


async def model_tools(mcp_client):
    remote = (await mcp_client.list_tools()).tools
    return TOOLS + [
        {"name": t.name, "description": t.description, "input_schema": without_member(t.input_schema)} for t in remote
    ]


async def call_tool(mcp_client, name, tool_input, member, approve):
    """(content, is_error)."""
    if name in NEEDS_APPROVAL and not approve(name, tool_input):
        return "Người dùng không đồng ý, không thực hiện.", True
    if name in FUNCTIONS:
        try:
            return json.dumps(FUNCTIONS[name](**tool_input), ensure_ascii=False), False
        except (TypeError, ValueError) as error:
            return str(error), True
    if name not in {t.name for t in (await mcp_client.list_tools()).tools}:
        return f"Không có công cụ {name}.", True
    outcome = await mcp_client.call_tool(name, {**tool_input, "member": member})
    return "".join(c.text for c in outcome.content if c.type == "text"), outcome.is_error


async def run_agent(model_client, mcp_client, task, member, approve, budget=0.05, max_steps=6, model=MODEL, count=None):
    """`count(**request)` returns the input tokens of a request; by default the API's token counter."""
    count = count or (lambda **request: model_client.messages.count_tokens(**request).input_tokens)
    tools = await model_tools(mcp_client)
    messages = [{"role": "user", "content": task}]
    calls, spent = [], 0.0
    for _ in range(max_steps):
        request = dict(model=model, system=SYSTEM, tools=tools, messages=messages)
        input_tokens = count(**request)
        if spent + cost_of(input_tokens, MAX_TOKENS) > budget:  # the worst this call could cost
            return Run("over_budget", "", calls, spent)
        response = model_client.messages.create(max_tokens=MAX_TOKENS, **request)
        spent += cost_of(response.usage.input_tokens, response.usage.output_tokens)
        text = "".join(b.text for b in response.content if b.type == "text")
        if response.stop_reason != "tool_use":
            status = "done" if response.stop_reason == "end_turn" else response.stop_reason
            return Run(status, text, calls, spent)

        results = []
        for block in (b for b in response.content if b.type == "tool_use"):
            content, failed = await call_tool(mcp_client, block.name, block.input, member, approve)
            calls.append((block.name, block.input, content, failed))
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": content, "is_error": failed})
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
    return Run("max_steps", "", calls, spent)
