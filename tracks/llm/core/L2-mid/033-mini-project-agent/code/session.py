"""Run one scripted task with the fake model and the real MCP server."""
import asyncio
import sys

import anthropic
from mcp import Client, StdioServerParameters

from agent import run_agent
from fake_claude import FakeClaude

SERVER = StdioServerParameters(command=sys.executable, args=["loans_server.py"])


def session(replies, task, approve=lambda name, tool_input: True, **limits):
    """(Run, requests the model received)."""

    async def main():
        with FakeClaude(list(replies)) as fake:
            model_client = anthropic.Anthropic(base_url=fake.base_url, api_key="fake-key")
            async with Client(SERVER) as mcp_client:
                run = await run_agent(model_client, mcp_client, task, "code_ladder", approve, **limits)
            return run, fake.requests

    return asyncio.run(main())
