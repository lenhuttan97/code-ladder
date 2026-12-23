"""A small host: gives a server's tools to the model and runs what the model asks for."""
import asyncio
import sys

import anthropic
from mcp import Client, StdioServerParameters

from fake_claude import FakeClaude, message, tool_use

MODEL = "claude-opus-5-6"
ALLOWED = {"get_order_status", "shipping_fee"}


async def chat(model_client, mcp_client, question, max_steps=5):
    tools = [
        {"name": t.name, "description": t.description, "input_schema": t.input_schema}
        for t in (await mcp_client.list_tools()).tools
        if t.name in ALLOWED
    ]
    messages = [{"role": "user", "content": question}]
    for _ in range(max_steps):
        response = model_client.messages.create(model=MODEL, max_tokens=500, tools=tools, messages=messages)
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")
        results = []
        for block in (b for b in response.content if b.type == "tool_use"):
            if block.name not in ALLOWED:
                content, failed = f"Công cụ {block.name} không được phép.", True
            else:
                outcome = await mcp_client.call_tool(block.name, block.input)
                content = "".join(c.text for c in outcome.content if c.type == "text")
                failed = outcome.is_error
            results.append({"type": "tool_result", "tool_use_id": block.id, "content": content, "is_error": failed})
        messages += [{"role": "assistant", "content": response.content}, {"role": "user", "content": results}]
    raise RuntimeError("too many steps")


async def main():
    replies = [message(tool_use("get_order_status", {"order_id": "A100"})), "Đơn A100 đang được giao."]
    server = StdioServerParameters(command=sys.executable, args=["server.py"])
    with FakeClaude(replies) as fake:
        model_client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
        async with Client(server) as mcp_client:
            print("Đáp:", await chat(model_client, mcp_client, "Đơn A100 tới đâu rồi?"))
        print("công cụ gửi cho mô hình:", [t["name"] for t in fake.requests[0]["body"]["tools"]])
        print("kết quả gửi lại:", fake.requests[1]["body"]["messages"][-1]["content"][0]["content"])


if __name__ == "__main__":
    asyncio.run(main())
