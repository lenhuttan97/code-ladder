import asyncio
import sys

import anthropic
from mcp import Client, StdioServerParameters

from exercises import result_text, to_model_tools, undescribed
from fake_claude import FakeClaude, message, tool_use
from host import chat

SERVER = StdioServerParameters(command=sys.executable, args=["server.py"])


def with_client(use):
    async def run():
        async with Client(SERVER) as client:
            return await use(client)

    return asyncio.run(run())


def test_protocol_version_and_tools():
    async def use(client):
        return client.protocol_version, [t.name for t in (await client.list_tools()).tools]

    assert with_client(use) == ("2026-07-28", ["get_order_status", "shipping_fee"])


def test_calls_and_errors():
    async def use(client):
        return [
            await client.call_tool("shipping_fee", {"total": 100_000}),
            await client.call_tool("shipping_fee", {"total": 800_000, "inner_city": False}),
            await client.call_tool("shipping_fee", {"total": "abc"}),
            await client.call_tool("get_order_status", {"order_id": "Z9"}),
        ]

    near, far, bad_type, missing = with_client(use)
    assert (result_text(near), result_text(far)) == ("20000", "0")
    assert bad_type.is_error and missing.is_error and not near.is_error


def test_host_refuses_a_tool_that_is_not_allowed():
    async def use(client):
        with FakeClaude([message(tool_use("delete_order", {}, id="x")), "xong"]) as fake:
            model = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
            await chat(model, client, "?")
            return fake.requests[1]["body"]["messages"][-1]["content"][0]

    result = with_client(use)
    assert result["is_error"] and result["tool_use_id"] == "x"


def test_helpers():
    async def use(client):
        return (await client.list_tools()).tools

    tools = with_client(use)
    assert [t["name"] for t in to_model_tools(tools, {"shipping_fee"})] == ["shipping_fee"]
    assert undescribed(tools) == []
